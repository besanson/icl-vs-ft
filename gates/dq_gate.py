#!/usr/bin/env python3
"""DQ Pre-Action Gate for the curated training corpus (SARC-DQ style).

Modelled on the Pre-Action Gate in github.com/besanson/dqSarc: a registry of
named, parameterised predicates; a constraint spec that binds each predicate to
an id / class / verification point / response; and a per-record decision that
lists every constraint that fired. The protected *action* here is "admit this
record into fine-tuning data". The gate is downstream-only: it never edits
data/raw.jsonl, it routes each record to clean or rejected.

Constraints (spec order is also reason precedence):
  c_utf8          valid UTF-8 on the wire and in every decoded field
  c_unique_id     no id appears more than once (all copies rejected: like
                  golden_record_unique, the gate cannot tell which copy is canonical)
  c_complete      id, system, question, response all non-empty
  c_json_parses   if the question/system asked for JSON, the response parses as JSON
  c_english       question and response are English
  c_no_pii        no emails, phone numbers or (Luhn-valid) card numbers

Normalization (after the gate, before the split):
  Records whose question asks for a label (classification into given labels), a
  JSON object, a list of named fields, or named-entity extraction have their
  final answer extracted from the (often long, step-by-step) response. The short
  answer becomes the response / assistant message and the original response is
  kept as `rationale`. If the answer cannot be isolated with confidence the
  record is rejected with reason `no_extractable_answer`. Table records pass
  through unchanged and carry no `rationale`.

  Entities: emitted as a JSON list of strings. The list is taken from a response
  that is only a comma line or only a list, else from the last "Output:/Answer:"
  line, else from a final list block introduced by "...entities/ingredients...:".
  Every entity must appear verbatim (case/whitespace-insensitive) in the
  question, so rewritten entities ("Canned mandarin oranges" for "can mandarin
  oranges") are rejected rather than trained on. Trailing notes such as
  "(optional)" are dropped; exact duplicates are removed.

  Labels: the allowed label set is parsed from the question. The answer is taken
  from an explicit final "Output:/Answer:/Solution:" line if it names exactly one
  label; otherwise from the final paragraph if it names exactly one label (not
  negated), or exactly one label in a verdict phrase ("classified as", "the
  answer is", ...). The label is emitted in the spelling the question uses.
  Anything else (no label set, no label, several competing labels) is rejected.

Outputs:
  data/clean.jsonl      records that passed every constraint (+ `rationale` if normalized)
  data/rejected.jsonl   failed records (emails/phones/cards masked), with `reason` (first fired constraint, in
                        spec order, or no_extractable_answer) and `reasons`
  data/{train,valid,test}.jsonl   80/10/10 seeded split of clean, mlx-lm chat format;
                        normalized records also carry a top-level `rationale` field
  telemetry/curation.jsonl        one line per run
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
import subprocess
import sys
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent


def rel(p: Path) -> str:
    """Path relative to the repo root (for telemetry/manifests); absolute only if outside it."""
    try:
        return p.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(p)
FIELDS = ("id", "system", "question", "response")

sys.path.insert(0, str(ROOT / "scripts"))
from curate import DETECTORS, detect  # noqa: E402  (same detectors that selected the data)


# --- records ---------------------------------------------------------------


@dataclass
class Record:
    line_no: int
    data: dict[str, Any]
    utf8_error: str | None = None  # set when the raw line was not valid UTF-8 / JSON

    def record_id(self) -> str:
        rid = self.data.get("id")
        return str(rid) if rid not in (None, "") else f"line:{self.line_no}"

    def evidence_id(self) -> str:
        """Content-addressed id of the record as read (lineage for the decision log)."""
        blob = json.dumps(self.data, sort_keys=True, ensure_ascii=True).encode()
        return hashlib.sha256(blob).hexdigest()[:16]


@dataclass(frozen=True)
class PredicateResult:
    predicate: str
    passed: bool
    detail: str = ""


@dataclass
class Context:
    """Set-level facts some predicates need (computed once over the whole input)."""

    id_counts: Counter[str] = field(default_factory=Counter)


PredicateFn = Callable[[Record, dict[str, Any], Context], PredicateResult]
_REGISTRY: dict[str, PredicateFn] = {}


def register(name: str) -> Callable[[PredicateFn], PredicateFn]:
    def deco(fn: PredicateFn) -> PredicateFn:
        _REGISTRY[name] = fn
        return fn

    return deco


# --- predicates --------------------------------------------------------------


@register("utf8_valid")
def utf8_valid(rec: Record, params: dict[str, Any], ctx: Context) -> PredicateResult:
    if rec.utf8_error:
        return PredicateResult("utf8_valid", False, rec.utf8_error)
    for k in FIELDS:
        v = rec.data.get(k)
        if isinstance(v, str):
            try:
                v.encode("utf-8")  # catches lone surrogates smuggled in via \\ud800 escapes
            except UnicodeEncodeError as e:
                return PredicateResult("utf8_valid", False, f"{k}: {e.reason}")
    return PredicateResult("utf8_valid", True)


@register("id_unique")
def id_unique(rec: Record, params: dict[str, Any], ctx: Context) -> PredicateResult:
    n = ctx.id_counts[rec.record_id()]
    return PredicateResult("id_unique", n == 1, f"id appears {n}x" if n > 1 else "")


@register("complete")
def complete(rec: Record, params: dict[str, Any], ctx: Context) -> PredicateResult:
    empty = [
        k for k in params["required_fields"]
        if not isinstance(rec.data.get(k), str) or not rec.data[k].strip()
    ]
    return PredicateResult("complete", not empty, f"empty: {','.join(empty)}" if empty else "")


_JSON_ASK = DETECTORS["json"]
_FENCE = re.compile(r"^```(?:json)?\s*\n(.*?)\n```$", re.S | re.I)


@register("json_parses_if_asked")
def json_parses_if_asked(rec: Record, params: dict[str, Any], ctx: Context) -> PredicateResult:
    ask = f"{rec.data.get('system', '')}\n{rec.data.get('question', '')}"
    if not any(p.search(ask) for p in _JSON_ASK):
        return PredicateResult("json_parses_if_asked", True, "no JSON requested")
    body = str(rec.data.get("response", "")).strip()
    m = _FENCE.match(body)  # accept a response that is exactly one fenced block
    if m:
        body = m.group(1)
    try:
        json.loads(body)
    except json.JSONDecodeError as e:
        return PredicateResult("json_parses_if_asked", False, f"JSON requested, response does not parse: {e.msg}")
    return PredicateResult("json_parses_if_asked", True)


_EN_STOP = set(
    "the of and to in is that it for was on with as are be this by at from or an have not".split()
)
_FOREIGN_STOP = set(
    # French / German / Spanish / Portuguese / Italian function words with no English homograph
    "le la les des est une dans pour pas qui sur avec "
    "der die das und ist nicht ein eine mit sich auf für "
    "el los las del por una con para es muy pero "
    "não uma com são também "
    "il che della sono gli".split()
)
_WORD = re.compile(r"[^\W\d_]+", re.UNICODE)


def _is_english(text: str, min_latin_share: float) -> tuple[bool, str]:
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return True, "no letters"
    latin = sum(1 for c in letters if c.isascii() or "À" <= c <= "ɏ")
    share = latin / len(letters)
    if share < min_latin_share:
        return False, f"latin-script share {share:.2f} < {min_latin_share}"
    words = [w.lower() for w in _WORD.findall(text)]
    en = sum(w in _EN_STOP for w in words)
    fo = sum(w in _FOREIGN_STOP for w in words)
    if fo > en and fo >= 3:
        return False, f"foreign function words {fo} > English {en}"
    return True, ""


@register("english")
def english(rec: Record, params: dict[str, Any], ctx: Context) -> PredicateResult:
    for k in params["fields"]:
        ok, why = _is_english(str(rec.data.get(k, "")), float(params["min_latin_share"]))
        if not ok:
            return PredicateResult("english", False, f"{k}: {why}")
    return PredicateResult("english", True)


_EMAIL = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_PHONE = re.compile(
    r"(?<![\w.])(?:\+\d{1,3}[\s.-]?)?(?:\(\d{3}\)\s?|\d{3}[\s.-])\d{3}[\s.-]\d{4}(?![\w.])"
    r"|(?<![\w.])\+\d{1,3}(?:[\s.-]?\d{2,4}){3,4}(?![\w.])"
)
_CARD = re.compile(r"(?<!\d)(?:\d[ -]?){12,18}\d(?!\d)")


def _luhn(digits: str) -> bool:
    total = 0
    for i, ch in enumerate(reversed(digits)):
        d = int(ch)
        if i % 2:
            d = d * 2 - 9 if d > 4 else d * 2
        total += d
    return total % 10 == 0


@register("no_pii")
def no_pii(rec: Record, params: dict[str, Any], ctx: Context) -> PredicateResult:
    hits: list[str] = []
    for k in params["fields"]:
        text = str(rec.data.get(k, ""))
        if _EMAIL.search(text):
            hits.append(f"{k}:email")
        if _PHONE.search(text):
            hits.append(f"{k}:phone")
        for m in _CARD.finditer(text):
            digits = re.sub(r"\D", "", m.group(0))
            if 13 <= len(digits) <= 19 and _luhn(digits):
                hits.append(f"{k}:card")
                break
    return PredicateResult("no_pii", not hits, ",".join(hits))


def redact_pii(text: str) -> str:
    """Mask the patterns c_no_pii detects. rejected.jsonl was committed to git
    (still in history before it was untracked), so records rejected *because*
    they hold PII must not carry it there verbatim."""
    text = _EMAIL.sub("[EMAIL]", text)
    text = _PHONE.sub("[PHONE]", text)

    def card(m: re.Match[str]) -> str:
        digits = re.sub(r"\D", "", m.group(0))
        return "[CARD]" if 13 <= len(digits) <= 19 and _luhn(digits) else m.group(0)

    return _CARD.sub(card, text)


def redact_record(row: dict[str, Any]) -> dict[str, Any]:
    return {k: redact_pii(v) if isinstance(v, str) and k in (*FIELDS, "_raw") else v for k, v in row.items()}


# --- constraint spec (sarc-governance style) ---------------------------------
# class: hard | soft | escalation; verif: PAG (Pre-Action Gate); response: block.
# Order is reason precedence for the single `reason` field.

SPEC: list[dict[str, Any]] = [
    {"id": "c_utf8", "class": "hard", "verif": "PAG", "response": "block",
     "predicate": {"name": "utf8_valid", "params": {}}},
    {"id": "c_unique_id", "class": "hard", "verif": "PAG", "response": "block",
     "predicate": {"name": "id_unique", "params": {}}},
    {"id": "c_complete", "class": "hard", "verif": "PAG", "response": "block",
     "predicate": {"name": "complete", "params": {"required_fields": list(FIELDS)}}},
    {"id": "c_json_parses", "class": "hard", "verif": "PAG", "response": "block",
     "predicate": {"name": "json_parses_if_asked", "params": {}}},
    {"id": "c_english", "class": "hard", "verif": "PAG", "response": "block",
     "predicate": {"name": "english", "params": {"fields": ["question", "response"], "min_latin_share": 0.8}}},
    {"id": "c_no_pii", "class": "hard", "verif": "PAG", "response": "block",
     "predicate": {"name": "no_pii", "params": {"fields": ["system", "question", "response"]}}},
]


@dataclass(frozen=True)
class GateDecision:
    admitted: bool
    response: str  # "admit" or the winning constraint's response
    firing: tuple[str, ...]  # constraint ids that fired, spec order
    details: dict[str, str]
    evidence_id: str


class PreActionGate:
    def __init__(self, spec: list[dict[str, Any]] = SPEC) -> None:
        for c in spec:
            if c["predicate"]["name"] not in _REGISTRY:
                raise KeyError(f"unknown predicate {c['predicate']['name']!r}")
        self.spec = spec

    def evaluate(self, rec: Record, ctx: Context) -> GateDecision:
        firing: list[str] = []
        details: dict[str, str] = {}
        for c in self.spec:
            p = c["predicate"]
            res = _REGISTRY[p["name"]](rec, p["params"], ctx)
            if not res.passed:
                firing.append(c["id"])
                details[c["id"]] = res.detail
                if c["predicate"]["name"] == "utf8_valid":
                    break  # payload is untrustworthy; later predicates are meaningless
        if not firing:
            return GateDecision(True, "admit", (), {}, rec.evidence_id())
        return GateDecision(False, "block", tuple(firing), details, rec.evidence_id())


# --- normalization: isolate the final answer ---------------------------------


@dataclass(frozen=True)
class Extraction:
    ok: bool
    answer: str = ""
    method: str = ""  # how the answer was isolated (or why it was not)


_LABEL_STOP = {"the", "a", "an", "it", "this", "that", "text", "input", "output", "answer", "one", "two"}
_SPLIT = re.compile(r"\s*(?:,\s*(?:and|or)\s+|,|;|/|\s+or\s+|\s+and\s+)\s*", re.I)
_QUOTED = re.compile(r"[\"“']([^\"”'\n]{1,30})[\"”']")
_LABEL_SENTENCE = re.compile(
    r"[^.\n]*\b(label|classify|classif|categor|class(es)?|answer|indicat|output|generate|options?|choose|pick)\b[^.\n]*",
    re.I,
)


def _clean_label(s: str) -> str:
    s = s.strip().strip("\"'“”`*.,:;()[] ").strip()
    s = re.sub(r"^\(?\d+\)\s*", "", s)  # "(1) majority" -> "majority"
    return s


def _plausible(s: str) -> bool:
    return (0 < len(s) <= 30 and len(s.split()) <= 4 and s.lower() not in _LABEL_STOP
            and not s.isdigit() and "?" not in s)


# Prose that follows the last label of an inline list ("... or non-political depending on the topic").
_TRAILING = re.compile(
    r"\s+(?:depending|based|according|if|when|where|which|that|respectively|given|so|because|"
    r"otherwise|query|review|sentiment)\b.*$",
    re.I,
)


_ITEM_DEF = re.compile(r"\s+(?:if|when|where|which|that|depending|according)\b.*$", re.I)


def _split_list(seg: str) -> list[str]:
    """Split an inline label list; numbered lists ("1) a, 2) b") split on their numbers."""
    if re.search(r"\(?\b\d+\)", seg):
        items = [x for x in re.split(r"\s*,?\s*(?:and\s+|or\s+)?\(?\b\d+\)\s*", seg) if x.strip()]
        items = [re.sub(r",?\s*(?:and|or)\s*$", "", x.strip()) for x in items]
    else:
        items = _SPLIT.split(seg)
    # Items may end in a definition ("yes if the answer is right") and the last item in
    # the sentence's own prose ("negative based on its content"); keep the head.
    items = [_ITEM_DEF.sub("", x.strip()) for x in items]
    if items:
        items[-1] = _TRAILING.sub("", items[-1])
    return items


def parse_label_set(text: str) -> list[str]:
    """Allowed labels stated in the question, in the question's spelling.

    Patterns are tried in tiers and the first tier yielding >= 2 labels wins, so an
    explicit answer format ("indicating your answer as P or N") beats a looser
    mention of the label meanings ("positive/negative").
    """

    def clean(items: list[str]) -> list[str]:
        return [lab for lab in (_clean_label(it) for it in items) if _plausible(lab)]

    def answer_format() -> list[str]:
        out: list[str] = []
        for m in re.finditer(r"\b(?:indicat\w*\s+(?:your|the)\s+answer|answer|respond|reply)\s+(?:with|as|using)\s+"
                             r"([^.\n]+)", text, re.I):
            out += clean(_split_list(m.group(1)))
        return out if len(out) >= 2 else []

    def structured() -> list[str]:
        out: list[str] = []
        # "The options are - a, b, ..., y or z."
        for m in re.finditer(r"\boptions are\s*[-:]?\s*([^.\n]+)", text, re.I):
            out += clean(_split_list(m.group(1)))
        # "Options:\n- a\n- b" / "OPTIONS: - a - b"
        for m in re.finditer(r"\b(?:options|choices)\s*:\s*((?:\s*[-*]\s*[^\n-]+)+)", text, re.I):
            out += clean(re.split(r"\s*[-*]\s+", m.group(1)))
        # "into two classes: a or b" / "to one of these categories: 1) a, 2) b" / "from these categories: a, b"
        for m in re.finditer(r"\b(?:into|as|to|from)\s+(?:one of\s+)?(?:these\s+|the\s+following\s+)?(?:\w+\s+)?"
                             r"(?:classes|categories|labels|types)\s*:\s*([^\n]+)", text, re.I):
            seg = m.group(1)
            # Labels with parenthetical definitions: "Background (Why ...?), Purpose (...), ..."
            heads = re.findall(r"(?:^|[,;]\s*|\bor\s+|\band\s+|\)\s*)([A-Z][\w-]*(?:\s[A-Z][\w-]*)?)\s*\(", seg)
            if len(heads) >= 2:
                out += clean(heads)
            else:
                out += clean(_split_list(re.split(r"\.\s|\.$", seg)[0]))
        return out

    def loose() -> list[str]:
        out: list[str] = []
        # "Label the post as NOT if ... label the post as OFFENSIVE if ..."
        out += re.findall(r"\b(?i:label|classify|mark|tag)\b[^.\n]{0,40}?\b(?i:as)\s+([A-Z][A-Z_-]{1,20})\b", text)
        # "Label the instances as "Present" or "Past"" / "(1) "yes" if ..., (2) "no" if ..."
        for m in _LABEL_SENTENCE.finditer(text):
            out += clean(_QUOTED.findall(m.group(0)))
        # "label the emotion as sadness, joy, love, or surprise" / "as individual or generic"
        for m in re.finditer(r"\b(?:label|classify|categori[sz]e)\b[^.\n]{0,60}?\bas\s+((?:[\w-]+,\s*)*[\w-]+,?\s+or\s+[\w-]+)",
                             text, re.I):
            out += clean(_split_list(m.group(1)))
        # "classify if a given review is positive/negative"
        for m in re.finditer(r"\b([A-Za-z][\w-]*)/([A-Za-z][\w-]*)\b", text):
            if _LABEL_SENTENCE.search(text[max(0, m.start() - 80):m.end() + 20]):
                out += clean([m.group(1), m.group(2)])
        return out

    for tier in (answer_format, structured, loose):
        found = tier()
        seen: dict[str, str] = {}
        for lab in found:
            seen.setdefault(lab.casefold(), lab)
        if len(seen) >= 2:
            return list(seen.values())
    return []


def _label_re(label: str) -> re.Pattern[str]:
    flags = 0 if len(label) <= 2 else re.I  # "P"/"N" must match case-sensitively
    return re.compile(r"(?<![\w-])" + re.escape(label) + r"(?![\w-])", flags)


_NEGATED = re.compile(r"\b(not|isn't|is not|neither|nor|rather than|instead of)\s+(an?\s+|the\s+)?[\"“']?$", re.I)
_VERDICT = re.compile(
    r"(classif\w*|categori[sz]\w*|label\w*|answer|output|verdict|conclusion|therefore|thus|so|"
    r"choose|chose|select\w*|making it|would be|falls? (?:into|under)|belongs? to|category)"
    r"[^.\n]{0,25}$",
    re.I,
)
_HYPOTHETICAL = re.compile(
    r"\b(if|unless|would (?:be|mean|have)|could be|might be|whereas|otherwise|indicates? (?:a|an|that)|means? (?:a|an|that)|"
    r"not applicable|for example|for instance|e\.g\.|such as|either)\b",
    re.I,
)
_ANSWER_LINE = re.compile(
    r"^\s*[*_#>\s]*(final answer|answer|output|solution|label|category|classification|result|a)\s*[*_]*\s*[:：]\s*(.+?)\s*$",
    re.I,
)


def _mentions(text: str, labels: list[str]) -> list[tuple[str, int]]:
    """(label, position) for each non-negated mention; longer labels mask shorter overlaps."""
    taken: list[tuple[int, int]] = []
    out: list[tuple[str, int]] = []
    for lab in sorted(labels, key=len, reverse=True):
        for m in _label_re(lab).finditer(text):
            if any(a < m.end() and m.start() < b for a, b in taken):
                continue
            taken.append((m.start(), m.end()))
            if not _NEGATED.search(text[max(0, m.start() - 20):m.start()]):
                out.append((lab, m.start()))
    return out


_ASSIGN_BEFORE = re.compile(r"(?:\b(?:is|as|be|under|into)|:)\s+(?:an?\s+|the\s+)?[\"“']?$", re.I)


def _assigned(text: str, pos: int, label: str) -> bool:
    before = text[max(0, pos - 60):pos]
    quoted = before.endswith(('"', "“", "'")) and text[pos + len(label):pos + len(label) + 2][:1] in ('"', "”", "'")
    return bool(quoted or _ASSIGN_BEFORE.search(before) or _VERDICT.search(before))


def extract_label(question: str, response: str) -> Extraction:
    labels = parse_label_set(question)
    if len(labels) < 2:
        return Extraction(False, method=f"label set not parseable ({labels})")

    # 1. Explicit final answer line.
    for line in reversed([ln for ln in response.splitlines() if ln.strip()]):
        m = _ANSWER_LINE.match(line)
        if m:
            value = _clean_label(m.group(2))
            exact = [lab for lab in labels if lab.casefold() == value.casefold()]
            if exact:
                return Extraction(True, exact[0], "answer_line_exact")
            hits = {lab for lab, _ in _mentions(m.group(2), labels)}
            if len(hits) == 1:
                return Extraction(True, hits.pop(), "answer_line_mention")
            break  # an answer line that is ambiguous is not overridden by prose

    # 2. Final paragraph, minus sentences that are conditional, hypothetical or
    #    definitional ("if there is no verb, answer 'Present'", "'Inversion' would
    #    mean ..."): those name labels without assigning one to this input.
    paras = [p for p in re.split(r"\n\s*\n", response.strip()) if p.strip()]
    sentences = re.split(r"(?<=[.!?])\s+|\n", paras[-1]) if paras else []
    final = " ".join(s for s in sentences if not _HYPOTHETICAL.search(s))
    # A label counts only where it is *assigned* (verdict phrase, quoted, or right
    # after is/as/be/under/into/":"), not where it is merely used as a word
    # ("its focus on the political group").
    ments = _mentions(final, labels)
    distinct = {lab for lab, _ in ments}
    assigned = {lab for lab, pos in ments if _assigned(final, pos, lab)}
    if len(assigned) == 1:
        return Extraction(True, assigned.pop(), "final_paragraph_assigned")
    if len(assigned) > 1:
        return Extraction(False, method=f"competing labels in final paragraph: {sorted(assigned)}")
    if distinct:
        return Extraction(False, method=f"label mentioned but not assigned: {sorted(distinct)}")
    return Extraction(False, method="no allowed label in final answer position")


def extract_json(response: str) -> Extraction:
    # c_json_parses has already required the response (or its single fence) to parse.
    body = response.strip()
    m = _FENCE.match(body)
    if m:
        body = m.group(1)
    try:
        obj = json.loads(body)
    except json.JSONDecodeError:
        return Extraction(False, method="JSON does not parse")
    return Extraction(True, json.dumps(obj, ensure_ascii=False), "json")


def parse_field_names(text: str) -> list[str]:
    m = re.search(r"\b(?:following (?:fields|attributes|keys)|with (?:the )?(?:following )?fields)\s*:?\s*([^\n.]+)",
                  text, re.I)
    if not m:
        return []
    return [f for f in (_clean_label(x) for x in _SPLIT.split(m.group(1))) if _plausible(f)]


def extract_fields(question: str, response: str) -> Extraction:
    names = parse_field_names(question)
    if not names:
        return Extraction(False, method="field names not parseable")
    lines: list[str] = []
    for name in names:
        pat = re.compile(r"^\s*[-*]?\s*[*_]*" + re.escape(name) + r"[*_]*\s*[:=]\s*(.*?)\s*$", re.I | re.M)
        vals = pat.findall(response)
        if len(vals) != 1:
            return Extraction(False, method=f"field {name!r} found {len(vals)}x")
        lines.append(f"{name}: {vals[0]}")
    return Extraction(True, "\n".join(lines), "fields")


_LIST_ITEM = re.compile(r"^\s*(?:\d+[.)]|[-*•])\s+(.+?)\s*$")
_FINAL_LINE = re.compile(
    r"^\s*[*_#>\s]*(final answer|answer|output|solution)\s*[*_]*\s*[:：]\s*(.+?)\s*$", re.I
)
_LIST_INTRO = re.compile(r"(entit|ingredient|list|output|answer|solution)[^\n]*:\s*$", re.I)
_MAX_ENTITY_WORDS = 8


def _clean_entity(s: str) -> str:
    s = re.sub(r"\s*\([^)]*\)\s*$", "", s.strip())  # trailing note: "sugar (optional)"
    return s.strip().strip("\"'“”`*.,;:").strip()


def _comma_items(s: str) -> list[str]:
    return [x for x in (_clean_entity(i) for i in s.split(",")) if x]


def _ws(s: str) -> str:
    return " ".join(s.split()).casefold()


def extract_entities(question: str, response: str) -> Extraction:
    """Entities as a JSON list of strings, each grounded verbatim in the question."""
    body = response.strip()
    lines = [ln for ln in body.splitlines() if ln.strip()]
    items: list[str] | None = None
    method = ""

    if len(lines) == 1 and not re.search(r"[.!?]\s+[A-Z]", body):
        items, method = _comma_items(lines[0]), "entities_whole_line"
    elif lines and all(_LIST_ITEM.match(ln) for ln in lines):
        items, method = [_clean_entity(_LIST_ITEM.match(ln).group(1)) for ln in lines], "entities_whole_list"
    else:
        finals = [m for m in (_FINAL_LINE.match(ln) for ln in lines) if m]
        if finals:
            items, method = _comma_items(finals[-1].group(2)), "entities_answer_line"
        else:
            # Last contiguous list block, introduced by "...named entities/ingredients...:"
            # A list line ending in ":" ("7. Finally, list the entities:") is an intro, not an item.
            def is_item(ln: str) -> bool:
                return bool(_LIST_ITEM.match(ln)) and not ln.rstrip().endswith(":")

            blocks: list[tuple[int, list[str]]] = []
            i = 0
            while i < len(lines):
                if is_item(lines[i]):
                    start = i
                    while i < len(lines) and is_item(lines[i]):
                        i += 1
                    blocks.append((start, lines[start:i]))
                else:
                    i += 1
            if blocks:
                start, block = blocks[-1]
                if start > 0 and _LIST_INTRO.search(lines[start - 1]):
                    items = [_clean_entity(_LIST_ITEM.match(ln).group(1)) for ln in block]
                    method = "entities_intro_list"
    if not items:
        return Extraction(False, method="no isolatable entity list")
    items = [x for x in items if x]
    long = [x for x in items if len(x.split()) > _MAX_ENTITY_WORDS]
    if long:
        return Extraction(False, method=f"item is prose, not an entity: {long[0][:60]!r}")
    # Grounded if found in the question as written, or with its parentheses removed
    # ("oil for frying" for "oil (for frying)").
    srcs = (_ws(question), _ws(re.sub(r"[()]", "", question)))
    ungrounded = [x for x in items if not any(_ws(x) in src for src in srcs)]
    if ungrounded:
        return Extraction(False, method=f"{method}: not found in input: {ungrounded[:3]}")
    seen: set[str] = set()
    uniq = [x for x in items if not (_ws(x) in seen or seen.add(_ws(x)))]
    return Extraction(True, json.dumps(uniq, ensure_ascii=False), method)


NORMALIZED_FAMILIES = ("classification", "json", "fields", "ner")


def normalize(d: dict[str, Any]) -> tuple[str | None, Extraction | None]:
    """Return (family, extraction); extraction is None when the family is not normalized."""
    family = detect(d["system"], d["question"])
    if family not in NORMALIZED_FAMILIES:
        return family, None
    if family == "classification":
        return family, extract_label(d["question"], d["response"])
    if family == "json":
        return family, extract_json(d["response"])
    if family == "ner":
        return family, extract_entities(d["question"], d["response"])
    return family, extract_fields(d["question"], d["response"])


# --- I/O ---------------------------------------------------------------------


def read_records(path: Path) -> list[Record]:
    out: list[Record] = []
    with path.open("rb") as f:
        for i, raw in enumerate(f, 1):
            if not raw.strip():
                continue
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError as e:
                text = raw.decode("utf-8", errors="replace")
                try:
                    data = json.loads(text)
                except json.JSONDecodeError:
                    data = {"_raw": text.rstrip("\n")}
                out.append(Record(i, data, f"invalid UTF-8 at byte {e.start}"))
                continue
            try:
                data = json.loads(text)
            except json.JSONDecodeError as e:
                out.append(Record(i, {"_raw": text.rstrip("\n")}, f"not valid JSON: {e.msg}"))
                continue
            out.append(Record(i, data if isinstance(data, dict) else {"_raw": data}))
    return out


def to_chat(d: dict[str, Any]) -> dict[str, Any]:
    row: dict[str, Any] = {"messages": [
        {"role": "system", "content": d["system"]},
        {"role": "user", "content": d["question"]},
        {"role": "assistant", "content": d["response"]},
    ]}
    if "rationale" in d:
        row["rationale"] = d["rationale"]  # reference only; mlx-lm trains on `messages`
    return row


def write_jsonl(path: Path, rows: list[dict[str, Any]], *, ascii_escape: bool = False) -> None:
    # ascii_escape=True keeps rejected records writable even when they hold lone
    # surrogates (which cannot be encoded as UTF-8): they are kept as \\udXXX escapes.
    tmp = path.with_suffix(path.suffix + ".tmp")
    with tmp.open("w", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=ascii_escape) + "\n")
    tmp.replace(path)


def git_commit() -> str | None:
    try:
        return subprocess.check_output(
            ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
        ).strip()
    except Exception:
        return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", type=Path, default=ROOT / "data" / "raw.jsonl")
    ap.add_argument("--out-dir", type=Path, default=ROOT / "data")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--telemetry", type=Path, default=ROOT / "telemetry" / "curation.jsonl")
    args = ap.parse_args()

    records = read_records(args.input)
    ctx = Context(Counter(r.record_id() for r in records))
    gate = PreActionGate()

    clean: list[dict[str, Any]] = []
    rejected: list[dict[str, Any]] = []
    by_reason: Counter[str] = Counter()
    fired_any: Counter[str] = Counter()
    for rec in records:
        dec = gate.evaluate(rec, ctx)
        if dec.admitted:
            clean.append({k: rec.data[k] for k in FIELDS})
            continue
        by_reason[dec.firing[0]] += 1
        fired_any.update(dec.firing)
        rejected.append({
            **rec.data,
            "reason": dec.firing[0],
            "reasons": list(dec.firing),
            "detail": dec.details,
            "line": rec.line_no,
            "evidence_id": dec.evidence_id,
        })

    # Normalization: replace long responses with the isolated final answer.
    gate_passed = len(clean)
    normalized: list[dict[str, Any]] = []
    norm_methods: Counter[str] = Counter()
    norm_by_family: Counter[str] = Counter()
    norm_rejected = 0
    passthrough = 0
    for d in clean:
        family, ex = normalize(d)
        if ex is None:
            passthrough += 1
            normalized.append(d)
            continue
        if not ex.ok:
            norm_rejected += 1
            by_reason["no_extractable_answer"] += 1
            rejected.append({
                **d,
                "reason": "no_extractable_answer",
                "reasons": ["no_extractable_answer"],
                "detail": {"no_extractable_answer": f"{family}: {ex.method}"},
            })
            continue
        norm_methods[ex.method] += 1
        norm_by_family[str(family)] += 1
        normalized.append({**d, "response": ex.answer, "rationale": d["response"]})
    clean = normalized

    args.out_dir.mkdir(parents=True, exist_ok=True)
    write_jsonl(args.out_dir / "clean.jsonl", clean)
    write_jsonl(args.out_dir / "rejected.jsonl", [redact_record(r) for r in rejected], ascii_escape=True)

    # Seeded 80/10/10 split; sort first so the split depends only on content + seed.
    pool = sorted(clean, key=lambda d: d["id"])
    random.Random(args.seed).shuffle(pool)
    n = len(pool)
    n_train, n_valid = int(n * 0.8), int(n * 0.1)
    splits = {
        "train": pool[:n_train],
        "valid": pool[n_train:n_train + n_valid],
        "test": pool[n_train + n_valid:],
    }
    for name, rows in splits.items():
        write_jsonl(args.out_dir / f"{name}.jsonl", [to_chat(d) for d in rows])

    n_norm = sum(norm_by_family.values())
    print(f"input:    {len(records):,}  ({rel(args.input)})")
    print(f"gate:     {gate_passed:,} passed, {len(records) - gate_passed:,} rejected")
    for c in SPEC:
        cid = c["id"]
        print(f"  {cid:<16} {by_reason[cid]:>5,} primary   {fired_any[cid]:>5,} fired")
    print(f"normalize: {n_norm:,} normalized, {norm_rejected:,} rejected (no_extractable_answer), "
          f"{passthrough:,} passed through unchanged")
    print(f"  by family: {dict(norm_by_family)}")
    print(f"  by method: {dict(norm_methods)}")
    print(f"clean:    {len(clean):,}")
    print(f"rejected: {len(rejected):,}")
    print("split (seed=%d): " % args.seed + "  ".join(f"{k}={len(v):,}" for k, v in splits.items()))

    args.telemetry.parent.mkdir(parents=True, exist_ok=True)
    with args.telemetry.open("a", encoding="utf-8") as tf:
        tf.write(json.dumps({
            "ts": datetime.now(timezone.utc).isoformat(),
            "step": "dq_gate",
            "git_commit": git_commit(),
            "input": rel(args.input),
            "seed": args.seed,
            "total": len(records),
            "clean": len(clean),
            "rejected": len(rejected),
            "splits": {k: len(v) for k, v in splits.items()},
            "rejected_by_reason": {
                **{c["id"]: by_reason[c["id"]] for c in SPEC},
                "no_extractable_answer": by_reason["no_extractable_answer"],
            },
            "fired_by_constraint": {c["id"]: fired_any[c["id"]] for c in SPEC},
            "normalized": n_norm,
            "normalized_by_family": dict(norm_by_family),
            "normalized_by_method": dict(norm_methods),
            "passthrough": passthrough,
        }) + "\n")

    return 0 if clean else 1


if __name__ == "__main__":
    sys.exit(main())
