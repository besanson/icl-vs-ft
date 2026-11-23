#!/usr/bin/env bash
# Label-drift test (scripts/build_drift.py builds the inputs).
#
# For k in 10, 100, 500, a query stream of k pre-swap records, then the
# 225 relabelled test_sub records:
#   frontier arm  eval_claude with data/refdoc_4k.md for the pre records, then
#                 data/refdoc_4k_drift_k{k}.md (the updated document) for the post records
#   adapter arm   eval_local, Llama-3.1-8B + adapters/llama8b-bf16-e1-v2/best, no
#                 document and no retraining, on the same records
#
# Budget gate first for the whole experiment (CLAUDE.md rule 2), then again per
# Claude run inside eval_claude.py. MAX_USD_PER_RUN defaults to 10 here: the
# expected cost is under USD 10.
#
# The cache sweep shares the refdoc_4k prefix, so it is paused while the pre-swap
# runs could warm its cache entry, and restarted 6 minutes after the last of them.
set -u
cd "$(dirname "$0")/.."
PY=.venv/bin/python
export MAX_USD_PER_RUN="${MAX_USD_PER_RUN:-10}"
KS="${KS:-10 100 500}"
MODEL=claude-sonnet-5-5
LLAMA=mlx-community/Meta-Llama-3.1-8B-Instruct-bf16
ADAPTER=adapters/llama8b-bf16-e1-v2/best
say() { echo "[$(date '+%F %T')] $*"; }

# Whole-experiment estimate: every Claude request priced with the larger
# (drift) document as prefix, one cache write per run (6 runs), the rest reads,
# ~700 Claude tokens of other input per request, 128 output tokens each.
n=0; runs=0
for k in $KS; do n=$((n + k + 225)); runs=$((runs + 2)); done
gate=$($PY gates/budget_gate.py --run "drift_run:k=${KS// /,}" --model $MODEL \
  --requests $n --prefix-tokens 6200 --other-input-tokens $((n * 700)) \
  --max-output-tokens 128 --cached --concurrency $runs)
rc=$?
say "budget gate: $gate"
echo "{\"ts\": \"$(date -u +%FT%TZ)\", \"step\": \"drift_run_gate\", \"gate\": $gate}" >> telemetry/drift.jsonl
[ $rc -eq 0 ] || { say "blocked by the budget gate"; exit 1; }

adapter_arm() {
  for k in $KS; do
    for ph in pre post; do
      say "adapter k=$k $ph"
      $PY scripts/eval_local.py --name drift-k$k-adapter-$ph --model $LLAMA --adapter $ADAPTER \
        --data data/drift/k${k}_$ph.jsonl --mode strict > telemetry/logs/eval-drift-k$k-adapter-$ph.out 2>&1
      say "adapter k=$k $ph exit=$?"
    done
  done
}
adapter_arm &
APID=$!

say "pausing cache sweep"; touch telemetry/cache_sweep/STOP
while pgrep -f scripts/cache_sweep.py >/dev/null; do sleep 5; done
for k in $KS; do
  say "frontier k=$k pre (refdoc_4k)"
  $PY scripts/eval_claude.py --name drift-k$k-sonnet-pre --model $MODEL --refdoc data/refdoc_4k.md \
    --data data/drift/k${k}_pre.jsonl --mode strict > telemetry/logs/eval-drift-k$k-sonnet-pre.out 2>&1
  say "frontier k=$k pre exit=$?"
  say "frontier k=$k post (refdoc_4k_drift_k$k)"
  $PY scripts/eval_claude.py --name drift-k$k-sonnet-post --model $MODEL --refdoc data/refdoc_4k_drift_k$k.md \
    --data data/drift/k${k}_post.jsonl --mode strict > telemetry/logs/eval-drift-k$k-sonnet-post.out 2>&1
  say "frontier k=$k post exit=$?"
done
say "waiting 6 min for the refdoc_4k cache entry to expire before restarting the sweep"; sleep 360
rm -f telemetry/cache_sweep/STOP
nohup $PY scripts/cache_sweep.py >> telemetry/logs/cache_sweep.log 2>&1 &
say "cache sweep restarted pid $!"

wait $APID
say "done"
