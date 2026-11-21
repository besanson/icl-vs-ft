#!/usr/bin/env bash
# LoRA fine-tune with mlx_lm.lora, measuring CPU+GPU energy via powermetrics.
#
# Usage: scripts/train.sh <base-model-id> <short-name>
#   e.g. scripts/train.sh mlx-community/Qwen2.5-7B-Instruct-4bit qwen7b
#
# Outputs:
#   adapters/<short-name>/                 LoRA adapter
#   telemetry/energy/<short-name>.txt      raw powermetrics log
#   telemetry/logs/<short-name>.train.log  mlx_lm console output
#   telemetry/logs/<short-name>.metrics.jsonl  per-report train/val metrics
#   telemetry/training.jsonl               one summary line per run (always written)
#
# Needs a NOPASSWD sudoers rule for /usr/bin/powermetrics (uses sudo -n).

set -euo pipefail

if [[ $# -ne 2 ]]; then
  echo "usage: $0 <base-model-id> <short-name>" >&2
  exit 2
fi

MODEL="$1"
NAME="$2"

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

PY="$ROOT/.venv/bin/python"
[[ -x "$PY" ]] || PY="$(command -v python3)"

BATCH=8
EPOCHS="${EPOCHS:-3}"   # override with EPOCHS=1 scripts/train.sh ...
TRAIN_FILE="data/train.jsonl"
ADAPTER_DIR="adapters/$NAME"
ENERGY_LOG="telemetry/energy/$NAME.txt"
TRAIN_LOG="telemetry/logs/$NAME.train.log"
METRICS_LOG="telemetry/logs/$NAME.metrics.jsonl"
SUMMARY="telemetry/training.jsonl"
LORA_CONFIG="configs/lora.yaml"

[[ -s "$LORA_CONFIG" ]] || { echo "missing $LORA_CONFIG" >&2; exit 1; }
[[ "$EPOCHS" =~ ^[1-9][0-9]*$ ]] || { echo "EPOCHS must be a positive integer" >&2; exit 2; }
[[ -s "$TRAIN_FILE" ]] || { echo "missing $TRAIN_FILE" >&2; exit 1; }
N_TRAIN=$(grep -c . "$TRAIN_FILE")
ITERS=$(( (N_TRAIN * EPOCHS + BATCH - 1) / BATCH ))   # ceil(epochs * rows / batch)
if [[ -n "${ITERS_OVERRIDE:-}" ]]; then               # e.g. ITERS_OVERRIDE=20 for smoke tests
  [[ "$ITERS_OVERRIDE" =~ ^[0-9]+$ ]] || { echo "ITERS_OVERRIDE must be an integer" >&2; exit 2; }
  ITERS="$ITERS_OVERRIDE"
fi

mkdir -p "$ADAPTER_DIR" telemetry/energy telemetry/logs
: > "$TRAIN_LOG"
: > "$METRICS_LOG"

echo "model=$MODEL name=$NAME train_rows=$N_TRAIN epochs=$EPOCHS iters=$ITERS"

# --- energy sampling -------------------------------------------------------
# Only /usr/bin/powermetrics is NOPASSWD in sudoers, so no other sudo calls.
# powermetrics (root) writes line-buffered into a pipe read by a user-owned
# `grep`, which keeps only the lines the parser below needs (sample headers
# with elapsed ms, CPU Power, GPU Power) -- ~1% of the raw output. To stop it
# we kill `grep`; powermetrics then dies of SIGPIPE on its next write. The
# log file is created by our shell, so it's user-owned.
rm -f "$ENERGY_LOG"
PM_ERR="telemetry/logs/$NAME.powermetrics.err"
sudo -n /usr/bin/powermetrics --samplers cpu_power,gpu_power -i 1000 -b 1 2>"$PM_ERR" \
  | grep --line-buffered -E '^\*\*\* Sampled system activity|^(CPU|GPU) Power:' > "$ENERGY_LOG" &
PM_PID=$!   # the `grep` end of the pipe

stop_powermetrics() {
  if [[ -n "${PM_PID:-}" ]]; then
    kill "$PM_PID" 2>/dev/null || true
    wait "$PM_PID" 2>/dev/null || true
    sleep 1.5   # give powermetrics its next write -> SIGPIPE -> exit
  fi
  PM_PID=""
}
trap stop_powermetrics EXIT

sleep 2   # let powermetrics take its first sample
if ! kill -0 "$PM_PID" 2>/dev/null || [[ ! -s "$ENERGY_LOG" ]]; then
  echo "powermetrics failed to start:" >&2; cat "$PM_ERR" >&2
  exit 1
fi

# --- training --------------------------------------------------------------
START=$(date +%s)
set +e
MLX_METRICS_FILE="$METRICS_LOG" PYTHONUNBUFFERED=1 \
"$PY" scripts/mlx_lora_logged.py \
  --model "$MODEL" \
  --train \
  --data data \
  --fine-tune-type lora \
  --num-layers 32 \
  --batch-size "$BATCH" \
  --max-seq-length 4096 \
  --learning-rate 2e-4 \
  --iters "$ITERS" \
  --steps-per-eval 200 \
  --val-batches 10 \
  --save-every 400 \
  --adapter-path "$ADAPTER_DIR" \
  --config "$LORA_CONFIG" \
  --grad-checkpoint \
  --mask-prompt \
  2>&1 | tee "$TRAIN_LOG"
TRAIN_STATUS=${PIPESTATUS[0]}
set -e
END=$(date +%s)
WALL=$(( END - START ))

stop_powermetrics

# --- summary line ----------------------------------------------------------
GIT_COMMIT=$(git rev-parse --short HEAD 2>/dev/null || echo unknown)

"$PY" - "$ENERGY_LOG" "$METRICS_LOG" "$TRAIN_LOG" "$SUMMARY" \
  "$MODEL" "$NAME" "$ITERS" "$WALL" "$TRAIN_STATUS" "$GIT_COMMIT" "$N_TRAIN" "$ADAPTER_DIR" "$LORA_CONFIG" "$EPOCHS" <<'PYEOF'
import json, re, sys
from datetime import datetime, timezone

(energy_log, metrics_log, train_log, summary, model, name, iters, wall,
 status, commit, n_train, adapter_dir, lora_config, epochs) = sys.argv[1:]

# powermetrics: each sample starts with "*** Sampled system activity (...) (1001.23ms elapsed) ***"
# followed by "CPU Power: N mW" and "GPU Power: N mW". Energy = sum(P * dt).
# Both samplers print a "GPU Power" line, so count only the first CPU/GPU
# line within each sample.
cpu_mj = gpu_mj = 0.0   # millijoules
samples = 0
total_ms = 0.0
dt_ms = None
seen = set()
per_sample = []   # [unix_ts, dt_ms, cpu_mW, gpu_mW] for windowed averages
try:
    text = open(energy_log, errors="replace").read()
except OSError:
    text = ""
for line in text.splitlines():
    m = re.search(r"\(([\d.]+)ms elapsed\)", line)
    if m:
        dt_ms = float(m.group(1)); samples += 1; total_ms += dt_ms; seen = set()
        ts = re.search(r"activity \((\w{3} \w{3} +\d+ [\d:]+ \d{4} [+-]\d{4})\)", line)
        try:
            t = datetime.strptime(ts.group(1), "%a %b %d %H:%M:%S %Y %z").timestamp()
        except (AttributeError, ValueError):
            t = None
        per_sample.append([t, dt_ms, 0.0, 0.0])
        continue
    m = re.match(r"\s*(CPU|GPU) Power:\s*([\d.]+)\s*mW", line)
    if m and dt_ms is not None and m.group(1) not in seen:
        seen.add(m.group(1))
        e = float(m.group(2)) * dt_ms / 1000.0   # mW * s = mJ
        if m.group(1) == "CPU": cpu_mj += e; per_sample[-1][2] = float(m.group(2))
        else: gpu_mj += e; per_sample[-1][3] = float(m.group(2))
to_wh = lambda mj: mj / 1000.0 / 3600.0
energy = {
    "watt_hours": round(to_wh(cpu_mj + gpu_mj), 6) if samples else None,
    "cpu_wh": round(to_wh(cpu_mj), 6) if samples else None,
    "gpu_wh": round(to_wh(gpu_mj), 6) if samples else None,
    "avg_cpu_w": round(cpu_mj / total_ms, 2) if total_ms else None,   # mJ/ms = W
    "avg_gpu_w": round(gpu_mj / total_ms, 2) if total_ms else None,
    "energy_samples": samples,
}

# metrics from the callback JSONL (exact values, not scraped from console)
peak_gb = None; val_loss = None; val_iter = None; train_loss = None
try:
    for line in open(metrics_log):
        r = json.loads(line)
        if r["kind"] == "train":
            peak_gb = max(peak_gb or 0.0, r["peak_memory"])
            train_loss = r["train_loss"]
        elif r["kind"] == "val":
            val_loss = r["val_loss"]; val_iter = r["iteration"] + 1
except (OSError, ValueError, KeyError):
    pass

# Average power during training steps only: from the end of the first val
# pass to the last train report, minus any val passes in between (each val
# record carries its end time t and its duration val_time).
train_cpu_w = train_gpu_w = None
try:
    recs = [json.loads(l) for l in open(metrics_log)]
    vals = [r for r in recs if r["kind"] == "val"]
    trains = [r for r in recs if r["kind"] == "train"]
    if vals and trains:
        start, end = vals[0]["t"], trains[-1]["t"]
        gaps = [(v["t"] - v["val_time"], v["t"]) for v in vals[1:]]
        in_train = lambda t: start <= t <= end and not any(a <= t <= b for a, b in gaps)
        win = [s for s in per_sample if s[0] is not None and in_train(s[0])]
        ms = sum(s[1] for s in win)
        if ms:
            train_cpu_w = round(sum(s[1] * s[2] for s in win) / ms / 1000, 2)
            train_gpu_w = round(sum(s[1] * s[3] for s in win) / ms / 1000, 2)
except (OSError, ValueError, KeyError):
    pass

# fallback: last "<iter>  val <loss>" line in the console log
if val_loss is None:
    try:
        hits = re.findall(r"^\s*(\d+)\s+val\s+([\d.]+)", open(train_log).read(), re.M)
        if hits: val_iter, val_loss = int(hits[-1][0]), float(hits[-1][1])
    except OSError:
        pass

rec = {
    "ts": datetime.now(timezone.utc).isoformat(),
    "step": "train",
    "git_commit": commit,
    "status": "ok" if status == "0" else f"failed (exit {status})",
    "model": model,
    "short_name": name,
    "train_rows": int(n_train),
    "epochs": int(epochs),
    "iters": int(iters),
    "wall_s": int(wall),
    "peak_memory_gb": round(peak_gb, 3) if peak_gb is not None else None,
    **energy,
    "train_cpu_w": train_cpu_w,   # training steps only (excl. load + val)
    "train_gpu_w": train_gpu_w,
    "final_val_loss": round(val_loss, 4) if val_loss is not None else None,
    "final_val_iter": val_iter,
    "final_train_loss": round(train_loss, 4) if train_loss is not None else None,
    "lora_config": lora_config,
    "adapter_path": adapter_dir,
    "energy_log": energy_log,
    "train_log": train_log,
}
with open(summary, "a") as f:
    f.write(json.dumps(rec) + "\n")
print(json.dumps(rec, indent=2))
PYEOF

exit "$TRAIN_STATUS"
