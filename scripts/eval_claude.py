#!/usr/bin/env python3
"""Evaluate a Claude model on the test set through the Claude API.

  .venv/bin/python scripts/eval_claude.py --name sonnet-4k --refdoc data/refdoc_4k.md [--limit 20]

Request shape per record:
  system[0]  the reference document (--refdoc), cache_control ephemeral unless --no-cache
  system[1]  the record's own system prompt
  messages   [the record's user message]
--mode strict (default): the line in eval_common.STRICT_SUFFIX is appended to
the user message, max_tokens 128. --mode asis: prompts untouched, max_tokens
512. Streamed; TTFT = first text delta, client-side.

Sampling: the SDK (anthropic 2.x) sends API version 2026-10-21, which rejects
temperature/top_p/top_k on every model, so no temperature is sent (it cannot
be 0). On claude-sonnet-5-5 thinking is turned off with {"type":
"between_tools"} so the 128 output tokens go to the answer.

Per-record rows: telemetry/eval/<name>.jsonl (resumable, keyed by id).
Summary line:    telemetry/eval.jsonl.
Cost guard:      gates/budget_gate.py runs before the first paid request
                 against $MAX_USD_PER_RUN (default 25); the run aborts if over.
API key:         ANTHROPIC_API_KEY from .env (gitignored) or the environment.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eval_common as ec  # noqa: E402
import scoring  # noqa: E402

import anthropic  # noqa: E402
from anthropic._constants import ANTHROPIC_API_VERSION  # noqa: E402

MAX_ATTEMPTS = 5
PRICING = ec.ROOT / "configs" / "pricing.yaml"
# Tokenizer of Claude 4.7+ models yields ~30% more tokens than cl100k; used only
# for the pre-run cost estimate (the gate), never for reported numbers.
CL100K_TO_CLAUDE = 1.35


def load_dotenv(path: Path):
    if not path.exists():
        return
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def resolve_model(client, requested: str | None) -> dict:
    if requested:
        m = client.models.retrieve(requested)
    else:
        sonnets = [m for m in client.models.list() if m.id.startswith("claude-sonnet")]
        if not sonnets:
            sys.exit("models endpoint returned no claude-sonnet model")
        m = max(sonnets, key=lambda m: m.created_at)
    return {"id": m.id, "display_name": getattr(m, "display_name", None),
            "created_at": m.created_at.isoformat() if getattr(m, "created_at", None) else None}


def thinking_param(model_id: str):
    if model_id.startswith("claude-sonnet-5-5"):
        return {"type": "between_tools"}   # thinking off on Sonnet 5.5
    return None                             # model default


def build_system(refdoc_text: str | None, record: dict, cache: bool) -> list[dict]:
    blocks = []
    if refdoc_text:
        b = {"type": "text", "text": refdoc_text}
        if cache:
            b["cache_control"] = {"type": "ephemeral"}
        blocks.append(b)
    sys_prompt = record["messages"][0]["content"]
    if sys_prompt.strip():
        blocks.append({"type": "text", "text": sys_prompt})
    return blocks


def usd(usage: dict, price: dict) -> float:
    return (usage["input_tokens"] * price["input"]
            + usage["cache_creation_input_tokens"] * price["cache_write_5m"]
            + usage["cache_read_input_tokens"] * price["cache_read"]
            + usage["output_tokens"] * price["output"]) / 1e6


def _retryable(e: Exception) -> bool:
    if isinstance(e, anthropic.RateLimitError):
        return True
    if isinstance(e, anthropic.APIStatusError):
        return e.status_code >= 500
    return isinstance(e, (anthropic.APIConnectionError, anthropic.APITimeoutError))


def call_one(client, model_id, record, refdoc_text, cache, price, log_retry, mode):
    kwargs = dict(model=model_id, max_tokens=ec.MODE_MAX_TOKENS[mode],
                  system=build_system(refdoc_text, record, cache),
                  messages=[{"role": "user", "content": ec.user_content(record, mode)}])
    th = thinking_param(model_id)
    if th:
        kwargs["thinking"] = th
    retries = []
    for attempt in range(1, MAX_ATTEMPTS + 1):
        t0 = time.perf_counter()
        ttft = None
        try:
            with client.messages.stream(**kwargs) as stream:
                for ev in stream:
                    if (ttft is None and ev.type == "content_block_delta"
                            and getattr(ev.delta, "type", None) == "text_delta"):
                        ttft = time.perf_counter() - t0
                msg = stream.get_final_message()
            e2e = time.perf_counter() - t0
        except Exception as e:  # noqa: BLE001 - classified below
            status = getattr(e, "status_code", None)
            if not _retryable(e) or attempt == MAX_ATTEMPTS:
                retries.append({"attempt": attempt, "status": status, "error": type(e).__name__, "final": True})
                log_retry(record["id"], attempt, status, e, None)
                return {"error": f"{type(e).__name__}: {e}", "status": status, "attempts": attempt, "retries": retries}
            delay = min(2.0 * 2 ** (attempt - 1), 60.0) + random.uniform(0, 1)
            ra = getattr(getattr(e, "response", None), "headers", {}) or {}
            if ra.get("retry-after"):
                try:
                    delay = max(delay, float(ra["retry-after"]))
                except ValueError:
                    pass
            retries.append({"attempt": attempt, "status": status, "error": type(e).__name__, "sleep_s": round(delay, 2)})
            log_retry(record["id"], attempt, status, e, delay)
            time.sleep(delay)
            continue

        u = msg.usage
        usage = {
            "input_tokens": u.input_tokens,
            "cache_creation_input_tokens": u.cache_creation_input_tokens or 0,
            "cache_read_input_tokens": u.cache_read_input_tokens or 0,
            "output_tokens": u.output_tokens,
        }
        text = "".join(b.text for b in msg.content if b.type == "text")
        sd = getattr(msg, "stop_details", None)
        return {
            "output": text,
            "ttft_s": round(ttft, 4) if ttft is not None else None,
            "e2e_s": round(e2e, 4),
            **usage,
            "prompt_tokens": usage["input_tokens"] + usage["cache_creation_input_tokens"] + usage["cache_read_input_tokens"],
            "usd": round(usd(usage, price), 8),
            "stop_reason": msg.stop_reason,
            "hit_cap": msg.stop_reason == "max_tokens",
            "refusal_category": getattr(sd, "category", None) if sd else None,
            "response_model": msg.model,
            "message_id": msg.id,
            "attempts": attempt,
            "retries": retries,
        }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", help="model id; default: newest claude-sonnet from the models endpoint")
    ap.add_argument("--name", required=True, help="short run name (output file stem)")
    ap.add_argument("--refdoc", help="reference document placed as the first system block")
    ap.add_argument("--data", default="data/test.jsonl")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--concurrency", type=int, default=1)
    ap.add_argument("--no-cache", action="store_true", help="no cache_control on the reference document")
    ap.add_argument("--mode", choices=ec.MODES, default="strict")
    args = ap.parse_args()
    if args.concurrency < 1 or (args.limit is not None and args.limit < 1):
        ap.error("--concurrency and --limit must be >= 1")

    t_start = time.time()
    load_dotenv(ec.ROOT / ".env")
    if not os.environ.get("ANTHROPIC_API_KEY"):
        sys.exit("ANTHROPIC_API_KEY not set (put it in .env)")
    # Retries are ours (logged, max 5 attempts), so the SDK's are off.
    client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"], max_retries=0)

    records = ec.load_records(ec.ROOT / args.data, args.limit)
    out_path = ec.EVAL_DIR / f"{args.name}.jsonl"
    retry_log = ec.EVAL_DIR / f"{args.name}.retries.log"
    done = ec.load_done(out_path, args.mode)
    max_tokens = ec.MODE_MAX_TOKENS[args.mode]
    pending = [r for r in records if r["id"] not in done]

    model = resolve_model(client, args.model)          # free endpoint
    pricing = yaml.safe_load(PRICING.read_text())
    price = pricing["models"].get(model["id"])
    base = {
        "step": "eval", "evaluator": "eval_claude", "name": args.name,
        "git_commit": ec.git_commit(), "anthropic_sdk": anthropic.__version__,
        "api_version": ANTHROPIC_API_VERSION, "model": model["id"], "model_info": model,
        "adapter_path": None, "data": args.data, "limit": args.limit,
        "concurrency": args.concurrency, "cache": not args.no_cache,
        "mode": args.mode, "max_tokens": max_tokens, "temperature": None,
        "temperature_note": "not sent: API version 2026-10-21 rejects sampling parameters",
        "thinking": thinking_param(model["id"]),
        "pricing": {"as_of": pricing.get("as_of"), "source": pricing.get("source"), **(price or {})},
        "output": ec.rel(out_path),
    }
    if price is None:
        ec.append_summary({**base, "status": f"aborted: no pricing for {model['id']} in configs/pricing.yaml"})
        sys.exit(f"no pricing entry for {model['id']} in {ec.rel(PRICING)}")

    refdoc_text = refdoc_tokens = None
    if args.refdoc:
        refdoc_text = (ec.ROOT / args.refdoc).read_text()
        probe = [{"role": "user", "content": "x"}]
        with_doc = client.messages.count_tokens(model=model["id"], system=[{"type": "text", "text": refdoc_text}], messages=probe)
        without = client.messages.count_tokens(model=model["id"], messages=probe)
        refdoc_tokens = with_doc.input_tokens - without.input_tokens
    base.update(refdoc=args.refdoc, refdoc_tokens=refdoc_tokens)

    # --- budget gate: before the first paid request -------------------------
    import tiktoken
    enc = tiktoken.get_encoding("cl100k_base")
    # The gate prices the counts (configs/pricing.yaml): refdoc = cacheable prefix,
    # the rest of each request's input estimated from cl100k.
    other_in = sum(CL100K_TO_CLAUDE * len(enc.encode(r["messages"][0]["content"] + ec.user_content(r, args.mode)))
                   for r in pending)
    gate_cmd = [sys.executable, str(ec.ROOT / "gates" / "budget_gate.py"), "--run", f"eval_claude:{args.name}",
                "--model", model["id"], "--pricing", str(PRICING), "--requests", str(len(pending)),
                "--prefix-tokens", str(refdoc_tokens or 0), "--other-input-tokens", f"{other_in:.0f}",
                "--max-output-tokens", str(max_tokens), "--concurrency", str(args.concurrency)]
    if refdoc_text and not args.no_cache:
        gate_cmd.append("--cached")
    gate = subprocess.run(gate_cmd, capture_output=True, text=True)
    print(gate.stdout.strip())
    try:
        gate_rec = json.loads(gate.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        gate_rec = {"decision": "error", "stderr": gate.stderr.strip()}
    base["budget_gate"] = gate_rec
    estimate = gate_rec.get("estimate_usd") or 0.0
    if gate.returncode != 0:
        ec.append_summary({**base, "status": "aborted: budget gate", "wall_s": round(time.time() - t_start, 1)})
        print(f"budget gate blocked the run (estimate ${estimate:.2f})", file=sys.stderr)
        return 1

    print(f"mode={args.mode} max_tokens={max_tokens} model={model['id']} records={len(records)} done={len(done)} pending={len(pending)} "
          f"refdoc_tokens={refdoc_tokens} estimate=${estimate:.4f}")

    writer = ec.RowWriter(out_path)
    rlog = open(retry_log, "a")

    def log_retry(rid, attempt, status, e, delay):
        line = json.dumps({"ts": time.time(), "id": rid, "attempt": attempt, "status": status,
                           "error": f"{type(e).__name__}: {str(e)[:300]}",
                           "sleep_s": round(delay, 2) if delay is not None else None})
        rlog.write(line + "\n"); rlog.flush()
        print(f"retry {rid} attempt {attempt} status={status} {type(e).__name__}"
              + (f" sleeping {delay:.1f}s" if delay is not None else " (giving up)"), file=sys.stderr)

    n_err = 0

    def run(r):
        nonlocal n_err
        res = call_one(client, model["id"], r, refdoc_text, not args.no_cache, price, log_retry, args.mode)
        row = {"id": r["id"], "family": r["family"], "mode": args.mode, "ts": time.time(), "model": model["id"], **res}
        if "output" in res:
            row.update(scoring.score_record(r, res["output"]))
            done[r["id"]] = row
            print(f"  {r['id']:<16} ttft={row['ttft_s']}s in={row['input_tokens']} "
                  f"cw={row['cache_creation_input_tokens']} cr={row['cache_read_input_tokens']} "
                  f"out={row['output_tokens']} norm_em={row['norm_em']:.0f}")
        else:
            n_err += 1
            print(f"  {r['id']:<16} ERROR {res['error'][:200]}", file=sys.stderr)
        writer.write(row)

    try:
        if pending:
            run(pending[0])          # alone, so the cache entry exists before parallel reads
            with ThreadPoolExecutor(max_workers=args.concurrency) as ex:
                list(ex.map(run, pending[1:]))
    finally:
        writer.close(); rlog.close()

    rows = ec.scored_rows(records, done)
    rows_for_metrics = [{**r, "output_tokens": r.get("output_tokens")} for r in rows]
    tot = lambda k: sum(r.get(k) or 0 for r in rows)
    rec = ec.append_summary({
        **base,
        "status": "ok" if n_err == 0 and len(rows) == len(records) else f"incomplete ({len(records) - len(rows)} without output)",
        "n_records": len(records), "n_scored": len(rows), "n_errors_this_run": n_err,
        "metrics": scoring.summarize(rows_for_metrics),
        "latency": ec.latency_block(rows),
        "usage": {k: tot(k) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens")},
        "usd_total": round(tot("usd"), 6),
        "retries_total": sum(len(r.get("retries") or []) for r in rows),
        "refusals": sum(1 for r in rows if r.get("stop_reason") == "refusal"),
        "watt_hours": None, "energy_note": "remote API; no local energy measured",
        "wall_s": round(time.time() - t_start, 1),
    })
    print(json.dumps(rec, indent=2))
    return 0 if n_err == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
