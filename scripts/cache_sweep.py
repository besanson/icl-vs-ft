#!/usr/bin/env python3
"""Prompt-cache gap sweep: how cache hits, TTFT and cost depend on idle time.

  nohup .venv/bin/python scripts/cache_sweep.py > telemetry/logs/cache_sweep.log 2>&1 &   # loop
  .venv/bin/python scripts/cache_sweep.py --once 6 --label hand                         # one probe
  touch telemetry/cache_sweep/STOP                                                      # stop the loop

Loop: each cycle shuffles the gaps {1,2,3,4,5,6,8,12,20} minutes (seeded by
the cycle start time), and for each gap waits until `gap` minutes after the
previous probe's last request ended, then sends one probe: 3 records, one
after another, through eval_claude.py's own request code (call_one: strict
mode, refdoc_4k.md as system[0] with cache_control ephemeral = 5-minute TTL,
same model resolution and pricing). Records are sampled from data/test.jsonl
with a seed that rotates per probe (the probe's start time).

The "previous probe" is the last probe row in telemetry/cache_sweep.jsonl, so
hand probes, restarts and the loop form one continuous timeline.

Rows in telemetry/cache_sweep.jsonl:
  kind=cycle   one per cycle (and per --once call): gap order, budget-gate decision
  kind=record  one per request: planned_gap_min, measured_gap_s (previous
               probe's last request end -> this probe's first request start),
               measured_gap_from_start_s (previous probe's last request START,
               when the cache entry was last refreshed -> this start),
               position in the probe (1-3), cache_read_input_tokens,
               cache_creation_input_tokens, input/output tokens, ttft_s, e2e_s, usd

Budget gate (gates/budget_gate.py) once per cycle, before its first request,
with a worst-case estimate (every probe writes the cache). Blocked -> stop.
Stops when telemetry/cache_sweep/STOP exists (checked every 5 s while waiting).
No energy is measured (remote API).
"""

from __future__ import annotations

import argparse
import json
import os
import random
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eval_claude as claude  # noqa: E402
import eval_common as ec  # noqa: E402
import scoring  # noqa: E402

import anthropic  # noqa: E402

OUT = ec.ROOT / "telemetry" / "cache_sweep.jsonl"
STOP = ec.ROOT / "telemetry" / "cache_sweep" / "STOP"
GAPS_MIN = (1, 2, 3, 4, 5, 6, 8, 12, 20)
MODE = "strict"


def iso(t: float) -> str:
    return datetime.fromtimestamp(t, timezone.utc).isoformat()


def append(row: dict):
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "a") as f:
        f.write(json.dumps(row) + "\n")


def last_request() -> dict | None:
    """Last successful record row (any label), for the measured gap."""
    if not OUT.exists():
        return None
    last = None
    for line in open(OUT):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("kind") == "record" and r.get("req_end_ts") is not None:
            last = r
    return last


def wait_until(t_target: float) -> bool:
    """Sleep until t_target; False if STOP appeared."""
    while True:
        if STOP.exists():
            return False
        left = t_target - time.time()
        if left <= 0:
            return True
        time.sleep(min(5.0, left))


class Prober:
    def __init__(self, args):
        claude.load_dotenv(ec.ROOT / ".env")
        if not os.environ.get("ANTHROPIC_API_KEY"):
            sys.exit("ANTHROPIC_API_KEY not set (put it in .env)")
        self.client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"], max_retries=0)
        self.model = claude.resolve_model(self.client, args.model)
        pricing = yaml.safe_load(claude.PRICING.read_text())
        self.price = pricing["models"].get(self.model["id"])
        if self.price is None:
            sys.exit(f"no pricing for {self.model['id']} in configs/pricing.yaml")
        self.refdoc = args.refdoc
        self.refdoc_text = (ec.ROOT / args.refdoc).read_text()
        probe = [{"role": "user", "content": "x"}]
        with_doc = self.client.messages.count_tokens(model=self.model["id"], system=[{"type": "text", "text": self.refdoc_text}], messages=probe)
        without = self.client.messages.count_tokens(model=self.model["id"], messages=probe)
        self.refdoc_tokens = with_doc.input_tokens - without.input_tokens   # count_tokens is free
        self.records = ec.load_records(ec.ROOT / args.data)
        self.per_probe = args.records_per_probe
        self.data = args.data
        self.commit = ec.git_commit()
        self.retry_log = open(ec.ROOT / "telemetry" / "cache_sweep" / "retries.log", "a")

    def probe_estimate(self) -> float:
        """Worst case for one probe: every record pays the cache write, plus input and max output."""
        p = self.price
        rec_in = 600   # generous per-record non-refdoc input (measured mean ~362)
        return self.per_probe * (self.refdoc_tokens * p["cache_write_5m"] + rec_in * p["input"]
                                 + ec.MODE_MAX_TOKENS[MODE] * p["output"]) / 1e6

    def gate(self, n_probes: int, label: str) -> tuple[bool, dict]:
        est = n_probes * self.probe_estimate()
        g = subprocess.run([sys.executable, str(ec.ROOT / "gates" / "budget_gate.py"),
                            "--estimate-usd", f"{est:.6f}", "--run", f"cache_sweep:{label}"],
                           capture_output=True, text=True)
        try:
            rec = json.loads(g.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            rec = {"decision": "error", "stderr": g.stderr.strip()}
        return g.returncode == 0, rec

    def _log_retry(self, rid, attempt, status, e, delay):
        self.retry_log.write(json.dumps({"ts": time.time(), "id": rid, "attempt": attempt, "status": status,
                                         "error": f"{type(e).__name__}: {str(e)[:300]}", "sleep_s": delay}) + "\n")
        self.retry_log.flush()

    def probe(self, planned_gap_min: float, cycle: str, label: str) -> list[dict]:
        prev = last_request()
        t_probe = time.time()
        seed = int(t_probe)
        sample = random.Random(seed).sample(self.records, self.per_probe)
        probe_id = f"{label}-{seed}"
        rows = []
        for pos, r in enumerate(sample, 1):
            t0 = time.time()
            res = claude.call_one(self.client, self.model["id"], r, self.refdoc_text, True,
                                  self.price, self._log_retry, MODE)
            t1 = time.time()
            row = {
                "ts": iso(t1), "kind": "record", "label": label, "cycle": cycle, "probe_id": probe_id,
                "position": pos, "planned_gap_min": planned_gap_min,
                "measured_gap_s": round(t0 - prev["req_end_ts"], 3) if (pos == 1 and prev) else None,
                "measured_gap_from_start_s": round(t0 - prev["req_start_ts"], 3) if (pos == 1 and prev) else None,
                "probe_gap_s": None, "seed": seed, "id": r["id"], "family": r["family"],
                "req_start_ts": t0, "req_end_ts": t1 if "output" in res else None,
                "model": self.model["id"], "refdoc": self.refdoc, "refdoc_tokens": self.refdoc_tokens,
                "mode": MODE, "cache": True, "git_commit": self.commit,
            }
            keep = ("ttft_s", "e2e_s", "input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens",
                    "output_tokens", "usd", "stop_reason", "attempts", "error", "status", "message_id")
            row.update({k: res.get(k) for k in keep if k in res})
            if "output" in res:
                row["output"] = res["output"]
                row["norm_em"] = scoring.score_record(r, res["output"])["norm_em"]
            rows.append(row)
        # Probe-level gap on every row of the probe (records 2-3 are intra-probe, back to back).
        for row in rows:
            row["probe_gap_s"] = rows[0]["measured_gap_s"]
            append(row)
        for row in rows:
            print(f"[{row['ts'][11:19]}] {probe_id} pos={row['position']} gap_plan={planned_gap_min}m "
                  f"gap_meas={row['probe_gap_s']}s cr={row.get('cache_read_input_tokens')} "
                  f"cw={row.get('cache_creation_input_tokens')} ttft={row.get('ttft_s')} usd={row.get('usd')}"
                  + (f" ERROR {row['error'][:120]}" if row.get("error") else ""), flush=True)
        return rows


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--once", type=float, metavar="GAP_MIN",
                    help="one probe after GAP_MIN minutes from the previous probe's end (0 = now), then exit")
    ap.add_argument("--label", default="sweep")
    ap.add_argument("--gaps", default=",".join(map(str, GAPS_MIN)))
    ap.add_argument("--records-per-probe", type=int, default=3)
    ap.add_argument("--refdoc", default="data/refdoc_4k.md")
    ap.add_argument("--data", default="data/test.jsonl")
    ap.add_argument("--model")
    args = ap.parse_args()
    STOP.parent.mkdir(parents=True, exist_ok=True)
    p = Prober(args)

    def run_cycle(gaps, label):
        t = time.time()
        cycle = f"{label}-{int(t)}"
        ok, gate = p.gate(len(gaps), cycle)
        append({"ts": iso(t), "kind": "cycle", "label": label, "cycle": cycle, "gaps_min": gaps,
                "budget_gate": gate, "estimate_usd": gate.get("estimate_usd"), "model": p.model["id"],
                "refdoc": p.refdoc, "refdoc_tokens": p.refdoc_tokens, "records_per_probe": p.per_probe,
                "data": p.data, "git_commit": p.commit, "pid": os.getpid()})
        print(f"cycle {cycle} gaps={gaps} gate={gate.get('decision')} estimate=${gate.get('estimate_usd')}", flush=True)
        if not ok:
            return False
        for gap in gaps:
            prev = last_request()
            target = (prev["req_end_ts"] + gap * 60) if (prev and gap > 0) else time.time()
            if not wait_until(target):
                return False
            p.probe(gap, cycle, label)
        return True

    if args.once is not None:
        return 0 if run_cycle([args.once], args.label) else 1

    gaps = [float(g) if "." in g else int(g) for g in args.gaps.split(",")]
    print(f"cache sweep start pid={os.getpid()} model={p.model['id']} refdoc_tokens={p.refdoc_tokens} "
          f"stop file: {ec.rel(STOP)}", flush=True)
    while not STOP.exists():
        order = gaps[:]
        random.Random(int(time.time())).shuffle(order)
        if not run_cycle(order, args.label):
            break
    print(f"cache sweep stopped ({'STOP file' if STOP.exists() else 'budget gate'})", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
