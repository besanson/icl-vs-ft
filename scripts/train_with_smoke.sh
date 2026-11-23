#!/usr/bin/env bash
# Smoke, then full one-epoch run if the smoke passes (same gating as queue.sh).
#
#   nohup scripts/train_with_smoke.sh <base-model-id> <short-name> [VAR=value ...] \
#     > telemetry/logs/<short-name>.runner.out 2>&1 &
#
# Smoke: 100 updates as smoke-<short-name>, judged by train.sh's current criterion
# (scripts/smoke_check.py, smoke_verdict in telemetry/training.jsonl). The full run
# starts only on smoke_verdict == pass. Extra VAR=value pairs go to train.sh's
# environment (e.g. LORA_CONFIG=configs/lora_lr1e4.yaml). train.sh writes the
# telemetry line for each run; this script adds one line to telemetry/queue.jsonl.
set -u
cd "$(dirname "$0")/.."
[[ $# -ge 2 ]] || { echo "usage: $0 <base-model-id> <short-name> [VAR=value ...]" >&2; exit 2; }
MODEL="$1"; NAME="$2"; shift 2
SMOKE="smoke-$NAME"
PY=.venv/bin/python
say() { echo "[$(date '+%F %T')] $*"; }
field() {  # last telemetry/training.jsonl value of $2 for short_name $1
  "$PY" -c 'import json,sys
v=None
for l in open("telemetry/training.jsonl"):
    d=json.loads(l)
    if d.get("short_name")==sys.argv[1] and sys.argv[2] in d: v=d[sys.argv[2]]
print(v)' "$1" "$2"
}
log() {
  "$PY" -c 'import json,sys,datetime
print(json.dumps({"ts":datetime.datetime.now(datetime.timezone.utc).isoformat(),"step":"train_with_smoke",
  "name":sys.argv[1],"model":sys.argv[2],"env":sys.argv[3],"outcome":sys.argv[4],"detail":sys.argv[5]}))' \
    "$NAME" "$MODEL" "$*" "$OUTCOME" "$DETAIL" >> telemetry/queue.jsonl
}

say "smoke $SMOKE ($MODEL) $*"
env "$@" EPOCHS=1 UPDATES_OVERRIDE=100 scripts/train.sh "$MODEL" "$SMOKE" > "telemetry/logs/$SMOKE.nohup.out" 2>&1
rc=$?; status=$(field "$SMOKE" status); verdict=$(field "$SMOKE" smoke_verdict)
say "smoke exit=$rc status=$status verdict=$verdict val@100=$(field "$SMOKE" smoke_val_at_100) max_rise=$(field "$SMOKE" smoke_max_rise)"
if [[ $rc -ne 0 || "$status" != "ok" ]]; then
  OUTCOME=failed; DETAIL="smoke run failed (exit $rc, status $status)"; log "$@"; say "$DETAIL"; exit 1
fi
if [[ "$verdict" != "pass" ]]; then
  OUTCOME=smoke_failed; DETAIL="smoke verdict=$verdict"; log "$@"; say "$DETAIL; full run not started"; exit 3
fi

say "train $NAME ($MODEL) $*"
env "$@" EPOCHS=1 scripts/train.sh "$MODEL" "$NAME" > "telemetry/logs/$NAME.nohup.out" 2>&1
rc=$?; status=$(field "$NAME" status)
DETAIL="best_val=$(field "$NAME" best_val_loss) best_iter=$(field "$NAME" best_iter) wall_s=$(field "$NAME" wall_s) Wh=$(field "$NAME" watt_hours)"
say "train exit=$rc status=$status $DETAIL"
if [[ $rc -ne 0 || "$status" != "ok" || ! -s "adapters/$NAME/best/adapters.safetensors" ]]; then
  OUTCOME=failed; DETAIL="train failed (exit $rc, status $status)"; log "$@"; exit 1
fi
OUTCOME=ok; log "$@"
say "done"
