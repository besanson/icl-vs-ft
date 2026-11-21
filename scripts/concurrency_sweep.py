#!/usr/bin/env python3
"""Concurrency sweep against mlx_lm.server: throughput and TTFT vs parallel requests.

  .venv/bin/python scripts/concurrency_sweep.py \
      --model mlx-community/Meta-Llama-3.1-8B-Instruct-bf16 \
      --adapter adapters/llama8b-bf16-e1-v2/best --levels 1,2,4,8,16,32 --per-level 100

One server for the whole sweep (one warm-up request first). Each level sends
--per-level requests with that many in flight at once (a thread pool), strict
mode, temperature 0. Level i uses test records [i*N, (i+1)*N) of --data, so a
level never hits prompts cached by the level before it (the server keeps an
LRU prompt cache). mlx_lm.server batches concurrent requests
(--decode-concurrency 32, --prompt-concurrency 8 by default).

Per level, one line in telemetry/concurrency.jsonl: wall time, requests/s,
output tokens/s, TTFT and end-to-end p50/p95/p99, errors, norm EM (sanity
check that batching doesn't change answers), and energy (Wh, Wh/request)
from the powermetrics sidecar. Per-request rows: telemetry/eval/<name>-c<N>.jsonl.
"""

from __future__ import annotations

import argparse
import json
import os
import signal
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eval_common as ec  # noqa: E402
import scoring  # noqa: E402
from eval_local import build_messages, free_port, stream_chat  # noqa: E402

OUT = ec.ROOT / "telemetry" / "concurrency.jsonl"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--adapter")
    ap.add_argument("--name", default="llama8b-adapter-sweep")
    ap.add_argument("--data", default="data/test.jsonl")
    ap.add_argument("--levels", default="1,2,4,8,16,32")
    ap.add_argument("--per-level", type=int, default=100)
    args = ap.parse_args()
    levels = [int(x) for x in args.levels.split(",")]
    records = ec.load_records(ec.ROOT / args.data)
    if len(records) < len(levels) * args.per_level:
        sys.exit(f"need {len(levels) * args.per_level} records, {args.data} has {len(records)}")
    import mlx_lm
    mode, max_tokens = "strict", ec.MODE_MAX_TOKENS["strict"]

    port = free_port()
    base_url = f"http://127.0.0.1:{port}"
    log = open(ec.EVAL_DIR / f"{args.name}.server.log", "w")
    cmd = [str(Path(sys.executable).parent / "mlx_lm.server"), "--model", args.model, "--host", "127.0.0.1",
           "--port", str(port), "--max-tokens", str(max_tokens), "--temp", "0"]
    if args.adapter:
        cmd += ["--adapter-path", str(ec.ROOT / args.adapter)]
    server = subprocess.Popen(cmd, stdout=log, stderr=subprocess.STDOUT, start_new_session=True)
    failed = 0
    try:
        deadline = time.time() + 900
        while True:
            if server.poll() is not None:
                raise RuntimeError(f"mlx_lm.server exited ({server.returncode})")
            try:
                if requests.get(f"{base_url}/health", timeout=2).status_code == 200:
                    break
            except requests.RequestException:
                pass
            if time.time() > deadline:
                raise RuntimeError("mlx_lm.server not ready in time")
            time.sleep(1)
        stream_chat(base_url, [{"role": "user", "content": "x"}], max_tokens=1)   # load weights

        for i, n in enumerate(levels):
            batch = records[i * args.per_level:(i + 1) * args.per_level]
            rows, errors = [], 0
            writer = ec.RowWriter(ec.EVAL_DIR / f"{args.name}-c{n}.jsonl")

            def run(r):
                nonlocal errors
                row = {"id": r["id"], "family": r["family"], "mode": mode, "concurrency": n, "ts": time.time()}
                try:
                    res = stream_chat(base_url, build_messages(None, r, mode), max_tokens)
                    row.update(res, **scoring.score_record(r, res["output"]))
                    rows.append(row)
                except (requests.RequestException, ValueError) as e:
                    errors += 1
                    row["error"] = f"{type(e).__name__}: {e}"
                writer.write(row)

            sampler = ec.PowerSampler(ec.ROOT / "telemetry" / "energy" / f"{args.name}-c{n}.txt")
            sampler.start()
            t0 = time.perf_counter()
            with ThreadPoolExecutor(max_workers=n) as ex:
                list(ex.map(run, batch))
            wall = time.perf_counter() - t0
            sampler.stop()
            writer.close()
            energy = sampler.energy()
            out_tok = sum(r.get("output_tokens") or 0 for r in rows)
            cls = [r["norm_em"] for r in rows if r["family"] == "classification"]
            rec = {
                "ts": datetime.now(timezone.utc).isoformat(), "step": "concurrency_sweep", "name": args.name,
                "git_commit": ec.git_commit(), "mlx_lm_version": mlx_lm.__version__,
                "model": args.model, "adapter_path": args.adapter, "data": args.data,
                "records": [i * args.per_level, (i + 1) * args.per_level], "mode": mode, "max_tokens": max_tokens,
                "concurrency": n, "n_requests": len(batch), "n_ok": len(rows), "n_errors": errors,
                "wall_s": round(wall, 3),
                "requests_per_s": round(len(rows) / wall, 4),
                "output_tokens_per_s": round(out_tok / wall, 2),
                "prompt_tokens": sum(r.get("prompt_tokens") or 0 for r in rows),
                "output_tokens": out_tok,
                "ttft_s": {**scoring.percentiles([r["ttft_s"] for r in rows], ps=(50, 95, 99)),
                           "mean": ec._mean([r["ttft_s"] for r in rows])},
                "e2e_s": {**scoring.percentiles([r["e2e_s"] for r in rows], ps=(50, 95, 99)),
                          "mean": ec._mean([r["e2e_s"] for r in rows])},
                "classification_norm_em": round(sum(cls) / len(cls), 4) if cls else None,
                **energy,
                "wh_per_request": round(energy["watt_hours"] / len(rows), 6) if energy.get("watt_hours") and rows else None,
            }
            with open(OUT, "a") as f:
                f.write(json.dumps(rec) + "\n")
            failed += errors > 0
            print(f"c={n:>2}  {rec['requests_per_s']:.2f} req/s  {rec['output_tokens_per_s']:.1f} tok/s  "
                  f"ttft p50={rec['ttft_s']['p50']} p95={rec['ttft_s']['p95']}  errors={errors}", flush=True)
    finally:
        try:
            os.killpg(server.pid, signal.SIGTERM)
            server.wait(timeout=30)
        except (ProcessLookupError, subprocess.TimeoutExpired):
            os.killpg(server.pid, signal.SIGKILL)
        log.close()
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
