#!/usr/bin/env bash
# GPU job queue: runs items one after another, never alongside another GPU job.
#
#   nohup scripts/queue.sh > telemetry/logs/queue.log 2>&1 &
#
# Before every GPU job it waits until no training or eval process is running
# (train.sh, mlx_lora_logged.py, mlx_lm.server, eval_local.py,
# concurrency_sweep.py), polling once a minute, so it never overlaps a run
# started outside the queue either.
#
# Training items run a 100-update smoke first (short name smoke-<name>) and
# use train.sh's current smoke criterion (scripts/smoke_check.py, recorded as
# smoke_verdict in telemetry/training.jsonl). A failed smoke is logged and the
# item is skipped (no full run, no eval); the queue moves on.
#
# Every item appends one line to telemetry/queue.jsonl with start, end, status.
# Each underlying run also writes its own telemetry (training.jsonl,
# eval.jsonl, curation.jsonl, concurrency.jsonl). No item calls a paid API.
#
# Items:
#   1 qwen-evals      wait for qwen7b-bf16-e1, then strict evals: adapter, base, base + refdoc_4k
#   2 llama8b-ungated build data/ungated (mechanical gate only), smoke + 1 epoch, strict eval
#   3 llama8b-4bit    smoke + 1 epoch on Meta-Llama-3.1-8B-Instruct-4bit, strict eval
#   4 llama70b-64k    Llama-3.3-70B-Instruct-4bit + refdoc_64k on test_sub, strict
#   5 llama8b-asis    llama8b base + refdoc_4k on test_sub, asis
#   6 concurrency     llama8b adapter, 1..32 parallel requests, 100 records each
#   7 qwen-asis       qwen7b adapter and qwen7b base on test_sub, asis
#   8 nemotron8b      bf16 MLX Llama-3.1-Nemotron-Nano-8B-v1 (mlx-community, else mlx_lm.convert),
#                     smoke + 1 epoch, strict evals: adapter, base, base + refdoc_4k
#
# Run a subset: ITEMS="3 4" scripts/queue.sh

set -uo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
PY="$ROOT/.venv/bin/python"
QLOG="telemetry/queue.jsonl"
ITEMS="${ITEMS:-1 2 3 4 5 6 7 8}"

LLAMA="mlx-community/Meta-Llama-3.1-8B-Instruct-bf16"
LLAMA_4BIT="mlx-community/Meta-Llama-3.1-8B-Instruct-4bit"
LLAMA_70B="mlx-community/Llama-3.3-70B-Instruct-4bit"
QWEN="mlx-community/Qwen2.5-7B-Instruct-bf16"

GPU_PATTERN='scripts/train\.sh|mlx_lora_logged\.py|mlx_lm\.server|scripts/eval_local\.py|scripts/concurrency_sweep\.py|mlx_lm\.convert'

ts() { date '+%Y-%m-%d %H:%M:%S'; }
say() { echo "[$(ts)] $*"; }

wait_gpu_free() {
  local first=1
  while pgrep -f "$GPU_PATTERN" >/dev/null; do
    if (( first )); then
      say "waiting for GPU: $(pgrep -fl "$GPU_PATTERN" | cut -c1-120 | tr '\n' ';')"
      first=0
    fi
    sleep 60
  done
}

# qlog <item> <start-epoch> <status> <detail>
qlog() {
  "$PY" - "$QLOG" "$1" "$2" "$3" "$4" <<'PYEOF'
import json, sys, subprocess
from datetime import datetime, timezone
path, item, start, status, detail = sys.argv[1:]
iso = lambda t: datetime.fromtimestamp(t, timezone.utc).isoformat()
end = datetime.now(timezone.utc).timestamp()
try:
    commit = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], text=True).strip()
except Exception:
    commit = None
rec = {"ts": iso(end), "step": "queue", "item": item, "start": iso(float(start)), "end": iso(end),
       "wall_s": round(end - float(start), 1), "status": status, "detail": detail, "git_commit": commit}
with open(path, "a") as f:
    f.write(json.dumps(rec) + "\n")
print(json.dumps(rec))
PYEOF
}

# last telemetry/training.jsonl field for a short name: train_field <name> <field>
train_field() {
  "$PY" - "$1" "$2" <<'PYEOF'
import json, sys
name, field = sys.argv[1:]
rows = [json.loads(l) for l in open("telemetry/training.jsonl") if l.strip()]
rows = [r for r in rows if r.get("short_name") == name and r.get("step") == "train"]
print(rows[-1].get(field) if rows else "")
PYEOF
}

# eval <name> <eval_local args...>; returns eval_local's exit code
run_eval() {
  local name="$1"; shift
  wait_gpu_free
  say "eval $name: $*"
  "$PY" scripts/eval_local.py --name "$name" "$@" > "telemetry/logs/eval-$name.out" 2>&1
  local rc=$?
  say "eval $name exit=$rc: $(tail -n 1 telemetry/eval.jsonl | cut -c1-200)"
  return $rc
}

# train_with_smoke <model> <name> [VAR=value ...]  (extra env for train.sh)
# returns 0 ok, 3 smoke failed, 1 other failure. Sets DETAIL.
train_with_smoke() {
  local model="$1" name="$2"; shift 2
  local smoke="smoke-$name"
  wait_gpu_free
  say "smoke $smoke ($model) $*"
  env "$@" EPOCHS=1 UPDATES_OVERRIDE=100 scripts/train.sh "$model" "$smoke" > "telemetry/logs/$smoke.nohup.out" 2>&1
  local rc=$? verdict status
  status=$(train_field "$smoke" status); verdict=$(train_field "$smoke" smoke_verdict)
  say "smoke $smoke exit=$rc status=$status verdict=$verdict"
  if [[ $rc -ne 0 || "$status" != "ok" ]]; then DETAIL="smoke $smoke run failed (exit $rc, status $status)"; return 1; fi
  if [[ "$verdict" != "pass" ]]; then
    DETAIL="smoke $smoke verdict=$verdict (val@100=$(train_field "$smoke" smoke_val_at_100), max rise=$(train_field "$smoke" smoke_max_rise))"
    return 3
  fi
  wait_gpu_free
  say "train $name ($model) $*"
  env "$@" EPOCHS=1 scripts/train.sh "$model" "$name" > "telemetry/logs/$name.nohup.out" 2>&1
  rc=$?; status=$(train_field "$name" status)
  say "train $name exit=$rc status=$status best_val=$(train_field "$name" best_val_loss) best_iter=$(train_field "$name" best_iter)"
  if [[ $rc -ne 0 || "$status" != "ok" || ! -s "adapters/$name/best/adapters.safetensors" ]]; then
    DETAIL="train $name failed (exit $rc, status $status)"; return 1
  fi
  DETAIL="smoke pass; trained $name, best_val=$(train_field "$name" best_val_loss) at update $(train_field "$name" best_iter)"
  return 0
}

# Run one item: item <label> <function>
item() {
  local label="$1" fn="$2" start rc status
  start=$(date +%s); DETAIL=""
  say "=== item $label: start"
  "$fn"; rc=$?
  case $rc in
    0) status="ok" ;;
    3) status="skipped: smoke failed" ;;
    *) status="failed (rc $rc)" ;;
  esac
  say "=== item $label: $status${DETAIL:+ - $DETAIL}"
  qlog "$label" "$start" "$status" "$DETAIL"
}

# --- items -------------------------------------------------------------------

item_qwen_evals() {
  # Wait for the full run (not just any GPU job) to end, then check it.
  while pgrep -f "scripts/train\.sh $QWEN qwen7b-bf16-e1" >/dev/null; do sleep 60; done
  local status; status=$(train_field qwen7b-bf16-e1 status)
  if [[ "$status" != "ok" || ! -s adapters/qwen7b-bf16-e1/best/adapters.safetensors ]]; then
    DETAIL="qwen7b-bf16-e1 not usable (status '$status', best/ missing?)"; return 1
  fi
  local fails=()
  run_eval qwen7b-adapter --model "$QWEN" --adapter adapters/qwen7b-bf16-e1/best --mode strict || fails+=(qwen7b-adapter)
  run_eval qwen7b-base    --model "$QWEN" --mode strict || fails+=(qwen7b-base)
  run_eval qwen7b-base-4k --model "$QWEN" --refdoc data/refdoc_4k.md --mode strict || fails+=(qwen7b-base-4k)
  DETAIL="qwen7b-bf16-e1 best_val=$(train_field qwen7b-bf16-e1 best_val_loss); evals failed: ${fails[*]:-none}"
  (( ${#fails[@]} == 0 ))
}

item_ungated() {
  "$PY" scripts/build_ungated.py --input data/raw_full.jsonl > telemetry/logs/build_ungated.out 2>&1 \
    || { DETAIL="build_ungated failed, see telemetry/logs/build_ungated.out"; return 1; }
  # Cosine decay_steps for this row count (same rule as configs/lora.yaml).
  "$PY" - <<'PYEOF' || { DETAIL="could not write configs/lora_ungated.yaml"; return 1; }
import math, re
rows = sum(1 for l in open("data/ungated/train.jsonl") if l.strip())
full = math.ceil(rows / 16)
decay = (full - 1) - (50 + 1)
src = open("configs/lora.yaml").read()
new, n = re.subn(r"arguments: \[5\.0e-5, \d+, 5\.0e-6\]", f"arguments: [5.0e-5, {decay}, 5.0e-6]", src)
assert n == 1
new = ("# Generated by scripts/queue.sh from configs/lora.yaml for data/ungated:\n"
       f"# {rows} train rows -> {full} updates per epoch -> decay_steps {decay}.\n") + new
open("configs/lora_ungated.yaml", "w").write(new)
print(f"configs/lora_ungated.yaml: rows={rows} updates={full} decay_steps={decay}")
PYEOF
  train_with_smoke "$LLAMA" llama8b-ungated-e1 DATA_DIR=data/ungated LORA_CONFIG=configs/lora_ungated.yaml || return $?
  local d="$DETAIL"
  run_eval llama8b-ungated-e1 --model "$LLAMA" --adapter adapters/llama8b-ungated-e1/best --mode strict \
    || { DETAIL="$d; eval failed"; return 1; }
  DETAIL="$d; eval ok"
}

item_4bit() {
  train_with_smoke "$LLAMA_4BIT" llama8b-4bit-e1 || return $?
  local d="$DETAIL"
  run_eval llama8b-4bit-e1 --model "$LLAMA_4BIT" --adapter adapters/llama8b-4bit-e1/best --mode strict \
    || { DETAIL="$d; eval failed"; return 1; }
  DETAIL="$d; eval ok"
}

item_70b() {
  # 64k-token prefill on 70B takes minutes: long request timeout. Prompt cache
  # capped at 32 GiB (one 64k-token KV cache is ~21 GB; the default keeps 10).
  run_eval llama70b-4bit-64k-sub --model "$LLAMA_70B" --refdoc data/refdoc_64k.md \
    --data data/test_sub.jsonl --mode strict --request-timeout 3600 \
    --server-args "--prompt-cache-bytes 34359738368" || { DETAIL="eval failed"; return 1; }
}

item_asis() {
  run_eval llama8b-base-4k-asis-sub --model "$LLAMA" --refdoc data/refdoc_4k.md \
    --data data/test_sub.jsonl --mode asis || { DETAIL="eval failed"; return 1; }
}

item_concurrency() {
  wait_gpu_free
  say "concurrency sweep"
  "$PY" scripts/concurrency_sweep.py --model "$LLAMA" --adapter adapters/llama8b-bf16-e1-v2/best \
    --levels 1,2,4,8,16,32 --per-level 100 > telemetry/logs/concurrency_sweep.out 2>&1
  local rc=$?
  DETAIL="$(grep -E '^c=' telemetry/logs/concurrency_sweep.out | tr '\n' ';' | cut -c1-600)"
  return $rc
}

item_qwen_asis() {
  local fails=()
  run_eval qwen7b-adapter-asis-sub --model "$QWEN" --adapter adapters/qwen7b-bf16-e1/best \
    --data data/test_sub.jsonl --mode asis || fails+=(qwen7b-adapter-asis-sub)
  run_eval qwen7b-base-asis-sub --model "$QWEN" --data data/test_sub.jsonl --mode asis || fails+=(qwen7b-base-asis-sub)
  DETAIL="evals failed: ${fails[*]:-none}"
  (( ${#fails[@]} == 0 ))
}

NEMO_HF="nvidia/Llama-3.1-Nemotron-Nano-8B-v1"
NEMO_LOCAL="models/nemotron8b-bf16"

# Picks the model for item 8: an mlx-community bf16 conversion if one exists
# (checked again at run time), else converts the NVIDIA weights (already
# bf16 safetensors) with mlx_lm.convert --dtype bfloat16 into models/ (gitignored).
# Writes one line to telemetry/convert.jsonl. Prints the model path/id.
nemotron_model() {
  "$PY" - "$NEMO_HF" "$NEMO_LOCAL" <<'PYEOF'
import json, subprocess, sys, time, urllib.request
from datetime import datetime, timezone
from pathlib import Path
hf, local = sys.argv[1:]
t0 = time.time()
rec = {"ts": None, "step": "convert", "source": hf, "git_commit": subprocess.run(
    ["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()}
found = []
try:
    url = "https://huggingface.co/api/models?author=mlx-community&search=Nemotron-Nano-8B-v1&limit=50"
    found = [m["id"] for m in json.load(urllib.request.urlopen(url, timeout=30))
             if "bf16" in m["id"].lower() and "4b" not in m["id"].lower()]
except Exception as e:
    rec["mlx_community_check_error"] = str(e)[:200]
rec["mlx_community_bf16"] = found
if found:
    model, rec["method"] = found[0], "mlx-community"
elif (Path(local) / "config.json").exists():
    model, rec["method"] = local, "existing local conversion"
else:
    cmd = [str(Path(sys.executable).parent / "mlx_lm.convert"), "--hf-path", hf, "--mlx-path", local, "--dtype", "bfloat16"]
    rec["cmd"] = " ".join(cmd)
    r = subprocess.run(cmd, capture_output=True, text=True)
    open("telemetry/logs/convert-nemotron8b.out", "w").write(r.stdout + r.stderr)
    rec["method"], rec["exit"] = "mlx_lm.convert", r.returncode
    model = local if r.returncode == 0 else ""
if model == local:
    rec["size_bytes"] = sum(f.stat().st_size for f in Path(local).rglob("*") if f.is_file())
rec.update(model=model, wall_s=round(time.time() - t0, 1), ts=datetime.now(timezone.utc).isoformat(),
           status="ok" if model else "failed")
with open("telemetry/convert.jsonl", "a") as f:
    f.write(json.dumps(rec) + "\n")
print(model)
PYEOF
}

item_nemotron() {
  wait_gpu_free
  say "nemotron: locate or convert $NEMO_HF"
  local model; model=$(nemotron_model | tail -n 1)
  if [[ -z "$model" ]]; then DETAIL="conversion failed, see telemetry/logs/convert-nemotron8b.out"; return 1; fi
  say "nemotron model: $model"
  train_with_smoke "$model" nemotron8b-bf16-e1 || return $?
  local d="$DETAIL" fails=()
  run_eval nemotron8b-adapter --model "$model" --adapter adapters/nemotron8b-bf16-e1/best --mode strict || fails+=(nemotron8b-adapter)
  run_eval nemotron8b-base    --model "$model" --mode strict || fails+=(nemotron8b-base)
  run_eval nemotron8b-base-4k --model "$model" --refdoc data/refdoc_4k.md --mode strict || fails+=(nemotron8b-base-4k)
  DETAIL="$d; model $model; evals failed: ${fails[*]:-none}"
  (( ${#fails[@]} == 0 ))
}

say "queue start: items $ITEMS (pid $$)"
for i in $ITEMS; do
  case $i in
    1) item qwen-evals      item_qwen_evals ;;
    2) item llama8b-ungated item_ungated ;;
    3) item llama8b-4bit    item_4bit ;;
    4) item llama70b-64k    item_70b ;;
    5) item llama8b-asis    item_asis ;;
    6) item concurrency     item_concurrency ;;
    7) item qwen-asis       item_qwen_asis ;;
    8) item nemotron8b      item_nemotron ;;
    *) say "unknown item $i" ;;
  esac
done
say "queue done"
