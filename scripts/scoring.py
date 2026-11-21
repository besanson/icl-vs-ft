"""Scoring shared by scripts/eval_local.py and scripts/eval_claude.py.

Families are scored and reported separately, never pooled:
  classification  gold is one label from a label set stated in the question
  entity          gold is a JSON list of strings (named entities / items)
  table           gold is free-form (markdown tables); only EM / token F1

Per record:
  strict_em      raw output == gold, byte for byte (no stripping)
  norm_em        normalize(first line of output) == normalize(first line of gold)
                 normalize = lowercase, punctuation removed, whitespace collapsed
  token_f1       SQuAD-style token F1 on normalize(full output) vs normalize(gold)
  entity P/R/F1  entity family only: first JSON list in the output vs the gold
                 list, as sets of case-insensitive, whitespace-collapsed strings
  extracted_em   the answer extractor from gates/dq_gate.py (extract_label /
                 extract_entities, the ones curation used on training rationales)
                 applied to the output, then compared with the gold (label:
                 case-insensitive; entities: case-insensitive set equality). That
                 extractor rejects a bare answer ("unique" -> "mentioned but not
                 assigned", a JSON list -> "not found in input"), so when it fails
                 a bare answer is accepted instead: a first line equal to an
                 allowed label, or the first JSON list. `extract_method` says which.
  hit_cap        the output stopped at max_tokens (set by the evaluator)
  parseable      classification: normalized first line is one of the question's
                 labels; entity: a JSON list of strings was found; table: non-empty
Per family:
  means of the above, bootstrap 95% CIs (1000 resamples, seed 42) on norm_em
  and on entity_f1, mean output length in tokens, share with no parseable answer.
"""

from __future__ import annotations

import json
import random
import re
import string
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "gates"))
from dq_gate import extract_entities, extract_label, parse_label_set  # noqa: E402  (curation's parsers)

BOOTSTRAP_RESAMPLES = 1000
BOOTSTRAP_SEED = 42
FAMILIES = ("classification", "entity", "table")

_PUNCT = re.compile(f"[{re.escape(string.punctuation)}‘’“”–—…]")


def family_of(record: dict) -> str:
    """Family of a test record (chat format with system/user/assistant)."""
    gold = record["messages"][-1]["content"]
    if record.get("rationale") is None:
        return "table"          # curation passes tables through without a rationale
    if _first_json_list(gold) is not None and gold.lstrip().startswith("["):
        return "entity"
    return "classification"


def normalize(text: str) -> str:
    text = _PUNCT.sub(" ", text.lower())
    return " ".join(text.split())


def first_line(text: str) -> str:
    for line in text.strip().splitlines():
        if line.strip():
            return line
    return ""


def token_f1(pred: str, gold: str) -> float:
    p, g = normalize(pred).split(), normalize(gold).split()
    if not p and not g:
        return 1.0
    common = sum((Counter(p) & Counter(g)).values())
    if common == 0:
        return 0.0
    prec, rec = common / len(p), common / len(g)
    return 2 * prec * rec / (prec + rec)


def _first_json_list(text: str):
    dec = json.JSONDecoder()
    for i, ch in enumerate(text):
        if ch != "[":
            continue
        try:
            val, _ = dec.raw_decode(text, i)
        except ValueError:
            continue
        if isinstance(val, list):
            return val
    return None


def _entity_set(items) -> set[str]:
    return {" ".join(str(x).lower().split()) for x in items if str(x).strip()}


def entity_prf(pred_text: str, gold_text: str) -> tuple[float, float, float, bool]:
    gold = _entity_set(_first_json_list(gold_text) or [])
    found = _first_json_list(pred_text)
    if found is None:
        return 0.0, 0.0, 0.0, False
    pred = _entity_set(found)
    if not pred and not gold:
        return 1.0, 1.0, 1.0, True
    tp = len(pred & gold)
    p = tp / len(pred) if pred else 0.0
    r = tp / len(gold) if gold else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return p, r, f, True


def extracted(record: dict, output: str) -> tuple[float, str]:
    """(extracted_em, method). See module docstring."""
    fam = family_of(record)
    question = record["messages"][1]["content"]
    gold = record["messages"][-1]["content"]
    if fam == "classification":
        ex = extract_label(question, output)
        if ex.ok:
            return float(ex.answer.casefold() == gold.casefold()), f"dq_gate:{ex.method}"
        labels = {normalize(l): l for l in parse_label_set(question)}
        bare = labels.get(normalize(first_line(output)))
        if bare is not None:
            return float(bare.casefold() == gold.casefold()), "bare_label"
        return 0.0, f"none:{ex.method}"
    if fam == "entity":
        gold_set = _entity_set(_first_json_list(gold) or [])
        ex = extract_entities(question, output)
        if ex.ok:
            return float(_entity_set(json.loads(ex.answer)) == gold_set), f"dq_gate:{ex.method}"
        found = _first_json_list(output)
        if found is not None:
            return float(_entity_set(found) == gold_set), "bare_json_list"
        return 0.0, f"none:{ex.method}"
    return float(normalize(output) == normalize(gold)), "table_normalized"


def score_record(record: dict, output: str) -> dict:
    """Per-record scores. `record` is the test record (chat format)."""
    gold = record["messages"][-1]["content"]
    fam = family_of(record)
    s = {
        "family": fam,
        "strict_em": float(output == gold),
        "norm_em": float(normalize(first_line(output)) == normalize(first_line(gold))),
        "token_f1": token_f1(output, gold),
    }
    s["extracted_em"], s["extract_method"] = extracted(record, output)
    if fam == "classification":
        labels = {normalize(l) for l in parse_label_set(record["messages"][1]["content"])}
        pred = normalize(first_line(output))
        s["parseable"] = bool(pred) and (pred in labels if labels else True)
    elif fam == "entity":
        p, r, f, ok = entity_prf(output, gold)
        s.update(entity_precision=p, entity_recall=r, entity_f1=f, parseable=ok)
    else:
        s["parseable"] = bool(output.strip())
    return s


def _mean(xs):
    return sum(xs) / len(xs) if xs else None


def bootstrap_ci(values: list[float], n: int = BOOTSTRAP_RESAMPLES, seed: int = BOOTSTRAP_SEED):
    """Percentile 95% CI of the mean."""
    if not values:
        return None
    rng = random.Random(seed)
    k = len(values)
    means = sorted(sum(values[rng.randrange(k)] for _ in range(k)) / k for _ in range(n))
    lo, hi = means[int(0.025 * n)], means[min(n - 1, int(0.975 * n))]
    return [round(lo, 4), round(hi, 4)]


def summarize(rows: list[dict]) -> dict:
    """rows: per-record dicts holding the score_record() fields plus
    `output_tokens`. Returns {family: metrics}; families are never pooled."""
    out = {}
    for fam in FAMILIES:
        fr = [r for r in rows if r["family"] == fam]
        if not fr:
            continue
        m = {
            "n": len(fr),
            "strict_em": round(_mean([r["strict_em"] for r in fr]), 4),
            "norm_em": round(_mean([r["norm_em"] for r in fr]), 4),
            "norm_em_ci95": bootstrap_ci([r["norm_em"] for r in fr]),
            "extracted_em": round(_mean([r["extracted_em"] for r in fr]), 4),
            "token_f1": round(_mean([r["token_f1"] for r in fr]), 4),
            "no_parseable_share": round(_mean([0.0 if r["parseable"] else 1.0 for r in fr]), 4),
        }
        toks = [r["output_tokens"] for r in fr if r.get("output_tokens") is not None]
        m["mean_output_tokens"] = round(_mean(toks), 2) if toks else None
        caps = [r["hit_cap"] for r in fr if r.get("hit_cap") is not None]
        m["hit_token_cap_share"] = round(_mean([float(c) for c in caps]), 4) if caps else None
        if fam == "entity":
            for k in ("entity_precision", "entity_recall", "entity_f1"):
                m[k] = round(_mean([r[k] for r in fr]), 4)
            m["entity_f1_ci95"] = bootstrap_ci([r["entity_f1"] for r in fr])
        out[fam] = m
    return out


def percentiles(xs: list[float], ps=(50, 95)) -> dict:
    xs = sorted(x for x in xs if x is not None)
    if not xs:
        return {f"p{p}": None for p in ps}
    res = {}
    for p in ps:   # linear interpolation, same as numpy's default
        pos = (len(xs) - 1) * p / 100
        lo = int(pos)
        hi = min(lo + 1, len(xs) - 1)
        res[f"p{p}"] = round(xs[lo] + (xs[hi] - xs[lo]) * (pos - lo), 4)
    return res
