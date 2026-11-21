"""Plumbing shared by eval_local.py and eval_claude.py: test-record loading
(with ids), resume, per-record output, powermetrics energy sidecar, summary."""

from __future__ import annotations

import json
import os
import re
import signal
import subprocess
import sys
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import scoring  # noqa: E402

EVAL_DIR = ROOT / "telemetry" / "eval"

# Eval modes. strict: an answer-format line is appended to every user message,
# 128 output tokens. asis: prompts untouched, 512 output tokens (verbose
# answers are scored with extracted_em, see scripts/scoring.py).
MODES = ("strict", "asis")
STRICT_SUFFIX = "Answer with the label only, or a JSON list for entity questions. No explanation."
MODE_MAX_TOKENS = {"strict": 128, "asis": 512}


def user_content(record: dict, mode: str) -> str:
    text = record["messages"][1]["content"]
    if mode == "strict":
        return text.rstrip("\n") + "\n\n" + STRICT_SUFFIX
    return text
SUMMARY = ROOT / "telemetry" / "eval.jsonl"


def rel(p) -> str | None:
    if p is None:
        return None
    p = Path(p).resolve()
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def _id_index() -> dict[tuple[str, str, str], str]:
    """The split files carry no ids; recover them from data/clean.jsonl by
    (system, question, response), which is unique for every test record."""
    idx: dict[tuple[str, str, str], str] = {}
    with open(ROOT / "data" / "clean.jsonl") as f:
        for line in f:
            d = json.loads(line)
            idx[(d["system"], d["question"], d["response"])] = d["id"]
    return idx


def load_records(path, limit: int | None = None) -> list[dict]:
    """Chat-format records with `id` and `family` attached, in file order."""
    idx = None
    out = []
    with open(path) as f:
        for line in f:
            r = json.loads(line)
            if "id" not in r:
                idx = idx or _id_index()
                m = r["messages"]
                key = (m[0]["content"], m[1]["content"], m[2]["content"])
                if key not in idx:
                    sys.exit(f"{path}: record not found in data/clean.jsonl (no id)")
                r["id"] = idx[key]
            r.setdefault("family", scoring.family_of(r))
            out.append(r)
    ids = [r["id"] for r in out]
    if len(set(ids)) != len(ids):
        sys.exit(f"{path}: duplicate record ids")
    return out[:limit] if limit else out


def load_done(out_path: Path, mode: str) -> dict[str, dict]:
    """Per-record rows already written (resume). Rows with an error are not
    counted as done, so a rerun retries them. Refuses to resume a file
    written in another mode (or before modes existed)."""
    done = {}
    if out_path.exists():
        with open(out_path) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue          # torn last line from a killed run
                if row.get("mode") != mode:
                    sys.exit(f"{rel(out_path)} holds rows from mode {row.get('mode')!r}, not {mode!r}; "
                             f"use another --name")
                if row.get("error") is None:
                    done[row["id"]] = row
    return done


class RowWriter:
    def __init__(self, path: Path):
        path.parent.mkdir(parents=True, exist_ok=True)
        self.f = open(path, "a")
        self.lock = threading.Lock()

    def write(self, row: dict):
        with self.lock:
            self.f.write(json.dumps(row) + "\n")
            self.f.flush()

    def close(self):
        self.f.close()


def git_commit() -> str:
    try:
        sha = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
        dirty = subprocess.run(["git", "diff", "--quiet", "HEAD", "--", "scripts", "configs", "gates"],
                               cwd=ROOT).returncode != 0
        return sha + ("-dirty" if dirty else "")
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def latency_block(rows: list[dict]) -> dict:
    return {
        "ttft_s": {**scoring.percentiles([r.get("ttft_s") for r in rows]),
                   "mean": _mean([r.get("ttft_s") for r in rows])},
        "e2e_s": {**scoring.percentiles([r.get("e2e_s") for r in rows]),
                  "mean": _mean([r.get("e2e_s") for r in rows])},
    }


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return round(sum(xs) / len(xs), 4) if xs else None


def append_summary(rec: dict):
    SUMMARY.parent.mkdir(parents=True, exist_ok=True)
    rec = {"ts": datetime.now(timezone.utc).isoformat(), **rec}
    with open(SUMMARY, "a") as f:
        f.write(json.dumps(rec) + "\n")
    return rec


def scored_rows(records: list[dict], done: dict[str, dict]) -> list[dict]:
    """Rows for the records in this selection that have an output, re-scored
    from the stored output so the summary always uses the current scorer."""
    rows = []
    for r in records:
        row = done.get(r["id"])
        if row is None:
            continue
        rows.append({**row, **scoring.score_record(r, row["output"])})
    return rows


# --- powermetrics sidecar (same parsing as scripts/train.sh) ---------------

class PowerSampler:
    """sudo -n powermetrics -> grep -> log file, like train.sh. Needs the
    NOPASSWD sudoers rule for /usr/bin/powermetrics."""

    def __init__(self, log_path: Path):
        self.log_path = log_path
        self.pm = self.grep = None

    def start(self):
        self.log_path.parent.mkdir(parents=True, exist_ok=True)
        self.out = open(self.log_path, "w")
        self.err = open(str(self.log_path) + ".err", "w")
        self.pm = subprocess.Popen(
            ["sudo", "-n", "/usr/bin/powermetrics", "--samplers", "cpu_power,gpu_power", "-i", "1000", "-b", "1"],
            stdout=subprocess.PIPE, stderr=self.err)
        self.grep = subprocess.Popen(
            ["grep", "--line-buffered", "-E", r"^\*\*\* Sampled system activity|^(CPU|GPU) Power:"],
            stdin=self.pm.stdout, stdout=self.out)
        self.pm.stdout.close()
        time.sleep(2)
        if self.grep.poll() is not None or self.pm.poll() is not None or self.log_path.stat().st_size == 0:
            self.stop()
            raise RuntimeError(f"powermetrics failed to start: {open(str(self.log_path) + '.err').read()}")

    def stop(self):
        # Kill grep; powermetrics (root) then dies of SIGPIPE on its next write.
        if self.grep and self.grep.poll() is None:
            self.grep.send_signal(signal.SIGTERM)
            self.grep.wait()
        if self.pm:
            try:
                self.pm.wait(timeout=3)
            except subprocess.TimeoutExpired:
                pass
        for fh in (getattr(self, "out", None), getattr(self, "err", None)):
            if fh:
                fh.close()

    def energy(self) -> dict:
        cpu_mj = gpu_mj = total_ms = 0.0
        samples = 0
        dt = None
        seen = set()
        try:
            text = open(self.log_path, errors="replace").read()
        except OSError:
            text = ""
        for line in text.splitlines():
            m = re.search(r"\(([\d.]+)ms elapsed\)", line)
            if m:
                dt = float(m.group(1)); samples += 1; total_ms += dt; seen = set()
                continue
            m = re.match(r"\s*(CPU|GPU) Power:\s*([\d.]+)\s*mW", line)
            if m and dt is not None and m.group(1) not in seen:
                seen.add(m.group(1))
                e = float(m.group(2)) * dt / 1000.0
                if m.group(1) == "CPU":
                    cpu_mj += e
                else:
                    gpu_mj += e
        wh = lambda mj: round(mj / 3.6e6, 6)
        return {
            "watt_hours": wh(cpu_mj + gpu_mj) if samples else None,
            "cpu_wh": wh(cpu_mj) if samples else None,
            "gpu_wh": wh(gpu_mj) if samples else None,
            "avg_gpu_w": round(gpu_mj / total_ms, 2) if total_ms else None,
            "energy_samples": samples,
            "energy_log": rel(self.log_path),
        }
