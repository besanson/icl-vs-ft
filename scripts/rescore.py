#!/usr/bin/env python3
"""Rescore stored predictions offline: no model, adapter or API access.

  .venv/bin/python scripts/rescore.py [run ...]

For each evaluation run (default: every run in telemetry/eval.jsonl on data/test.jsonl
or data/test_sub.jsonl), reads the per-record outputs in telemetry/eval/<run>.jsonl,
scores them against the committed test records with scripts/scoring.py, and compares
classification normalized EM and entity F1 with the metrics recorded at run time.
Test records come from data/test.jsonl, or from data/test.jsonl.gz with data/test_ids.json.
Appends one line to telemetry/rescore.jsonl.
"""
import gzip
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eval_common as ec  # noqa: E402
import scoring  # noqa: E402

D = ec.ROOT / "data"


def test_records() -> dict[str, dict]:
    p = D / "test.jsonl"
    lines = p.read_text().splitlines() if p.exists() else gzip.decompress((D / "test.jsonl.gz").read_bytes()).decode().splitlines()
    ids = json.loads((D / "test_ids.json").read_text())["ids"]
    assert len(ids) == len(lines), "data/test_ids.json does not match data/test.jsonl"
    out = {}
    for i, l in zip(ids, lines):
        r = json.loads(l); r["id"] = i; r.setdefault("family", scoring.family_of(r)); out[i] = r
    for l in (D / "test_sub.jsonl").read_text().splitlines():
        r = json.loads(l); assert r["id"] in out
    return out


def main() -> int:
    recs = test_records()
    runs = {}
    for l in open(ec.ROOT / "telemetry" / "eval.jsonl"):
        r = json.loads(l)
        if r.get("status") == "ok" and r.get("data") in ("data/test.jsonl", "data/test_sub.jsonl"):
            runs[r["name"]] = r          # last completed line per run id
    names = sys.argv[1:] or sorted(runs)
    results, bad = {}, []
    for n in names:
        r = runs[n]
        rows = []
        for l in open(ec.ROOT / r["output"]):
            o = json.loads(l)
            if o.get("output") is None or o.get("error") or o["id"] not in recs:
                continue
            rows.append({**o, **scoring.score_record(recs[o["id"]], o["output"])})
        m = scoring.summarize(rows)
        got = {"cls_norm_em": m.get("classification", {}).get("norm_em"), "entity_f1": m.get("entity", {}).get("entity_f1")}
        want = {"cls_norm_em": r["metrics"].get("classification", {}).get("norm_em"),
                "entity_f1": r["metrics"].get("entity", {}).get("entity_f1")}
        ok = all(got[k] == want[k] for k in got if want[k] is not None)
        results[n] = {"rescored": got, "recorded": want, "match": ok}
        bad += [] if ok else [n]
        print(f"{'ok  ' if ok else 'DIFF'} {n:34s} rescored {got}  recorded {want}")
    print(f"{len(names) - len(bad)}/{len(names)} runs match")
    with open(ec.ROOT / "telemetry" / "rescore.jsonl", "a") as f:
        f.write(json.dumps({"ts": datetime.now(timezone.utc).isoformat(), "step": "rescore",
                            "git_commit": ec.git_commit(), "runs": len(names), "mismatches": bad,
                            "results": results}) + "\n")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
