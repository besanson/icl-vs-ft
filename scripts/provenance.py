#!/usr/bin/env python3
"""Attribute every curated record to the OpenOrca file it came from.

  .venv/bin/python scripts/provenance.py

scripts/curate.py streamed load_dataset("Open-Orca/OpenOrca", split="train"),
i.e. both data files: 1M-GPT4-Augmented.parquet (GPT-4 responses) and
3_5M-GPT3_5-Augmented.parquet (GPT-3.5-turbo responses). This streams each file
separately and matches records of data/raw_full.jsonl (the full curate.py output;
data/raw.jsonl is a 200-record sample) on (id, response).

Outputs: data/provenance.json (id -> source file; ignored by git if large),
counts per split in telemetry/curation.jsonl (step "provenance").
"""
from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from datasets import load_dataset

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import eval_common as ec  # noqa: E402

FILES = {"gpt-4": "1M-GPT4-Augmented.parquet", "gpt-3.5-turbo": "3_5M-GPT3_5-Augmented.parquet"}


def h(s: str) -> str:
    return hashlib.sha1(s.encode("utf-8")).hexdigest()


def main() -> int:
    raw = {}
    for l in open(ROOT / "data" / "raw_full.jsonl"):
        r = json.loads(l)
        raw.setdefault(r["id"], set()).add(h(r["response"]))
    src: dict[str, list[str]] = {}
    scanned = {}
    for label, fn in FILES.items():
        ds = load_dataset("Open-Orca/OpenOrca", data_files=fn, split="train", streaming=True)
        n = 0
        for ex in ds:
            n += 1
            hs = raw.get(ex["id"])
            if hs and h(ex["response"]) in hs:
                src.setdefault(ex["id"], []).append(label)
        scanned[label] = n
        print(f"{fn}: {n:,} rows scanned, matched so far {len(src):,}", flush=True)
    (ROOT / "data" / "provenance.json").write_text(json.dumps(src, sort_keys=True) + "\n")

    def label(i):
        s = src.get(i)
        return "unmatched" if not s else ("both" if len(set(s)) > 1 else s[0])

    out = {"raw": Counter(label(i) for i in raw)}
    for split in ("train", "valid", "test", "test_sub", "clean"):
        p = ROOT / "data" / f"{split}.jsonl"
        if p.exists():
            recs = [json.loads(l) for l in open(p)]
            ids = [r["id"] for r in recs] if all("id" in r for r in recs) else [r["id"] for r in ec.load_records(p)]
            out[split] = Counter(label(i) for i in ids)
    for k, v in out.items():
        print(k, dict(v))
    with open(ROOT / "telemetry" / "curation.jsonl", "a") as f:
        f.write(json.dumps({"ts": datetime.now(timezone.utc).isoformat(), "step": "provenance",
                            "git_commit": ec.git_commit(), "files": FILES, "rows_scanned": scanned,
                            "by_split": {k: dict(v) for k, v in out.items()}}) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
