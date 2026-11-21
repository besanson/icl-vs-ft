#!/usr/bin/env python3
"""Build the ungated training set: mechanical gate checks only.

  .venv/bin/python scripts/build_ungated.py [--input data/raw_full.jsonl]

Runs the six mechanical constraints of gates/dq_gate.py (c_utf8, c_unique_id,
c_complete, c_json_parses, c_english, c_no_pii) and nothing else: no answer
normalization, so responses keep their original (often long, step-by-step)
text, and no `no_extractable_answer` rejection.

Split: dq_gate's procedure with the same seed (sort by id, random.Random(42)
shuffle, 80/10/10). Because the pool is larger than the gated one, that
shuffle puts some records of the gated data/test.jsonl into the ungated train
or valid split; those are removed so the ungated model can be evaluated on the
same data/test.jsonl without leakage (counts are in the telemetry line).

Outputs:
  data/ungated/{train,valid,test}.jsonl   mlx-lm chat format (train.sh DATA_DIR)
  data/train_ungated.jsonl                copy of data/ungated/train.jsonl
  telemetry/curation.jsonl                one line, step "ungated"
"""

from __future__ import annotations

import argparse
import json
import random
import shutil
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "gates"))
import dq_gate as g  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", type=Path, default=ROOT / "data" / "raw_full.jsonl")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--gated-test", type=Path, default=ROOT / "data" / "test.jsonl")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "data" / "ungated")
    args = ap.parse_args()

    records = g.read_records(args.input)
    ctx = g.Context(Counter(r.record_id() for r in records))
    gate = g.PreActionGate()
    kept, by_reason = [], Counter()
    for rec in records:
        dec = gate.evaluate(rec, ctx)
        if dec.admitted:
            kept.append({k: rec.data[k] for k in g.FIELDS})
        else:
            by_reason[dec.firing[0]] += 1

    pool = sorted(kept, key=lambda d: d["id"])
    random.Random(args.seed).shuffle(pool)
    n = len(pool)
    n_train, n_valid = int(n * 0.8), int(n * 0.1)
    splits = {"train": pool[:n_train], "valid": pool[n_train:n_train + n_valid], "test": pool[n_train + n_valid:]}

    # Gated test records are identified by (system, question): their gated
    # response is normalized, so it differs from the raw one.
    gated_test = set()
    for line in open(args.gated_test):
        m = json.loads(line)["messages"]
        gated_test.add((m[0]["content"], m[1]["content"]))
    removed = {}
    for name in ("train", "valid"):
        before = len(splits[name])
        splits[name] = [d for d in splits[name] if (d["system"], d["question"]) not in gated_test]
        removed[name] = before - len(splits[name])

    args.out_dir.mkdir(parents=True, exist_ok=True)
    for name, rows in splits.items():
        g.write_jsonl(args.out_dir / f"{name}.jsonl", [g.to_chat(d) for d in rows])
    shutil.copyfile(args.out_dir / "train.jsonl", ROOT / "data" / "train_ungated.jsonl")

    rec = {
        "ts": datetime.now(timezone.utc).isoformat(), "step": "ungated", "git_commit": g.git_commit(),
        "input": g.rel(args.input), "seed": args.seed, "total": len(records), "passed_mechanical": n,
        "rejected_by_reason": {c["id"]: by_reason[c["id"]] for c in g.SPEC},
        "normalization": "skipped", "no_extractable_answer_rejection": "skipped",
        "splits": {k: len(v) for k, v in splits.items()},
        "removed_gated_test_overlap": removed, "out_dir": g.rel(args.out_dir),
    }
    with open(ROOT / "telemetry" / "curation.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(json.dumps(rec, indent=2))
    return 0 if splits["train"] else 1


if __name__ == "__main__":
    sys.exit(main())
