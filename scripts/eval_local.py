#!/usr/bin/env python3
"""Evaluate a local MLX model (optionally with a LoRA adapter) on the test set.

  .venv/bin/python scripts/eval_local.py --model mlx-community/Meta-Llama-3.1-8B-Instruct-bf16 \
      --name llama8b-ft --adapter adapters/llama8b-bf16-e1-v2/best

Starts `mlx_lm.server` (with --adapter-path if given) on a free localhost
port, waits until it answers, sends one untimed warm-up request (the server
loads the model lazily on its first request), evaluates, and kills it.

Messages per record: [refdoc as system (if --refdoc), record system, user].
--mode strict (default): the line in eval_common.STRICT_SUFFIX is appended to
the user message, max_tokens 128. --mode asis: prompts untouched, max_tokens
512. temperature 0, streamed with usage; TTFT = first content delta,
client-side. powermetrics runs as a sidecar for the evaluation window
(after the warm-up) and the summary reports Wh.

Note: mlx_lm.server keeps a prompt cache, so with --refdoc the shared document
prefix is reused across requests (its usage reports cached prompt tokens).

Per-record rows: telemetry/eval/<name>.jsonl (resumable, keyed by id).
Summary line:    telemetry/eval.jsonl.
"""

from __future__ import annotations

import argparse
import json
import os
import signal
import socket
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import shlex

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eval_common as ec  # noqa: E402
import scoring  # noqa: E402

READY_TIMEOUT_S = 900


def free_port() -> int:
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def build_messages(refdoc_text, record, mode, merge_system=False):
    """Reference document and task instructions as two system turns. Some chat
    templates (Llama-3.1-Nemotron-Nano) accept only one system message; with
    merge_system they become one system turn, document first, so the cacheable
    prefix is unchanged."""
    msgs = []
    task = record["messages"][0]["content"]
    if refdoc_text and merge_system:
        msgs.append({"role": "system", "content": refdoc_text + "\n\n" + task})
    else:
        if refdoc_text:
            msgs.append({"role": "system", "content": refdoc_text})
        msgs.append({"role": "system", "content": task})
    msgs.append({"role": "user", "content": ec.user_content(record, mode)})
    return msgs


REFDOC_BEGIN = "<<<BEGIN REFERENCE DOCUMENT>>>"
REFDOC_END = ("<<<END REFERENCE DOCUMENT>>>\n"
              "The reference document above is background only. Do not continue it.")


def stream_chat(base_url, messages, max_tokens, timeout=600, stop=None):
    body = {"model": "default_model", "messages": messages, "max_tokens": max_tokens,
            "temperature": 0.0, "stream": True, "stream_options": {"include_usage": True}}
    if stop:
        body["stop"] = stop
    t0 = time.perf_counter()
    ttft = None
    parts = []
    usage = {}
    finish = None
    with requests.post(f"{base_url}/v1/chat/completions", json=body, stream=True, timeout=timeout) as resp:
        resp.raise_for_status()
        for raw in resp.iter_lines(decode_unicode=True):
            if not raw or not raw.startswith("data: "):
                continue
            data = raw[6:]
            if data == "[DONE]":
                break
            ev = json.loads(data)
            if ev.get("usage"):
                usage = ev["usage"]
            for ch in ev.get("choices") or []:
                piece = (ch.get("delta") or {}).get("content") or ""
                if piece:
                    if ttft is None:
                        ttft = time.perf_counter() - t0
                    parts.append(piece)
                if ch.get("finish_reason"):
                    finish = ch["finish_reason"]
    e2e = time.perf_counter() - t0
    return {
        "output": "".join(parts),
        "ttft_s": round(ttft, 4) if ttft is not None else None,
        "e2e_s": round(e2e, 4),
        "prompt_tokens": usage.get("prompt_tokens"),
        "completion_tokens": usage.get("completion_tokens"),
        "output_tokens": usage.get("completion_tokens"),
        "cached_prompt_tokens": (usage.get("prompt_tokens_details") or {}).get("cached_tokens"),
        "finish_reason": finish,
        "hit_cap": finish == "length",
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--adapter", help="directory with adapters.safetensors + adapter_config.json")
    ap.add_argument("--refdoc")
    ap.add_argument("--data", default="data/test.jsonl")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--concurrency", type=int, default=1)
    ap.add_argument("--mode", choices=ec.MODES, default="strict")
    ap.add_argument("--request-timeout", type=float, default=600,
                    help="seconds without a streamed byte before a request fails (a 64k-token\n"
                         "prefill on a 70B model needs more than the default)")
    ap.add_argument("--refdoc-markers", action="store_true",
                    help=f"wrap the reference document in {REFDOC_BEGIN} ... {REFDOC_END.splitlines()[0]}")
    ap.add_argument("--stop", action="append", default=[],
                    help="stop sequence for the assistant turn (repeatable)")
    ap.add_argument("--server-args", default="",
                    help="extra mlx_lm.server flags, e.g. \"--prompt-cache-bytes 34359738368\"")
    args = ap.parse_args()
    if args.concurrency < 1 or (args.limit is not None and args.limit < 1):
        ap.error("--concurrency and --limit must be >= 1")
    if args.adapter:
        a = ec.ROOT / args.adapter
        missing = [f for f in ("adapters.safetensors", "adapter_config.json") if not (a / f).is_file()]
        if missing:
            ap.error(f"--adapter {args.adapter}: missing {', '.join(missing)}")

    import mlx_lm
    t_start = time.time()
    records = ec.load_records(ec.ROOT / args.data, args.limit)
    out_path = ec.EVAL_DIR / f"{args.name}.jsonl"
    done = ec.load_done(out_path, args.mode)
    max_tokens = ec.MODE_MAX_TOKENS[args.mode]
    pending = [r for r in records if r["id"] not in done]
    refdoc_text = (ec.ROOT / args.refdoc).read_text() if args.refdoc else None
    if refdoc_text and args.refdoc_markers:
        refdoc_text = f"{REFDOC_BEGIN}\n{refdoc_text.rstrip()}\n{REFDOC_END}"

    base = {
        "step": "eval", "evaluator": "eval_local", "name": args.name,
        "git_commit": ec.git_commit(), "mlx_lm_version": mlx_lm.__version__,
        "model": args.model, "adapter_path": args.adapter, "refdoc": args.refdoc,
        "data": args.data, "limit": args.limit, "concurrency": args.concurrency,
        "mode": args.mode, "max_tokens": max_tokens, "server_args": args.server_args or None,
        "refdoc_markers": args.refdoc_markers, "stop": args.stop or None, "temperature": 0.0, "output": ec.rel(out_path),
    }
    print(f"mode={args.mode} max_tokens={max_tokens} model={args.model} adapter={args.adapter} records={len(records)} done={len(done)} pending={len(pending)}")

    port = free_port()
    base_url = f"http://127.0.0.1:{port}"
    server_log = ec.EVAL_DIR / f"{args.name}.server.log"
    server_log.parent.mkdir(parents=True, exist_ok=True)
    cmd = [str(Path(sys.executable).parent / "mlx_lm.server"), "--model", args.model,
           "--host", "127.0.0.1", "--port", str(port), "--max-tokens", str(max_tokens), "--temp", "0"]
    if args.adapter:
        cmd += ["--adapter-path", str(ec.ROOT / args.adapter)]
    cmd += shlex.split(args.server_args)
    slog = open(server_log, "w")
    server = subprocess.Popen(cmd, stdout=slog, stderr=subprocess.STDOUT, start_new_session=True)
    sampler = ec.PowerSampler(ec.ROOT / "telemetry" / "energy" / f"eval-{args.name}.txt")
    n_err = 0
    eval_start = eval_end = None
    refdoc_tokens = None
    merge_system = False
    status = "ok"
    try:
        deadline = time.time() + READY_TIMEOUT_S
        while True:
            if server.poll() is not None:
                raise RuntimeError(f"mlx_lm.server exited ({server.returncode}); see {ec.rel(server_log)}")
            try:
                if requests.get(f"{base_url}/health", timeout=2).status_code == 200:
                    break
            except requests.RequestException:
                pass
            if time.time() > deadline:
                raise RuntimeError("mlx_lm.server not ready in time")
            time.sleep(1)
        # Warm-up (untimed): loads weights + adapter. With a refdoc, also measure
        # its token count as the prompt-token difference with/without it.
        probe = [{"role": "user", "content": "x"}]
        w0 = stream_chat(base_url, probe, max_tokens=1, timeout=args.request_timeout)
        if refdoc_text:
            w1 = stream_chat(base_url, [{"role": "system", "content": refdoc_text}] + probe, max_tokens=1,
                                 timeout=args.request_timeout)
            if w0["prompt_tokens"] is not None and w1["prompt_tokens"] is not None:
                refdoc_tokens = w1["prompt_tokens"] - w0["prompt_tokens"]
            # Does the chat template accept two system turns? mlx_lm.server answers a
            # template error with HTTP 404; merge them into one turn if so.
            try:
                stream_chat(base_url, [{"role": "system", "content": refdoc_text},
                                       {"role": "system", "content": "x"}] + probe,
                            max_tokens=1, timeout=args.request_timeout)
            except requests.HTTPError:
                merge_system = True
                print("chat template rejects two system turns: merging refdoc + instructions")

        writer = ec.RowWriter(out_path)

        def run(r):
            nonlocal n_err
            row = {"id": r["id"], "family": r["family"], "mode": args.mode, "ts": time.time()}
            try:
                res = stream_chat(base_url, build_messages(refdoc_text, r, args.mode, merge_system), max_tokens,
                                  timeout=args.request_timeout, stop=args.stop or None)
                row.update(res, **scoring.score_record(r, res["output"]))
                done[r["id"]] = row
                print(f"  {r['id']:<16} ttft={row['ttft_s']}s prompt={row['prompt_tokens']} "
                      f"out={row['output_tokens']} norm_em={row['norm_em']:.0f}")
            except (requests.RequestException, ValueError) as e:
                n_err += 1
                row["error"] = f"{type(e).__name__}: {e}"
                print(f"  {r['id']:<16} ERROR {row['error'][:200]}", file=sys.stderr)
            writer.write(row)

        sampler.start()
        eval_start = time.time()
        try:
            with ThreadPoolExecutor(max_workers=args.concurrency) as ex:
                list(ex.map(run, pending))
        finally:
            eval_end = time.time()
            sampler.stop()
            writer.close()
    except Exception as e:  # noqa: BLE001 - recorded in the summary line
        status = f"failed: {type(e).__name__}: {e}"
        print(status, file=sys.stderr)
    finally:
        try:
            os.killpg(server.pid, signal.SIGTERM)
            server.wait(timeout=30)
        except (ProcessLookupError, subprocess.TimeoutExpired):
            os.killpg(server.pid, signal.SIGKILL)
        slog.close()

    rows = ec.scored_rows(records, done)
    energy = sampler.energy() if eval_start else {"watt_hours": None}
    if status == "ok" and (n_err or len(rows) < len(records)):
        status = f"incomplete ({len(records) - len(rows)} without output)"
    rec = ec.append_summary({
        **base, "status": status, "refdoc_tokens": refdoc_tokens, "system_merged": merge_system,
        "refdoc_tokens_note": "model tokenizer, incl. chat-template overhead of one system turn",
        "n_records": len(records), "n_scored": len(rows), "n_errors_this_run": n_err,
        "metrics": scoring.summarize(rows),
        "latency": ec.latency_block(rows),
        "usage": {"prompt_tokens": sum(r.get("prompt_tokens") or 0 for r in rows),
                  "completion_tokens": sum(r.get("completion_tokens") or 0 for r in rows)},
        **energy,
        "energy_window_s": round(eval_end - eval_start, 1) if eval_start and eval_end else None,
        "energy_note": "this run's pending records only; resumed records are not re-measured",
        "wall_s": round(time.time() - t_start, 1),
    })
    print(json.dumps(rec, indent=2))
    return 0 if status == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
