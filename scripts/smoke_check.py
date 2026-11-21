#!/usr/bin/env python3
"""Smoke-test verdict for a training run, from its metrics JSONL.

  .venv/bin/python scripts/smoke_check.py <metrics.jsonl> [--grad-accum 2]

Criterion (model-agnostic, current):
  val loss at update 100 < 1.5, and no rise > 1.0 between consecutive train
  readings after update 20 (both readings of a pair at update > 20).
Original criterion (smoke6, kept for the record; it assumes Llama's starting
loss and fails models that start higher, e.g. Qwen2.5 at val 11.2):
  val loss at update 100 < 1.5, and no train reading after update 20 > 3.0.

Updates are optimizer updates: train reading at micro-iteration i is update
i // grad_accum; the val logged as iteration v ran before micro-batch v + 1,
so it is the val "at update (v + 1) // grad_accum". A run shorter than 100
updates gets verdict "n/a".

Used by scripts/train.sh (fields merged into the telemetry line); prints the
same fields as JSON when run directly.
"""

from __future__ import annotations

import argparse
import json

VAL_UPDATE = 100
VAL_MAX = 1.5
AFTER_UPDATE = 20
MAX_RISE = 1.0
ORIG_MAX_TRAIN = 3.0

CRITERION = (f"val@{VAL_UPDATE} < {VAL_MAX} and no rise > {MAX_RISE} between consecutive "
             f"train readings after update {AFTER_UPDATE}")
ORIGINAL_CRITERION = (f"val@{VAL_UPDATE} < {VAL_MAX} and no train reading after update "
                      f"{AFTER_UPDATE} > {ORIG_MAX_TRAIN}")


def check(metrics_path: str, grad_accum: int) -> dict:
    recs = [json.loads(l) for l in open(metrics_path) if l.strip()]
    train = [(r["iteration"] // grad_accum, r["train_loss"]) for r in recs if r["kind"] == "train"]
    vals = {(r["iteration"] + 1) // grad_accum: r["val_loss"] for r in recs if r["kind"] == "val"}
    val100 = vals.get(VAL_UPDATE)
    late = [(u, l) for u, l in train if u > AFTER_UPDATE]
    rises = [(a[0], b[0], round(b[1] - a[1], 4)) for a, b in zip(late, late[1:])]
    max_rise = max(rises, key=lambda x: x[2]) if rises else None
    max_late = max(late, key=lambda x: x[1]) if late else None
    out = {
        "smoke_criterion": CRITERION,
        "smoke_original_criterion": ORIGINAL_CRITERION,
        "smoke_val_at_100": round(val100, 4) if val100 is not None else None,
        "smoke_max_rise": {"from_update": max_rise[0], "to_update": max_rise[1], "rise": max_rise[2]} if max_rise else None,
        "smoke_max_train_after_20": {"update": max_late[0], "train_loss": round(max_late[1], 4)} if max_late else None,
    }
    if val100 is None or not late:
        out["smoke_verdict"] = out["smoke_original_verdict"] = "n/a"
        return out
    val_ok = val100 < VAL_MAX
    out["smoke_verdict"] = "pass" if val_ok and all(r[2] <= MAX_RISE for r in rises) else "fail"
    out["smoke_original_verdict"] = "pass" if val_ok and all(l <= ORIG_MAX_TRAIN for _, l in late) else "fail"
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("metrics")
    ap.add_argument("--grad-accum", type=int, default=2)
    a = ap.parse_args()
    print(json.dumps(check(a.metrics, a.grad_accum), indent=2))
