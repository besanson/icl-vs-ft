#!/usr/bin/env python3
"""Curate structured-output examples from Open-Orca/OpenOrca.

Streams the dataset from Hugging Face and keeps records whose system prompt or
question asks for structured output (JSON, a table, a list of fields,
classification into given labels, or named-entity extraction). Records are
dropped if the response is shorter than 20 or longer than 1500 tokens, or if
the question text was already seen. Stops after --limit kept records (default 25,000).

Output: data/raw.jsonl with fields id, system, question, response.
Telemetry: one JSONL line appended to telemetry/curate.jsonl per run.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import tiktoken
from datasets import load_dataset

ROOT = Path(__file__).resolve().parent.parent


def rel(p: Path) -> str:
    """Path relative to the repo root (for telemetry/manifests); absolute only if outside it."""
    try:
        return p.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(p)

DATASET = "Open-Orca/OpenOrca"
# Hugging Face dataset commit the study used (unchanged since 2025-02-19).
REVISION = "e9c87b4abb2609913751f9b26553fdb9c061796c"
ENCODING = "cl100k_base"

# --- Structured-output detectors -------------------------------------------
# Each detector is a list of regexes; a record matches the category if any
# regex matches the system prompt or the question. Order matters only for
# which category is credited in the summary (first match wins).

_I = re.IGNORECASE

# Marker that a fixed label set is supplied alongside a classification ask.
_LABEL_SET = (
    r"(options?\s*[:\-]|choose (from|between|one)|select (from|one)|one of the following"
    r"|following (categories|labels|classes)|categories\s*:|labels?\s*:|classes\s*:"
    r"|\bas\b[^.?\n]{1,60}\bor\b)"
)

DETECTORS: dict[str, list[re.Pattern[str]]] = {
    "json": [
        re.compile(r"\b(in|as|into|to|return|output|respond with|reply with|valid|format\w*)\s+(a\s+)?(valid\s+)?json\b", _I),
        re.compile(r"\bjson\s+(format|object|array|output|response|schema)\b", _I),
    ],
    # Require an output-request verb so that tasks which merely *mention* an
    # input table / dictionary / attribute list are not counted.
    "table": [
        re.compile(
            r"\b(output|present|format|organi[sz]e|arrange|put|summari[sz]e|display|write|return|show|list)\b"
            r"[^.?\n]{0,40}?\b(in|into|as)\s+(a|an)\s+(markdown\s+|html\s+|simple\s+)?table\b",
            _I,
        ),
        re.compile(
            r"\b(create|generate|produce|draw up|construct)\s+(a|an)\s+(markdown\s+|html\s+|comparison\s+)?table\s+"
            r"(of|with|that|showing|listing|comparing|summari[sz]ing|containing)\b",
            _I,
        ),
        re.compile(r"\b(markdown|html)\s+table\b", _I),
        re.compile(r"\b(in|as|into)\s+(a\s+)?tabular\s+(form|format)\b", _I),
        re.compile(r"\b(in|as|into|to)\s+(a\s+)?(csv|tsv)\b", _I),
    ],
    "fields": [
        re.compile(
            r"\b(extract|output|return|fill in|populate|provide values for)\b[^.?\n]{0,40}"
            r"\bthe following (fields|attributes|keys)\b",
            _I,
        ),
        re.compile(r"\b(output|return|respond with|format)\b[^.?\n]{0,40}\bkey[- ]value pairs?\b", _I),
        re.compile(r"\bwith (the )?(following )?fields\s*:", _I),
    ],
    "classification": [
        re.compile(r"\b(classify|categori[sz]e|label)\b[^\n]{0,300}" + _LABEL_SET, _I | re.DOTALL),
        re.compile(r"\b(pick|choose|select)\s+(one|a|the|the correct|the best)\s+(category|label|class)\b", _I),
        re.compile(r"\bwhich (category|class|label) does\b", _I),
    ],
    "ner": [
        re.compile(r"\b(identify|extract|generate|find|list|tag|recogni[sz]e|label)\b[^.?\n]{0,40}\bnamed[- ]entit(y|ies)\b", _I),
        re.compile(r"\bNER\b"),
        re.compile(r"\bentity (extraction|recognition|recognizer)\b", _I),
        re.compile(r"\bextract (all |the )*(names|entities|people|persons|organi[sz]ations|locations|places|dates)\b", _I),
    ],
}


def detect(system: str, question: str) -> str | None:
    text = f"{system}\n{question}"
    for category, patterns in DETECTORS.items():
        if any(p.search(text) for p in patterns):
            return category
    return None


def question_key(question: str) -> bytes:
    """Hash of the normalised question text (whitespace-collapsed, case-folded)."""
    norm = " ".join(question.split()).casefold()
    return hashlib.sha1(norm.encode("utf-8")).digest()


def git_commit() -> str | None:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except Exception:
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=ROOT / "data" / "raw.jsonl")
    ap.add_argument("--limit", type=int, default=25_000, help="stop after this many kept records")
    ap.add_argument("--min-tokens", type=int, default=20)
    ap.add_argument("--max-tokens", type=int, default=1500)
    ap.add_argument("--max-scan", type=int, default=None, help="optional cap on records scanned (for testing)")
    ap.add_argument("--telemetry", type=Path, default=ROOT / "telemetry" / "curate.jsonl")
    ap.add_argument("--revision", default=REVISION, help="dataset commit to stream (default: the study's)")
    args = ap.parse_args()

    enc = tiktoken.get_encoding(ENCODING)
    ds = load_dataset(DATASET, split="train", streaming=True, revision=args.revision)

    scanned = 0
    kept = 0
    dropped: Counter[str] = Counter()
    kept_by_category: Counter[str] = Counter()
    seen: set[bytes] = set()

    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp_out = args.out.with_suffix(args.out.suffix + ".tmp")
    t0 = time.monotonic()

    with tmp_out.open("w", encoding="utf-8") as f:
        for rec in ds:
            if kept >= args.limit:
                break
            if args.max_scan is not None and scanned >= args.max_scan:
                break
            scanned += 1

            system = rec.get("system_prompt") or ""
            question = rec.get("question") or ""
            response = rec.get("response") or ""

            category = detect(system, question)
            if category is None:
                dropped["not_structured"] += 1
                continue

            n_tokens = len(enc.encode(response, disallowed_special=()))
            if n_tokens < args.min_tokens:
                dropped["response_too_short"] += 1
                continue
            if n_tokens > args.max_tokens:
                dropped["response_too_long"] += 1
                continue

            key = question_key(question)
            if key in seen:
                dropped["duplicate_question"] += 1
                continue
            seen.add(key)

            f.write(json.dumps(
                {"id": rec["id"], "system": system, "question": question, "response": response},
                ensure_ascii=False,
            ) + "\n")
            kept += 1
            kept_by_category[category] += 1

            if scanned % 100_000 == 0:
                print(f"  ... scanned {scanned:,}, kept {kept:,}", file=sys.stderr, flush=True)

    os.replace(tmp_out, args.out)
    elapsed = time.monotonic() - t0

    total_dropped = sum(dropped.values())
    print(f"scanned: {scanned:,}")
    print(f"kept:    {kept:,}  -> {rel(args.out)}")
    print(f"dropped: {total_dropped:,}")
    for reason in ("not_structured", "response_too_short", "response_too_long", "duplicate_question"):
        print(f"  {reason:<20} {dropped[reason]:,}")
    print("kept by category:")
    for category in DETECTORS:
        print(f"  {category:<20} {kept_by_category[category]:,}")
    if kept < args.limit and args.max_scan is None:
        print(f"WARNING: reached end of stream with {kept:,} < limit {args.limit:,}", file=sys.stderr)

    args.telemetry.parent.mkdir(parents=True, exist_ok=True)
    with args.telemetry.open("a", encoding="utf-8") as tf:
        tf.write(json.dumps({
            "ts": datetime.now(timezone.utc).isoformat(),
            "step": "curate",
            "git_commit": git_commit(),
            "dataset": DATASET,
            "encoding": ENCODING,
            "revision": args.revision,
            "params": {
                "limit": args.limit,
                "min_tokens": args.min_tokens,
                "max_tokens": args.max_tokens,
                "max_scan": args.max_scan,
            },
            "out": rel(args.out),
            "scanned": scanned,
            "kept": kept,
            "dropped": dict(dropped),
            "kept_by_category": dict(kept_by_category),
            "elapsed_s": round(elapsed, 2),
        }) + "\n")

    return 0


if __name__ == "__main__":
    sys.exit(main())
