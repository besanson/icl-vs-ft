#!/usr/bin/env python3
"""Build reference documents (domain manuals) of ~4k/16k/32k/64k tokens.

Each document is a structured-output task manual: a task description, output
format rules, and worked examples drawn from data/train.jsonl. Longer documents
contain more examples. The documents are nested: every example in a smaller
document also appears, in the same order, in every larger one, so in-context
results across sizes differ only by the added examples.

Examples are never repeated within a document. If the training pool runs out
before a target is reached, the document is written short, a warning is
printed, and the script exits 1.

Outputs:
  data/refdoc_{4k,16k,32k,64k}.md
  data/refdoc_manifest.json   token count and example ids per document
  telemetry/synth_docs.jsonl  one line per run
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import tiktoken

sys.path.insert(0, str(Path(__file__).resolve().parent))
from curate import ENCODING, detect  # noqa: E402  (same detectors that selected the data)

ROOT = Path(__file__).resolve().parent.parent


def rel(p: Path) -> str:
    """Path relative to the repo root (for telemetry/manifests); absolute only if outside it."""
    try:
        return p.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(p)
TARGETS = {"4k": 4_000, "16k": 16_000, "32k": 32_000, "64k": 64_000}
SHORTFALL_TOLERANCE = 0.05  # warn if a document ends more than 5% under target

FAMILY_TEXT = {
    "classification": (
        "Classification into given labels",
        "The input supplies a fixed label set (for example sentiment classes, topic "
        "categories, or yes/no judgements) and a text to label. The task is to assign "
        "the text to the label set exactly as it is given.",
    ),
    "ner": (
        "Named-entity extraction",
        "The input supplies a passage (for example a recipe's ingredient list or a news "
        "sentence) and asks for the entities of a stated type. The task is to return "
        "those entities, and only those, as a JSON list of strings copied from the passage.",
    ),
    "json": (
        "JSON output",
        "The input asks for the answer as JSON. The task is to return a document that "
        "parses as JSON and carries the requested keys.",
    ),
    "table": (
        "Tabular output",
        "The input asks for the answer as a table. The task is to return a table with "
        "the requested columns and one row per item.",
    ),
    "fields": (
        "Field lists",
        "The input names the fields to fill. The task is to return each named field with "
        "its value, in the order given.",
    ),
}

FORMAT_RULES = """\
These rules apply to every task in this manual. The worked examples in Section 4
show them in use; where an example's wording is looser than a rule, the rule wins.

1. **Use the label set exactly as given.** When the input lists allowed labels,
   the final answer must be one of them, spelled and cased as in the input
   (`POS`, not `positive`, if the input says `POS`). Never invent a new label.
2. **Answer only.** For label, JSON and field-list tasks, the response is the
   final answer alone: no explanation, no restating of the task, no preamble.
3. **Extract, don't paraphrase.** For entity extraction, return a JSON list of
   strings, e.g. `["olive oil", "garlic"]`. Copy each entity exactly as it
   appears in the input, without the quantities the task says to drop.
4. **JSON means valid JSON.** When JSON is requested, the response must parse
   with a standard JSON parser: double-quoted keys and strings, no trailing
   commas, no comments. Use exactly the keys the input names.
5. **Tables have a header row.** When a table is requested, use a Markdown table
   whose header row matches the requested columns, with one row per item.
6. **Field lists keep the given order.** When the input names fields, return
   every named field, in the order named, as `field: value`. Use an empty value,
   not an omitted field, when the input has no value for it.
7. **Follow the input's language.** Answer in English unless the task asks for
   another language; quote non-English input text verbatim when citing it.
"""


def render_header(size: str, family_counts: Counter[str]) -> str:
    lines = [
        f"# Structured-Output Task Manual ({size} edition)",
        "",
        "## 1. Purpose",
        "",
        "This manual describes a family of instruction-following tasks whose answers "
        "must take a constrained, machine-checkable form: a label from a given set, a "
        "list of extracted entities, a JSON document, a table, or a list of named "
        "fields. Each task gives a system instruction and an input; the response must "
        "satisfy the instruction and the format rules below.",
        "",
        "## 2. Task families",
        "",
    ]
    for i, (fam, n) in enumerate(family_counts.most_common(), 1):
        title, text = FAMILY_TEXT[fam]
        lines += [f"### 2.{i} {title}", "", text, "", f"Worked examples in this edition: {n}.", ""]
    lines += ["## 3. Output format rules", "", FORMAT_RULES, "## 4. Worked examples", "", ""]
    return "\n".join(lines)


def fence(text: str) -> str:
    ticks = "````"
    while ticks in text:
        ticks += "`"
    return f"{ticks}text\n{text}\n{ticks}"


def render_example(n: int, family: str, msgs: list[dict[str, str]]) -> str:
    system, user, assistant = (m["content"] for m in msgs)
    return "\n".join([
        f"### Example {n} — {FAMILY_TEXT[family][0]}",
        "",
        "**System instruction**",
        "",
        fence(system),
        "",
        "**Input**",
        "",
        fence(user),
        "",
        "**Response**",
        "",
        fence(assistant),
        "",
    ])


def interleave(pool: list[dict[str, Any]], seed: int) -> list[dict[str, Any]]:
    """Seeded shuffle within each family, then round-robin across families so small
    families appear early (and therefore in the smallest documents)."""
    rng = random.Random(seed)
    by_fam: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in sorted(pool, key=lambda r: r["key"]):
        by_fam[r["family"]].append(r)
    for fam in by_fam:
        rng.shuffle(by_fam[fam])
    order: list[dict[str, Any]] = []
    fams = sorted(by_fam, key=lambda f: (len(by_fam[f]), f))
    while any(by_fam.values()):
        for f in fams:
            if by_fam[f]:
                order.append(by_fam[f].pop(0))
    return order


def build(size: str, target: int, selected: list[dict[str, Any]], remaining: list[dict[str, Any]],
          enc: tiktoken.Encoding) -> tuple[str, int, list[dict[str, Any]], list[dict[str, Any]]]:
    """Extend `selected` with examples from `remaining` (first fit, in order) until the
    exact token count of the rendered document would exceed `target`."""

    def render(sel: list[dict[str, Any]]) -> str:
        fams = Counter(r["family"] for r in sel)
        body = "".join(render_example(i, r["family"], r["msgs"]) + "\n" for i, r in enumerate(sel, 1))
        return render_header(size, fams) + body

    def count(text: str) -> int:
        return len(enc.encode(text, disallowed_special=()))

    sel = list(selected)
    doc = render(sel)
    tokens = count(doc)
    if tokens > target:
        raise SystemExit(f"{size}: smaller edition already exceeds target ({tokens} > {target})")
    left: list[dict[str, Any]] = []
    for r in remaining:
        # Cheap pre-check, then an exact recount of the full rendered document.
        if tokens + r["tokens"] > target * 1.02:
            left.append(r)
            continue
        cand = render(sel + [r])
        ct = count(cand)
        if ct <= target:
            sel.append(r)
            doc, tokens = cand, ct
        else:
            left.append(r)
    return doc, tokens, sel, left


def git_commit() -> str | None:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except Exception:
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--train", type=Path, default=ROOT / "data" / "train.jsonl")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "data")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--telemetry", type=Path, default=ROOT / "telemetry" / "synth_docs.jsonl")
    args = ap.parse_args()

    enc = tiktoken.get_encoding(ENCODING)
    pool: list[dict[str, Any]] = []
    with args.train.open(encoding="utf-8") as f:
        for line in f:
            # Only `messages` is used: the assistant turn is the normalized short answer;
            # the long `rationale` kept by dq_gate.py is deliberately left out.
            msgs = json.loads(line)["messages"]
            fam = detect(msgs[0]["content"], msgs[1]["content"]) or "classification"
            block = render_example(0, fam, msgs)
            pool.append({
                "msgs": msgs,
                "family": fam,
                "key": msgs[1]["content"],
                "tokens": len(enc.encode(block, disallowed_special=())),
            })

    order = interleave(pool, args.seed)
    selected: list[dict[str, Any]] = []
    remaining = order
    manifest: dict[str, Any] = {"encoding": ENCODING, "seed": args.seed, "train": rel(args.train), "docs": {}}
    short: list[str] = []

    print(f"train pool: {len(pool)} examples, {sum(r['tokens'] for r in pool):,} tokens rendered")
    for size, target in TARGETS.items():
        doc, tokens, selected, remaining = build(size, target, selected, remaining, enc)
        path = args.out_dir / f"refdoc_{size}.md"
        path.write_text(doc, encoding="utf-8")
        exact = len(enc.encode(path.read_text(encoding="utf-8"), disallowed_special=()))
        fams = Counter(r["family"] for r in selected)
        manifest["docs"][size] = {
            "path": rel(path),
            "target_tokens": target,
            "tokens": exact,
            "examples": len(selected),
            "by_family": dict(fams),
            "example_user_sha": [  # identify examples without duplicating their text
                hashlib.sha1(r["key"].encode()).hexdigest()[:12] for r in selected
            ],
        }
        flag = ""
        if exact < target * (1 - SHORTFALL_TOLERANCE):
            short.append(size)
            flag = f"   SHORT by {target - exact:,} (training pool exhausted)"
        print(f"{path.name:<16} {exact:>7,} tokens  {len(selected):>4} examples  {dict(fams)}{flag}")

    (args.out_dir / "refdoc_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")

    args.telemetry.parent.mkdir(parents=True, exist_ok=True)
    with args.telemetry.open("a", encoding="utf-8") as tf:
        tf.write(json.dumps({
            "ts": datetime.now(timezone.utc).isoformat(),
            "step": "synth_docs",
            "git_commit": git_commit(),
            "encoding": ENCODING,
            "seed": args.seed,
            "train": rel(args.train),
            "train_examples": len(pool),
            "docs": {k: {"target": v["target_tokens"], "tokens": v["tokens"], "examples": v["examples"]}
                     for k, v in manifest["docs"].items()},
            "short": short,
        }) + "\n")

    if short:
        print(f"WARNING: {', '.join(short)} below target; rerun curate.py with a larger --limit, "
              "then dq_gate.py, then this script.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
