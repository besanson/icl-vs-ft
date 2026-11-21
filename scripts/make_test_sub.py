#!/usr/bin/env python3
"""Build data/test_sub.jsonl for long-context runs: 200 classification records
sampled from data/test.jsonl with seed 42, plus every entity record. Records
keep test.jsonl order and gain `id` and `family` fields. The chosen ids go to
data/test_sub_ids.json. (4k runs use the full data/test.jsonl.)"""

import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eval_common as ec  # noqa: E402

N_CLASSIFICATION = 200
SEED = 42


def main() -> int:
    recs = ec.load_records(ec.ROOT / "data" / "test.jsonl")
    cls = sorted(r["id"] for r in recs if r["family"] == "classification")
    ent = [r["id"] for r in recs if r["family"] == "entity"]
    picked = set(random.Random(SEED).sample(cls, N_CLASSIFICATION))   # sorted pool: order-independent
    keep = [r for r in recs if r["id"] in picked or r["family"] == "entity"]
    with open(ec.ROOT / "data" / "test_sub.jsonl", "w") as f:
        for r in keep:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    ids = {
        "source": "data/test.jsonl", "seed": SEED,
        "classification": [r["id"] for r in keep if r["family"] == "classification"],
        "entity": [r["id"] for r in keep if r["family"] == "entity"],
    }
    (ec.ROOT / "data" / "test_sub_ids.json").write_text(json.dumps(ids, indent=2) + "\n")
    print(f"test_sub: {len(ids['classification'])} classification + {len(ids['entity'])} entity "
          f"= {len(keep)} records (of {len(recs)}; {len(ent)} entity in source)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
