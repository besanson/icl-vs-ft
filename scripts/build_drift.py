#!/usr/bin/env python3
"""Build the label-drift test: swapped-label variants of refdoc_4k and relabelled records.

  .venv/bin/python scripts/build_drift.py            # k = 10, 100, 500

A classification *task* is a distinct label set, as parsed by
gates/dq_gate.parse_label_set (records carry no task field). Only recurring tasks
count: label sets seen at least MIN_TASK_RECORDS times in data/test.jsonl. A
one-off multiple-choice question whose options parse as a label set has no label
definitions to change. Of the 44 label sets in test_sub's 200 classification
records, 35 recur (191 records). For each k, with seed k, 20% of them are drawn
(round(0.2 * 35) = 7). In each drawn task two labels exchange meanings: the first
is drawn from the gold labels that task has in test_sub (so every drawn task
changes at least one record), the second from the task's other labels.

Drift stream for k: k queries before the swap, then the 225 test_sub records
after it.
  pre   first k records of data/test.jsonl minus test_sub, file order, original
        labels; served with data/refdoc_4k.md (the same records for every k)
  post  the 225 test_sub records; in drawn tasks, a gold label in the swapped
        pair becomes the other label of the pair; served (frontier arm) with
        data/refdoc_4k_drift_k{k}.md
The adapter arm sees no document, so it gets no signal about the change.

refdoc_4k_drift_k{k}.md = refdoc_4k.md plus a section "Label definition changes"
before the worked examples (which become Section 5); a worked example whose
answer is in a swapped pair has its answer exchanged too.

Outputs: data/refdoc_4k_drift_k{k}.md, data/drift/k{k}_{pre,post}.jsonl (gitignored,
rebuilt by this script), data/drift/manifest_k{k}.json, telemetry/drift.jsonl.
"""

from __future__ import annotations

import json
import random
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "gates"))
sys.path.insert(0, str(ROOT / "scripts"))
from dq_gate import parse_label_set  # noqa: E402
import eval_common as ec  # noqa: E402

KS = (10, 100, 500)
TASK_SHARE = 0.20
MIN_TASK_RECORDS = 5
REFDOC = ROOT / "data" / "refdoc_4k.md"
OUT = ROOT / "data" / "drift"


def labels_of(r):
    return parse_label_set(r["messages"][1]["content"])


def task_key(r):
    return tuple(sorted(l.casefold() for l in labels_of(r)))


def spelling(r, folded):
    """The record's own spelling of a casefolded label."""
    for l in labels_of(r):
        if l.casefold() == folded:
            return l
    return folded


def draw(k, sub_cls, test_counts):
    rng = random.Random(k)
    by_task = defaultdict(list)
    for r in sub_cls:
        by_task[task_key(r)].append(r)
    tasks = sorted(t for t in by_task if test_counts[t] >= MIN_TASK_RECORDS)
    n = round(TASK_SHARE * len(tasks))
    chosen = rng.sample(tasks, n)
    swaps = []
    for t in chosen:
        golds = sorted({r["messages"][-1]["content"].strip().casefold() for r in by_task[t]} & set(t))
        a = rng.choice(golds)
        b = rng.choice([l for l in t if l != a])
        swaps.append({"task": list(t), "pair": [a, b], "n_test_sub_records": len(by_task[t])})
    return swaps, len(tasks)


def swap_section(swaps, sub_cls):
    by_task = {tuple(s["task"]): s for s in swaps}
    shown = {}
    for r in sub_cls:                       # display spelling from a record of that task
        t = task_key(r)
        if t in by_task and t not in shown:
            shown[t] = r
    lines = ["## 4. Label definition changes", "",
             "The meanings of two labels have been exchanged in each task listed below. A task",
             "is identified by its label set. For these tasks this section overrides the label",
             "definitions in the task's own instructions: give the first label to inputs the",
             "instructions describe as the second, and the second to inputs they describe as the",
             "first. All other labels, and all other tasks, keep their meaning.", ""]
    for s in swaps:
        r = shown[tuple(s["task"])]
        a, b = (spelling(r, x) for x in s["pair"])
        labelset = ", ".join(f"`{spelling(r, x)}`" for x in s["task"])
        lines.append(f"- Labels {labelset}: `{a}` and `{b}` are exchanged. Answer `{b}` where the "
                     f"instructions call for `{a}`, and `{a}` where they call for `{b}`.")
    return "\n".join(lines) + "\n\n"


def build_doc(swaps, sub_cls):
    doc = REFDOC.read_text()
    assert doc.count("## 4. Worked examples") == 1 and doc.count("Section 4") == 1
    doc = doc.replace("Section 4", "Section 5")
    doc = doc.replace("# Structured-Output Task Manual (4k edition)",
                      "# Structured-Output Task Manual (4k edition, label revision)")
    doc = doc.replace("## 4. Worked examples", swap_section(swaps, sub_cls) + "## 5. Worked examples")
    # Worked classification examples follow the new definitions too.
    flipped = []
    pairs = [(set(s["task"]), s["pair"]) for s in swaps]
    blocks = re.split(r"(?=^### Example \d+ — )", doc, flags=re.M)
    for i, blk in enumerate(blocks):
        if not blk.startswith("### Example") or "Classification" not in blk.splitlines()[0]:
            continue
        m = re.search(r"\*\*Input\*\*\n\n````text\n(.*?)\n````", blk, flags=re.S)
        resp = re.search(r"(\*\*Response\*\*\n\n````text\n)(.*?)(\n````)", blk, flags=re.S)
        if not (m and resp):
            continue
        ex_labels = {l.casefold() for l in parse_label_set(m.group(1))}
        ans = resp.group(2).strip()
        for task, (a, b) in pairs:
            if ex_labels == task and ans.casefold() in (a, b):
                new = next(l for l in parse_label_set(m.group(1)) if l.casefold() == (b if ans.casefold() == a else a))
                blocks[i] = blk[:resp.start(2)] + new + blk[resp.end(2):]
                flipped.append({"example": blk.splitlines()[0], "from": ans, "to": new})
    return "".join(blocks), flipped


def relabel(r, swaps):
    t = task_key(r)
    for s in swaps:
        if tuple(s["task"]) == t:
            a, b = s["pair"]
            g = r["messages"][-1]["content"].strip().casefold()
            if g in (a, b):
                new = spelling(r, b if g == a else a)
                r2 = json.loads(json.dumps(r))
                r2["messages"][-1]["content"] = new
                r2["drift_swapped"] = True
                r2["drift_orig_label"] = r["messages"][-1]["content"]
                return r2
    return dict(r, drift_swapped=False)


def main() -> int:
    test = ec.load_records(ROOT / "data" / "test.jsonl")
    sub = ec.load_records(ROOT / "data" / "test_sub.jsonl")
    sub_ids = {r["id"] for r in sub}
    pool = [r for r in test if r["id"] not in sub_ids]
    sub_cls = [r for r in sub if r["family"] == "classification"]
    test_counts = defaultdict(int)
    for r in test:
        if r["family"] == "classification":
            test_counts[task_key(r)] += 1
    OUT.mkdir(parents=True, exist_ok=True)
    tel = []
    for k in KS:
        if k > len(pool):
            sys.exit(f"k={k} exceeds the {len(pool)} pre-swap records")
        swaps, n_tasks = draw(k, sub_cls, test_counts)
        doc, flipped = build_doc(swaps, sub_cls)
        doc_path = ROOT / "data" / f"refdoc_4k_drift_k{k}.md"
        doc_path.write_text(doc)
        post = [relabel(r, swaps) if r["family"] == "classification" else dict(r, drift_swapped=False) for r in sub]
        pre = pool[:k]
        for name, rows in (("pre", pre), ("post", post)):
            with open(OUT / f"k{k}_{name}.jsonl", "w") as f:
                for r in rows:
                    f.write(json.dumps(r, ensure_ascii=False) + "\n")
        swapped_ids = [r["id"] for r in post if r.get("drift_swapped")]
        in_swapped_task = [r["id"] for r in post if r["family"] == "classification"
                           and any(tuple(s["task"]) == task_key(r) for s in swaps)]
        manifest = {"k": k, "seed": k, "task_share": TASK_SHARE, "min_task_records": MIN_TASK_RECORDS,
                    "n_recurring_tasks_test_sub": n_tasks,
                    "swaps": swaps, "worked_examples_flipped": flipped,
                    "refdoc": ec.rel(doc_path), "pre": ec.rel(OUT / f"k{k}_pre.jsonl"),
                    "post": ec.rel(OUT / f"k{k}_post.jsonl"), "n_pre": len(pre), "n_post": len(post),
                    "n_post_classification": len(sub_cls), "swapped_ids": swapped_ids,
                    "in_swapped_task_ids": in_swapped_task}
        (OUT / f"manifest_k{k}.json").write_text(json.dumps(manifest, indent=2) + "\n")
        tel.append({"k": k, "tasks_swapped": len(swaps), "n_tasks": n_tasks, "records_swapped": len(swapped_ids),
                    "records_in_swapped_tasks": len(in_swapped_task), "worked_examples_flipped": len(flipped)})
        print(f"k={k}: {len(swaps)}/{n_tasks} tasks swapped, {len(swapped_ids)}/{len(sub_cls)} classification "
              f"records relabelled ({len(in_swapped_task)} in swapped tasks), {len(flipped)} worked example(s) flipped")
        for s in swaps:
            print(f"    {s['pair'][0]!r} <-> {s['pair'][1]!r}  in {s['task'][:5]}{'...' if len(s['task']) > 5 else ''}")
    with open(ROOT / "telemetry" / "drift.jsonl", "a") as f:
        f.write(json.dumps({"ts": datetime.now(timezone.utc).isoformat(), "step": "build_drift",
                            "git_commit": ec.git_commit(), "variants": tel}) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
