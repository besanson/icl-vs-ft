# ICL vs Fine-Tuning TCO Testbed

`data/rejected.jsonl` is not tracked in git: regenerate it (with `data/clean.jsonl` and the train/valid/test splits) from `data/raw_full.jsonl` (the full `scripts/curate.py` output; `data/raw.jsonl` is a 200-record sample) with `python gates/dq_gate.py --input data/raw_full.jsonl` (the gate defaults to `data/raw.jsonl`).
