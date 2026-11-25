#!/usr/bin/env bash
# Regenerate the test set from the OpenOrca source and check it against data/SHA256SUMS.
#
#   scripts/regenerate_test.sh            # in a fresh clone; about 25 minutes, network required
#
# Ordered steps (seed 42 throughout; OpenOrca revision pinned in scripts/curate.py):
#   1. scripts/curate.py   streams Open-Orca/OpenOrca @ e9c87b4abb2609913751f9b26553fdb9c061796c
#                          and keeps 16,442 structured-output records -> data/raw_full.jsonl
#   2. gates/dq_gate.py    gate, normalize, seeded 80/10/10 split -> data/{clean,rejected,train,valid,test}.jsonl
#   3. scripts/make_test_sub.py  200 classification records (seed 42) + every entity record -> data/test_sub.jsonl
#   4. scripts/make_test_ids.py  the id of every line of data/test.jsonl -> data/test_ids.json
#   5. gzip -n -9          deterministic data/test.jsonl.gz (the committed form of test.jsonl, kept under 1 MB)
#   6. shasum -a 256 -c data/SHA256SUMS
# It overwrites data/*.jsonl in the tree it runs in.
set -euo pipefail
cd "$(dirname "$0")/.."
PY=${PY:-.venv/bin/python}
"$PY" scripts/curate.py --out data/raw_full.jsonl --limit 25000
"$PY" gates/dq_gate.py --input data/raw_full.jsonl --seed 42
"$PY" scripts/make_test_sub.py
"$PY" scripts/make_test_ids.py
gzip -n -9 -c data/test.jsonl > data/test.jsonl.gz
shasum -a 256 -c data/SHA256SUMS
