#!/usr/bin/env python3
"""Write data/test_ids.json: the OpenOrca id of every line of data/test.jsonl, in file order.

data/test.jsonl is in mlx-lm chat format and carries no ids; ids are recovered by
matching (system, user, assistant) against data/clean.jsonl, as eval_common does.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import eval_common as ec  # noqa: E402


def main() -> int:
    recs = ec.load_records(ec.ROOT / "data" / "test.jsonl")
    out = {"source": "data/test.jsonl", "order": "line order", "ids": [r["id"] for r in recs]}
    (ec.ROOT / "data" / "test_ids.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"test_ids: {len(recs)} ids")
    return 0


if __name__ == "__main__":
    sys.exit(main())
