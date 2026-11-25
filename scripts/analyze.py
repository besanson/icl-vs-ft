#!/usr/bin/env python3
"""Cost crossover, cache curve and fidelity figures for the paper.

  .venv/bin/python scripts/analyze.py

Inputs:  configs/scenarios.yaml, configs/pricing.yaml, telemetry/eval.jsonl,
         telemetry/training.jsonl, telemetry/cache_sweep.jsonl
Outputs: paper/figures/crossover.pdf, cache_curve.pdf, fidelity.pdf
         paper/numbers.json   every number the paper cites
         paper/nstar.md       the N* table
         paper/drift.md       label-drift accuracy and break-even retraining interval
         telemetry/analysis.jsonl  one line per run (CLAUDE.md rule 3)

Cost model (EUR):
  self-hosted, per query   c_s = hourly_rate * t_q + energy_q * price_kWh
                           t_q = 1 / requests_per_s hours/3600 (per scenario; measured or assumed)
                           hourly_rate = purchase / amortization_hours (owned) or the cloud rate
                           energy_q = measured Wh/query (laptop) or power_w * t_q (box); 0 for cloud
  self-hosted, fixed       C_train = hourly_rate * (train_h + curation_h) + energy * price_kWh
                           energy = measured training Wh + curation at the run's mean power (laptop)
                                    or power_w * (train_h + curation_h) (box); 0 for cloud
  frontier, per query      c_f = mean USD/request of the eval runs * usd_to_eur
  break-even               N* = C_train / (c_f - c_s); none if c_f <= c_s
  retraining interval      D* = (C_retrain - U) / (c_f - c_s): with a label change every D
                           queries the adapter (retrain, C_retrain = C_train) beats the
                           frontier (update the document, U = measured cache-write cost) iff D > D*
"""

from __future__ import annotations

import json
import math
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import median

import matplotlib
matplotlib.use("pdf")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import yaml  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIG = ROOT / "paper" / "figures"
LENGTHS = ["4k", "16k", "32k", "64k"]

# Validated categorical palette (dataviz skill reference, light mode), fixed order.
SERIES = ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948"]
INK, INK2, GRID = "#0b0b0b", "#52514e", "#e4e3df"
LEN_COLOR = dict(zip(LENGTHS, SERIES[:4]))
SCEN_COLOR = {"laptop": SERIES[4], "box": SERIES[5], "cloud": SERIES[6]}
GROUP_COLOR = {"frontier": SERIES[0], "adapter": SERIES[1], "base+doc": SERIES[2], "base": SERIES[3]}

plt.rcParams.update({
    "font.size": 8, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "axes.axisbelow": True,
    "axes.spines.top": False, "axes.spines.right": False, "legend.frameon": False,
    "lines.linewidth": 1.5, "pdf.fonttype": 42,
})


def jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in open(path) if l.strip()]


def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def last_ok(evals: list[dict]) -> dict[str, dict]:
    out = {}
    for r in evals:
        if r.get("status") == "ok":
            out[r["name"]] = r
    return out


# --- cost model -------------------------------------------------------------

def frontier_costs(cfg, evals, pricing):
    """EUR per query per (length, cached|uncached), with provenance."""
    fx = cfg["usd_to_eur"]
    price = pricing["models"][cfg["frontier"]["model"]]

    def reprice_uncached(r):
        u = r["usage"]
        all_in = u["input_tokens"] + u["cache_creation_input_tokens"] + u["cache_read_input_tokens"]
        return (all_in * price["input"] + u["output_tokens"] * price["output"]) / 1e6 / r["n_scored"]

    out, checks = {}, {}
    for L in LENGTHS:
        cell = cfg["frontier"]["lengths"][L]
        for kind in ("cached", "uncached"):
            runs = [evals[n] for n in cell[kind] if n in evals]
            if runs:
                usd = sum(r["usd_total"] / r["n_scored"] for r in runs) / len(runs)
                src = "measured"
            else:
                base = [evals[n] for n in cell["cached"] if n in evals]
                usd = sum(reprice_uncached(r) for r in base) / len(base)
                src = "derived from cached run tokens at the input rate"
                runs = base
            out[(L, kind)] = {
                "usd_per_query": usd, "eur_per_query": usd * fx, "source": src,
                "runs": [r["name"] for r in runs],
                "refdoc_tokens": runs[0]["refdoc_tokens"],
                "ttft_p50_s": sum(r["latency"]["ttft_s"]["p50"] for r in runs) / len(runs),
            }
        # validate the derivation where both exist
        cached = [evals[n] for n in cell["cached"] if n in evals]
        unc = [evals[n] for n in cell["uncached"] if n in evals]
        if cached and unc:
            derived = sum(reprice_uncached(r) for r in cached) / len(cached)
            measured = sum(r["usd_total"] / r["n_scored"] for r in unc) / len(unc)
            checks[L] = {"derived_usd": derived, "measured_usd": measured, "rel_error": derived / measured - 1}
    return out, checks


def self_hosted(cfg, train, adapter_eval):
    train_h = train["wall_s"] / 3600
    cur_h = cfg["curation_hours"]
    kwh = cfg["electricity_eur_per_kwh"] / 1000          # EUR per Wh
    wh_q_measured = adapter_eval["watt_hours"] / adapter_eval["n_scored"]
    mean_train_w = train["watt_hours"] / train_h
    out = {}
    for key, s in cfg["scenarios"].items():
        t_q_h = 1 / s["requests_per_s"] / 3600
        if "eur_per_hour" in s:
            rate, e_q, e_fixed = s["eur_per_hour"], 0.0, 0.0
        else:
            rate = s["purchase_eur"] / cfg["amortization_hours"]
            if s.get("power") == "measured":
                e_q = wh_q_measured
                e_fixed = train["watt_hours"] + mean_train_w * cur_h
            else:
                e_q = s["power_w"] * t_q_h
                e_fixed = s["power_w"] * (train_h + cur_h)
        c_s = rate * t_q_h + e_q * kwh
        c_train = rate * (train_h + cur_h) + e_fixed * kwh
        out[key] = {"label": s["label"], "eur_per_hour": rate, "serving_s_per_query": t_q_h * 3600,
                    "requests_per_s": s["requests_per_s"], "throughput_source": s["throughput_source"],
                    "throughput_note": s.get("throughput_note"),
                    "queries_per_day_at_ceiling": s["requests_per_s"] * 86400,
                    "wh_per_query": e_q, "eur_per_query": c_s,
                    "train_hours": train_h, "curation_hours": cur_h, "fixed_wh": e_fixed,
                    "c_train_eur": c_train}
    return out


def nstar(c_train, c_f, c_s):
    return c_train / (c_f - c_s) if c_f > c_s else None


# --- label drift (scripts/build_drift.py, scripts/drift_run.sh) ---------------

def drift_results(evals, front, hosted, usd_to_eur):
    """Accuracy before/after the label swap for both arms, and the break-even
    retraining interval. Per drift event the frontier arm pays one document
    update U (the extra cost of the first request after the change, a cache
    write) and the adapter arm pays one retraining C_retrain (measured training
    run + curation, as C_train). With a drift event every D queries the adapter
    is cheaper iff D > D* = (C_retrain - U) / (c_f - c_s)."""
    out = {"variants": [], "retraining": {}, "break_even_retrain_interval": {}}
    us = []
    for mpath in sorted((ROOT / "data" / "drift").glob("manifest_k*.json"), key=lambda p: int(p.stem[10:])):
        m = json.loads(mpath.read_text())
        k = m["k"]
        swapped, in_task = set(m["swapped_ids"]), set(m["in_swapped_task_ids"])
        post_recs = {r["id"]: r for r in jsonl(ROOT / m["post"])}
        v = {"k": k, "tasks_swapped": len(m["swaps"]), "n_recurring_tasks": m["n_recurring_tasks_test_sub"],
             "pairs": [s["pair"] for s in m["swaps"]], "n_swapped_records": len(swapped), "arms": {}}
        for arm in ("sonnet", "adapter"):
            pre, post = evals.get(f"drift-k{k}-{arm}-pre"), evals.get(f"drift-k{k}-{arm}-post")
            if not (pre and post):
                continue
            pre_rows = [r for r in jsonl(ROOT / pre["output"]) if r.get("family") == "classification" and not r.get("error")]
            post_rows = [r for r in jsonl(ROOT / post["output"]) if r.get("family") == "classification" and not r.get("error")]

            def acc(rows):
                n, h = len(rows), sum(r["norm_em"] for r in rows)
                return {"n": n, "acc": h / n if n else None, "ci95": wilson(int(h), n)}
            sw = [r for r in post_rows if r["id"] in swapped]
            old = sum(scoring_norm(r.get("output", "")) == scoring_norm(post_recs[r["id"]]["drift_orig_label"]) for r in sw)
            a = {"pre": acc(pre_rows), "post_all": acc(post_rows), "post_swapped": acc(sw),
                 "post_unswapped": acc([r for r in post_rows if r["id"] not in swapped]),
                 "post_swapped_answered_old_label": old / len(sw) if sw else None,
                 "pre_run": pre["name"], "post_run": post["name"]}
            if arm == "sonnet":
                rows = jsonl(ROOT / post["output"])
                first = min(rows, key=lambda r: r["ts"])
                rest = sorted(r["usd"] for r in rows if r is not first and r.get("usd") is not None)
                u = first["usd"] - median(rest)
                a.update(update_usd=u, first_request_usd=first["usd"], median_request_usd=median(rest),
                         usd_total=pre["usd_total"] + post["usd_total"])
                us.append(u)
            v["arms"][arm] = a
        out["variants"].append(v)
    u_eur = (sum(us) / len(us) if us else 0.0) * usd_to_eur
    out["frontier_update_eur"] = u_eur
    for key, h in hosted.items():
        out["retraining"][key] = {"c_retrain_eur": h["c_train_eur"], "train_hours": h["train_hours"],
                                  "curation_hours": h["curation_hours"], "fixed_wh": h["fixed_wh"]}
        out["break_even_retrain_interval"][key] = {
            f"{L}_{kind}": (nstar(h["c_train_eur"] - u_eur, front[(L, kind)]["eur_per_query"], h["eur_per_query"]))
            for L in LENGTHS for kind in ("cached", "uncached")}
    return out


def scoring_norm(text):
    sys.path.insert(0, str(ROOT / "scripts"))
    import scoring
    return scoring.normalize(scoring.first_line(text or ""))


# --- reviewer revision --------------------------------------------------------

def rows_of(run, family="classification"):
    return {r["id"]: r for r in jsonl(ROOT / run["output"]) if r.get("family") == family and not r.get("error")}


def task_of_ids():
    """id -> classification task (casefolded label set), and the set of recurring tasks."""
    sys.path.insert(0, str(ROOT / "gates")); sys.path.insert(0, str(ROOT / "scripts"))
    from dq_gate import parse_label_set
    import eval_common as ec
    task = {}
    for r in ec.load_records(ROOT / "data" / "test.jsonl"):
        if r["family"] == "classification":
            task[r["id"]] = tuple(sorted(l.casefold() for l in parse_label_set(r["messages"][1]["content"])))
    return task


def paired(evals, rev):
    """Adapter vs primary frontier arm on the scored classification records they share."""
    a_run, f_run = evals[rev["paired_adapter_run"]], evals[rev["primary_frontier_run"]]
    A, F = rows_of(a_run), rows_of(f_run)
    ids = sorted(set(A) & set(F))
    a = np.array([A[i]["norm_em"] for i in ids]); f = np.array([F[i]["norm_em"] for i in ids])
    d = a - f
    rng = np.random.default_rng(rev["paired_bootstrap"]["seed"]); B = rev["paired_bootstrap"]["resamples"]
    idx = rng.integers(0, len(ids), (B, len(ids)))
    boot = d[idx].mean(axis=1)
    b, c = int(((a == 1) & (f == 0)).sum()), int(((a == 0) & (f == 1)).sum())
    from math import comb
    p_mcnemar = min(1.0, 2 * sum(comb(b + c, k) for k in range(0, min(b, c) + 1)) / 2 ** (b + c)) if b + c else 1.0
    out = {"adapter_run": a_run["name"], "frontier_run": f_run["name"], "n": len(ids),
           "adapter_correct": int(a.sum()), "frontier_correct": int(f.sum()),
           "both_correct": int(((a == 1) & (f == 1)).sum()), "both_wrong": int(((a == 0) & (f == 0)).sum()),
           "adapter_only": b, "frontier_only": c, "diff": float(d.mean()),
           "diff_ci95_item_bootstrap": [float(np.percentile(boot, 2.5)), float(np.percentile(boot, 97.5))],
           "mcnemar_exact_p": p_mcnemar, "bootstrap": rev["paired_bootstrap"]}
    # task-level sensitivity: recurring label sets as clusters, every other record its own cluster
    task = task_of_ids()
    counts = defaultdict(int)
    for i in task:
        counts[task[i]] += 1
    rec = {t for t, n in counts.items() if n >= rev["recurring_task_min_records"]}
    clusters = defaultdict(list)
    for j, i in enumerate(ids):
        clusters[task[i] if task[i] in rec else ("_single", i)].append(j)
    cl = list(clusters.values())
    sums = np.array([d[c].sum() for c in cl]); sizes = np.array([len(c) for c in cl])
    ci = rng.integers(0, len(cl), (B, len(cl)))
    cboot = sums[ci].sum(axis=1) / sizes[ci].sum(axis=1)
    rec_tasks = [c for k, c in clusters.items() if k in rec]
    per_task = np.array([d[c].mean() for c in rec_tasks])
    tboot = per_task[rng.integers(0, len(per_task), (B, len(per_task)))].mean(axis=1)
    rec_ids = [j for c in rec_tasks for j in c]
    out["task_level"] = {
        "n_recurring_tasks": len(rec_tasks), "n_records_in_recurring_tasks": len(rec_ids),
        "n_clusters": len(cl),
        "diff_ci95_cluster_bootstrap": [float(np.percentile(cboot, 2.5)), float(np.percentile(cboot, 97.5))],
        "recurring_only_diff": float(d[rec_ids].mean()),
        "task_weighted_diff": float(per_task.mean()),
        "task_weighted_diff_ci95": [float(np.percentile(tboot, 2.5)), float(np.percentile(tboot, 97.5))],
        "tasks_adapter_better": int((per_task > 0).sum()), "tasks_frontier_better": int((per_task < 0).sum()),
        "tasks_tied": int((per_task == 0).sum())}
    return out


def ladder(evals, rev):
    """Classification EM under three scorers (raw, normalized, curation's extractor)."""
    out = []
    for m in rev["ladder"]:
        row = {"model": m["model"]}
        for arm in ("base", "doc", "adapter"):
            r = evals.get(m[arm])
            if not r:
                continue
            c = r["metrics"]["classification"]
            row[arm] = {"run": r["name"], "n": c["n"], "raw_em": c["strict_em"], "norm_em": c["norm_em"],
                        "extractor_em": c["extracted_em"], "no_parse": c["no_parseable_share"]}
        out.append(row)
    return out


def frontier_arm(evals, name, cfg, hosted, primary_em):
    """Full-test frontier configuration: fidelity, tokens, price per request and its own N*."""
    r = evals.get(name)
    if not r:
        return None
    c, e = r["metrics"]["classification"], r["metrics"]["entity"]
    usd_q = r["usd_total"] / r["n_scored"]
    eur_q = usd_q * cfg["usd_to_eur"]
    u = r["usage"]
    return {"run": r["name"], "refdoc": r.get("refdoc"), "refdoc_tokens": r.get("refdoc_tokens"),
            "cls_em": c["norm_em"], "cls_em_ci95": c["norm_em_ci95"], "cls_strict_em": c["strict_em"],
            "no_parse": c["no_parseable_share"], "entity_f1": e["entity_f1"], "entity_f1_ci95": e["entity_f1_ci95"],
            "n_cls": c["n"], "n_ent": e["n"], "input_tokens_per_request": u["input_tokens"] / r["n_scored"],
            "cache_creation_tokens_per_request": u["cache_creation_input_tokens"] / r["n_scored"],
            "cache_read_tokens_per_request": u["cache_read_input_tokens"] / r["n_scored"],
            "output_tokens_per_request": u["output_tokens"] / r["n_scored"], "usd_per_request": usd_q,
            "eur_per_request": eur_q, "usd_total": r["usd_total"], "ttft_p50_s": r["latency"]["ttft_s"]["p50"],
            "gap_to_primary": primary_em - c["norm_em"],
            "is_primary": abs(primary_em - c["norm_em"]) <= cfg["revision"]["primary_switch_margin"],
            "n_star": {k: nstar(h["c_train_eur"], eur_q, h["eur_per_query"]) for k, h in hosted.items()}}


def nodoc_arm(evals, rev, cfg, hosted, primary_em):
    return frontier_arm(evals, rev["nodoc_run"], cfg, hosted, primary_em)


def paired_counts(evals, a_name, b_name):
    """Classification records scored by both runs, matched by id: a's gains and losses against b."""
    if a_name not in evals or b_name not in evals:
        return None
    A, B = rows_of(evals[a_name]), rows_of(evals[b_name])
    ids = sorted(set(A) & set(B))
    gains = sum(1 for i in ids if A[i]["norm_em"] == 1 and B[i]["norm_em"] == 0)
    losses = sum(1 for i in ids if A[i]["norm_em"] == 0 and B[i]["norm_em"] == 1)
    return {"a": a_name, "b": b_name, "n": len(ids), "a_correct": int(sum(A[i]["norm_em"] for i in ids)),
            "b_correct": int(sum(B[i]["norm_em"] for i in ids)), "gains": gains, "losses": losses,
            "net": gains - losses}


def cost_ratios(sweep, front):
    """Price of a cache miss relative to a hit, with document length and billing mode."""
    hit = [r["usd"] for r in sweep if r.get("cache_read_input_tokens", 0) > 0 and r.get("cache_creation_input_tokens", 0) == 0]
    miss = [r["usd"] for r in sweep if r.get("cache_creation_input_tokens", 0) > 0]
    out = {"sweep_4k_5min": {"refdoc_tokens": sweep[0]["refdoc_tokens"] if sweep else None,
                             "miss_billing": "cache write (5-minute)", "hit_billing": "cache read",
                             "n_hit": len(hit), "n_miss": len(miss), "hit_usd_median": median(hit),
                             "miss_usd_median": median(miss), "ratio_of_medians": median(miss) / median(hit)}}
    for L in LENGTHS:
        c, u = front[(L, "cached")], front[(L, "uncached")]
        out[f"{L}_uncached_over_cached"] = {"ratio": u["usd_per_query"] / c["usd_per_query"],
                                           "uncached_source": u["source"], "cached_source": c["source"]}
    return out


def doclength_pair(evals, rev):
    p = rev["doclength_pair"]
    return paired_counts(evals, p["long"], p["short"])   # gains/losses of the long document vs the short


def llama70b(evals, rev):
    out = {}
    for k, n in rev["llama70b_runs"].items():
        if n not in evals:
            continue
        rows = [r for r in jsonl(ROOT / evals[n]["output"]) if r.get("family") == "classification"]
        out[k] = {"run": n, "n": len(rows), "correct": int(sum(r.get("norm_em") or 0 for r in rows)),
                  "parseable": sum(1 for r in rows if r.get("parseable"))}
    return out


def worked_laptop(cfg, train, hosted, front):
    """The laptop's fixed and per-query costs term by term (C_fix = C_curate + C_train)."""
    h = hosted["laptop"]; kwh = cfg["electricity_eur_per_kwh"] / 1000
    cur_wh = h["fixed_wh"] - train["watt_hours"]
    c_curate = h["eur_per_hour"] * h["curation_hours"] + cur_wh * kwh
    c_train = h["eur_per_hour"] * h["train_hours"] + train["watt_hours"] * kwh
    t_q_h = h["serving_s_per_query"] / 3600
    c_f = front[("4k", "cached")]["eur_per_query"]
    return {"eur_per_hour": h["eur_per_hour"], "curation_hours": h["curation_hours"], "curation_wh": cur_wh,
            "train_hours": h["train_hours"], "train_wh": train["watt_hours"], "eur_per_kwh": cfg["electricity_eur_per_kwh"],
            "c_curate_eur": c_curate, "c_train_eur": c_train, "c_fix_eur": c_curate + c_train,
            "serve_s_per_query": h["serving_s_per_query"], "serve_hw_eur_per_query": h["eur_per_hour"] * t_q_h,
            "serve_wh_per_query": h["wh_per_query"], "serve_energy_eur_per_query": h["wh_per_query"] * kwh,
            "c_s_eur": h["eur_per_query"], "c_f_4k_cached_eur": c_f,
            "n_star_4k_cached": (c_curate + c_train) / (c_f - h["eur_per_query"])}


def full_test_4k_cached(cfg, evals, hosted, run="sonnet-4k-strict"):
    """The full-test 4k run as a cost alternative: every request read the cached document (no cache
    writes), so its mean cost is an all-hit rate on the full test mix."""
    r = evals[run]; u = r["usage"]; h = hosted["laptop"]
    eur = r["usd_total"] / r["n_scored"] * cfg["usd_to_eur"]
    return {"run": run, "n_scored": r["n_scored"], "cache_creation_input_tokens": u["cache_creation_input_tokens"],
            "cache_read_input_tokens": u["cache_read_input_tokens"], "usd_per_request": r["usd_total"] / r["n_scored"],
            "eur_per_request": eur, "n_star_laptop": nstar(h["c_train_eur"], eur, h["eur_per_query"])}


def study_totals(evals_all, trains_all, sweep, concurrency):
    """Totals by run id. Training: every telemetry line (smoke, diverged and failed runs included).
    Local evaluation: every line (each covers only that invocation's records). API: per run id the
    last completed line (eval_claude's usd_total covers every record in the run's output file,
    resumed ones included); budget-gate aborts cost nothing; plus every cache-sweep request."""
    tr = [t for t in trains_all if t.get("step") == "train" and t.get("watt_hours") is not None]
    train_by = defaultdict(float)
    for t in tr:
        train_by[t["short_name"]] += t["watt_hours"]
    ev_local = [e for e in evals_all if e.get("evaluator") == "eval_local" and e.get("watt_hours") is not None]
    api_last = {}
    for e in evals_all:
        if e.get("evaluator") == "eval_claude" and e.get("usd_total") is not None:
            api_last[e["name"]] = e["usd_total"]
    sweep_usd = sum(r.get("usd") or 0 for r in sweep)
    conc_wh = sum(c.get("watt_hours") or 0 for c in concurrency)
    smoke = sum(v for k, v in train_by.items() if k.startswith("smoke"))
    failed = [t["short_name"] for t in tr if t.get("status") != "ok"]
    return {"training_wh": sum(train_by.values()), "training_wh_smoke": smoke,
            "training_wh_full": sum(train_by.values()) - smoke, "training_runs": len(tr),
            "training_failed_lines": failed, "training_wh_by_run": dict(train_by),
            "local_eval_wh": sum(e["watt_hours"] for e in ev_local), "local_eval_lines": len(ev_local),
            "concurrency_sweep_wh": conc_wh,
            "api_usd_evals": sum(api_last.values()), "api_usd_by_run": api_last, "api_usd_cache_sweep": sweep_usd,
            "api_usd_total": sum(api_last.values()) + sweep_usd,
            "energy_wh_total": sum(train_by.values()) + sum(e["watt_hours"] for e in ev_local) + conc_wh}


def idle_box(cfg, hosted, front, rev):
    """Dedicated box used at a fraction of its ceiling: amortization and power are
    paid for idle time too, so per-query cost scales with 1/utilization."""
    s, h, u = cfg["scenarios"]["box"], hosted["box"], rev["idle_box_utilization"]
    kwh = cfg["electricity_eur_per_kwh"] / 1000
    t_q_h = 1 / s["requests_per_s"] / 3600 / u
    c_s = h["eur_per_hour"] * t_q_h + s["power_w"] * t_q_h * kwh
    # break-even utilization against each frontier cell: c_s(u) = c_f
    full = h["eur_per_hour"] / s["requests_per_s"] / 3600 + s["power_w"] / s["requests_per_s"] / 3600 * kwh
    return {"utilization": u, "eur_per_query": c_s,
            "n_star": {f"{L}_{k}": nstar(h["c_train_eur"], front[(L, k)]["eur_per_query"], c_s)
                       for L in LENGTHS for k in ("cached", "uncached")},
            "breakeven_utilization": {f"{L}_{k}": full / front[(L, k)]["eur_per_query"]
                                      for L in LENGTHS for k in ("cached", "uncached")}}


def tuned_schedule(evals, trains, rev):
    """Per-model schedule search: shared-recipe adapter vs a retuned schedule, same eval."""
    def one(ev, tr):
        e, t = evals[ev], trains[tr]
        c, en = e["metrics"]["classification"], e["metrics"]["entity"]
        return {"eval_run": ev, "train_run": tr, "lora_config": t.get("lora_config", "configs/lora.yaml"),
                "cls_em": c["norm_em"], "cls_em_ci95": c["norm_em_ci95"], "cls_raw_em": c["strict_em"], "mean_output_tokens": c["mean_output_tokens"],
                "entity_f1": en["entity_f1"], "no_parse": c["no_parseable_share"],
                "ttft_p50_s": e["latency"]["ttft_s"]["p50"], "best_val_loss": t["best_val_loss"],
                "best_update": t["best_iter"], "wall_s": t["wall_s"], "watt_hours": t["watt_hours"]}
    out = []
    for r in rev.get("tuned_schedule", []):
        if r["tuned_eval"] not in evals or r["tuned_train"] not in trains:
            continue
        s, t = one(r["shared_eval"], r["shared_train"]), one(r["tuned_eval"], r["tuned_train"])
        out.append({"model": r["model"], "shared": s, "tuned": t, "cls_em_diff": t["cls_em"] - s["cls_em"]})
    return out


def drift_same_ids(evals, cfg, rev):
    """Before-swap accuracy on the 225 post-swap record ids, from runs made before the
    swap with the original labels: the two 4k subsample reps (frontier) and the
    adapter's full-test run (adapter)."""
    reps = [evals[n] for n in cfg["frontier"]["lengths"]["4k"]["cached"] if n in evals]
    ad = evals[rev["paired_adapter_run"]]
    out = {}
    for mpath in sorted((ROOT / "data" / "drift").glob("manifest_k*.json"), key=lambda p: int(p.stem[10:])):
        m = json.loads(mpath.read_text())
        post_ids = {r["id"] for r in jsonl(ROOT / m["post"]) if r.get("family") == "classification"}
        sw = set(m["swapped_ids"])
        v = {}
        for arm, runs in (("sonnet", reps), ("adapter", [ad])):
            per = []
            for r in runs:
                rows = rows_of(r)
                ids = [i for i in post_ids if i in rows]
                per.append({"run": r["name"], "n": len(ids), "acc": sum(rows[i]["norm_em"] for i in ids) / len(ids),
                            "acc_swapped": sum(rows[i]["norm_em"] for i in ids if i in sw) / max(1, len([i for i in ids if i in sw])),
                            "acc_unswapped": sum(rows[i]["norm_em"] for i in ids if i not in sw) / max(1, len([i for i in ids if i not in sw]))})
            k = sum(p["acc"] * p["n"] for p in per); n = sum(p["n"] for p in per)
            v[arm] = {"runs": per, "acc_mean": sum(p["acc"] for p in per) / len(per),
                      "acc_swapped_mean": sum(p["acc_swapped"] for p in per) / len(per),
                      "acc_unswapped_mean": sum(p["acc_unswapped"] for p in per) / len(per),
                      "n": per[0]["n"], "ci95_first_run": wilson(round(per[0]["acc"] * per[0]["n"]), per[0]["n"])}
        out[m["k"]] = v
    return out


# --- figures ----------------------------------------------------------------

def fig_crossover(front, hosted, ns, path):
    keys = list(hosted)
    fig, axes = plt.subplots(1, len(keys), figsize=(7.0, 3.1), sharey=True)
    N = np.logspace(0, 9, 200)
    for ax, k in zip(axes, keys):
        h = hosted[k]
        for L in LENGTHS:
            for kind, ls in (("cached", "-"), ("uncached", "--")):
                ax.plot(N, N * front[(L, kind)]["eur_per_query"], ls, color=LEN_COLOR[L], lw=1.2,
                        label=f"{L} {kind}")
        ax.plot(N, h["c_train_eur"] + N * h["eur_per_query"], color=SCEN_COLOR[k], lw=2.2,
                label="self-hosted")
        for L in LENGTHS:
            for kind in ("cached", "uncached"):
                n = ns[k][L][kind]
                if n is not None:
                    ax.plot(n, h["c_train_eur"] + n * h["eur_per_query"], "o", ms=5, mfc=LEN_COLOR[L],
                            mec="white", mew=1.0, zorder=5)
        ax.set_xscale("log"); ax.set_yscale("log")
        ax.set_xlim(1, 1e9); ax.set_ylim(1e-3, 1e6)
        ax.set_title(h["label"], color=INK, fontsize=8)
        ax.set_xlabel("queries")
    axes[0].set_ylabel("cumulative cost (EUR)")
    handles, labels = axes[0].get_legend_handles_labels()
    handles = handles[:8] + [plt.Line2D([], [], color=INK2, lw=2.2),
                             plt.Line2D([], [], ls="", marker="o", mfc=INK2, mec="white", ms=5)]
    labels = [f"frontier {l}" for l in labels[:8]] + ["self-hosted (panel colour)", "N* (break-even)"]
    fig.legend(handles, labels, loc="lower center", ncol=4, fontsize=7, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(rect=(0, 0.2, 1, 1))
    fig.savefig(path)
    plt.close(fig)


def fig_cache(curve, warm, cold, path):
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.0, 2.6), gridspec_kw={"width_ratios": [2.2, 1]})
    g = [c["planned_gap_min"] for c in curve]
    p = [c["hit_rate"] for c in curve]
    lo = [max(0.0, c["hit_rate"] - c["ci95"][0]) for c in curve]
    hi = [max(0.0, c["ci95"][1] - c["hit_rate"]) for c in curve]
    a.axvline(5, color=INK2, lw=1, ls=":")
    a.text(5.1, 0.5, "5-min TTL", color=INK2, fontsize=7, rotation=90, va="center")
    a.errorbar(g, p, yerr=[lo, hi], fmt="o", color=SERIES[0], ms=5, capsize=0, elinewidth=1.5)
    for c in curve:
        a.annotate(f"n={c['n']}", (c["planned_gap_min"], c["ci95"][0]), textcoords="offset points",
                   xytext=(0, -9), ha="center", fontsize=6, color=INK2)
    a.set_xscale("log")
    a.set_xticks(g); a.set_xticklabels([str(x) for x in g]); a.minorticks_off()
    a.set_ylim(-0.12, 1.05)
    a.set_xlabel("planned gap since previous probe (minutes)")
    a.set_ylabel("cache hit rate, first request")
    rng = np.random.default_rng(0)
    for i, (vals, name, col) in enumerate(((warm, "warm (hit)", SERIES[0]), (cold, "cold (miss)", SERIES[1]))):
        x = i + rng.uniform(-0.18, 0.18, len(vals))
        b.plot(x, vals, "o", ms=3, color=col, alpha=0.45, mec="none")
        if vals:
            q1, q3 = np.percentile(vals, [25, 75])
            b.plot([i - 0.28, i + 0.28], [median(vals)] * 2, color=INK, lw=2)
            b.plot([i, i], [q1, q3], color=INK, lw=1)
    b.set_xticks([0, 1]); b.set_xticklabels([f"warm\nn={len(warm)}", f"cold\nn={len(cold)}"])
    b.set_xlim(-0.6, 1.6)
    b.set_ylabel("TTFT, first request (s)")
    b.grid(axis="x", visible=False)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def fig_fidelity(rows, path):
    """One block per model (bold heading), one row per arm; the row label names the arm, so
    colour (by arm group) is redundant encoding and no legend repeats the labels."""
    ypos, labels, heads, y = [], [], [], 0.0
    for r in rows:
        if not heads or heads[-1][1] != r["model"]:
            y -= 0.6 if heads else 0.0
            heads.append((y, r["model"])); y -= 1.0
        ypos.append(y); labels.append(r["arm"]); y -= 1.0
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 0.27 * (len(rows) + 1.6 * len(heads)) + 0.6), sharey=True)
    lo = min(0.4, math.floor(10 * min(r[k + "_ci"][0] for r in rows for k in ("cls", "ent"))) / 10)
    for ax, key, title in ((axes[0], "cls", "classification, normalized EM"), (axes[1], "ent", "entity F1")):
        for yi, r in zip(ypos, rows):
            v, (l, h) = r[key], r[key + "_ci"]
            ax.plot([l, h], [yi, yi], color=GROUP_COLOR[r["group"]], lw=2, solid_capstyle="round")
            ax.plot(v, yi, "o", ms=6, color=GROUP_COLOR[r["group"]], mec="white", mew=1)
        ax.set_title(title, color=INK, fontsize=8)
        ax.set_xlim(lo, 1.0)
        ax.grid(axis="y", visible=False)
    ticks = ypos + [h[0] for h in heads]
    texts = labels + [h[1] for h in heads]
    axes[0].set_yticks(ticks); axes[0].set_yticklabels(texts)
    for t, txt in zip(axes[0].get_yticklabels(), texts):
        if txt in {h[1] for h in heads}:
            t.set_fontweight("bold"); t.set_color(INK)
    for ax in axes:
        ax.tick_params(axis="y", length=0)
    axes[0].set_ylim(min(ypos) - 0.7, 0.7)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


# --- main -------------------------------------------------------------------

def main() -> int:
    cfg = yaml.safe_load(open(ROOT / "configs" / "scenarios.yaml"))
    pricing = yaml.safe_load(open(ROOT / "configs" / "pricing.yaml"))
    evals = last_ok(jsonl(ROOT / "telemetry" / "eval.jsonl"))
    trains = {r["short_name"]: r for r in jsonl(ROOT / "telemetry" / "training.jsonl")
              if r.get("step") == "train" and r.get("status") == "ok"}
    train = trains[cfg["adapter"]["train_run"]]
    adapter_eval = evals[cfg["adapter"]["eval_run"]]
    FIG.mkdir(parents=True, exist_ok=True)

    # (1) costs and N*
    front, deriv_check = frontier_costs(cfg, evals, pricing)
    hosted = self_hosted(cfg, train, adapter_eval)
    ns = {k: {L: {kind: nstar(h["c_train_eur"], front[(L, kind)]["eur_per_query"], h["eur_per_query"])
                  for kind in ("cached", "uncached")} for L in LENGTHS} for k, h in hosted.items()}
    fig_crossover(front, hosted, ns, FIG / "crossover.pdf")

    # (3) cache curve: first request of each probe
    sweep = [r for r in jsonl(ROOT / "telemetry" / "cache_sweep.jsonl") if r.get("kind") == "record"]
    excl = set(cfg["cache_sweep"]["exclude_probes"])
    first = [r for r in sweep if r["position"] == 1 and r.get("measured_gap_s") is not None
             and not r.get("error") and r["probe_id"] not in excl]
    by_gap = defaultdict(list)
    for r in first:
        by_gap[int(r["planned_gap_min"]) if float(r["planned_gap_min"]).is_integer() else r["planned_gap_min"]].append(r)
    curve = []
    for g in sorted(by_gap):
        rs = by_gap[g]
        k = sum(r["cache_read_input_tokens"] > 0 for r in rs)
        curve.append({"planned_gap_min": g, "n": len(rs), "hits": k, "hit_rate": k / len(rs),
                      "ci95": wilson(k, len(rs)),
                      "measured_gap_s_median": median(r["measured_gap_s"] for r in rs),
                      "ttft_s_median": median(r["ttft_s"] for r in rs)})
    warm = [r["ttft_s"] for r in first if r["cache_read_input_tokens"] > 0]
    cold = [r["ttft_s"] for r in first if r["cache_read_input_tokens"] == 0]
    fig_cache(curve, warm, cold, FIG / "cache_curve.pdf")

    # (4) fidelity
    rows = []
    for f in cfg["fidelity"]:
        r = evals.get(f["run"])
        if not r:
            continue
        c, e = r["metrics"]["classification"], r["metrics"]["entity"]
        rows.append({**f, "cls": c["norm_em"], "cls_ci": c["norm_em_ci95"], "ent": e["entity_f1"],
                     "ent_ci": e["entity_f1_ci95"], "no_parse": c["no_parseable_share"],
                     "n_cls": c["n"], "n_ent": e["n"], "ttft_p50_s": r["latency"]["ttft_s"]["p50"],
                     "wh": r.get("watt_hours")})
    fig_fidelity(rows, FIG / "fidelity.pdf")

    # (5) label drift
    drift = drift_results(evals, front, hosted, cfg["usd_to_eur"])

    # (6) reviewer revision
    rev = cfg["revision"]
    primary_em = evals[rev["primary_frontier_run"]]["metrics"]["classification"]["norm_em"]
    pair = paired(evals, rev)
    lad = ladder(evals, rev)
    nodoc = nodoc_arm(evals, rev, cfg, hosted, primary_em)
    idle = idle_box(cfg, hosted, front, rev)
    tuned = tuned_schedule(evals, trains, rev)
    rules = frontier_arm(evals, rev["rules_run"], cfg, hosted, primary_em)
    rules_pairs = {"vs_4k": paired_counts(evals, rev["rules_run"], rev["primary_frontier_run"]),
                   "vs_nodoc": paired_counts(evals, rev["rules_run"], rev["nodoc_run"])}
    ratios = cost_ratios([r for r in sweep if r.get("kind") == "record"], front)
    dl_pair = doclength_pair(evals, rev)
    l70 = llama70b(evals, rev)
    worked = worked_laptop(cfg, train, hosted, front)
    full4k = full_test_4k_cached(cfg, evals, hosted)
    m = rev["fixed_cost_multiplier"]
    sens = {"multiplier": m, "n_star_laptop_4k_cached": worked["n_star_4k_cached"],
            "n_star_laptop_4k_cached_scaled": m * worked["n_star_4k_cached"],
            "extra_setup_eur": rev["extra_setup_eur"],
            "extra_queries_per_extra_setup": rev["extra_setup_eur"] / (worked["c_f_4k_cached_eur"] - worked["c_s_eur"])}
    totals = study_totals(jsonl(ROOT / "telemetry" / "eval.jsonl"), jsonl(ROOT / "telemetry" / "training.jsonl"),
                          [r for r in sweep if r.get("kind") == "record"], jsonl(ROOT / "telemetry" / "concurrency.jsonl"))
    drift["before_swap_same_ids"] = drift_same_ids(evals, cfg, rev)
    pilot = {k: {"run": evals[n]["name"], "n": evals[n]["metrics"]["classification"]["n"],
                 "correct": round(evals[n]["metrics"]["classification"]["norm_em"] * evals[n]["metrics"]["classification"]["n"]),
                 "norm_em": evals[n]["metrics"]["classification"]["norm_em"]}
             for k, n in rev["prompt_pilot"].items() if n in evals}
    rep_usd = [{"run": r["name"], "usd_per_request": r["usd_total"] / r["n_scored"]}
               for r in (evals[n] for n in cfg["frontier"]["lengths"]["4k"]["cached"] if n in evals)]

    # numbers.json
    commit = subprocess.run(["git", "rev-parse", "--short", "HEAD"], capture_output=True, text=True,
                            cwd=ROOT).stdout.strip()
    claude = next((r for r in rows if r["group"] == "frontier"), None)
    adapter = next((r for r in rows if r["run"] == cfg["adapter"]["eval_run"]), None)
    reps = [evals[n] for n in cfg["frontier"]["lengths"]["4k"]["cached"] if n in evals]
    numbers = {
        "generated": datetime.now(timezone.utc).isoformat(), "git_commit": commit,
        "assumptions": {k: cfg[k] for k in ("currency", "usd_to_eur", "electricity_eur_per_kwh",
                                            "amortization_hours", "curation_hours")},
        "throughput": {k: {"requests_per_s": h["requests_per_s"], "source": h["throughput_source"],
                           "note": h["throughput_note"]} for k, h in hosted.items()},
        "throughput_measured": [k for k, h in hosted.items() if h["throughput_source"] == "measured"],
        "throughput_assumed": [k for k, h in hosted.items() if h["throughput_source"] == "assumed"],
        "laptop_queries_per_day_at_ceiling": hosted["laptop"]["queries_per_day_at_ceiling"],
        "adapter_training": {"run": train["short_name"], "hours": train["wall_s"] / 3600,
                             "watt_hours": train["watt_hours"], "mean_w": train["watt_hours"] / (train["wall_s"] / 3600),
                             "best_val_loss": train.get("best_val_loss"), "optimizer_updates": train.get("optimizer_updates")},
        "adapter_serving_wh_per_query": adapter_eval["watt_hours"] / adapter_eval["n_scored"],
        "self_hosted": hosted,
        "frontier": {f"{L}_{kind}": v for (L, kind), v in front.items()},
        "frontier_uncached_derivation_check": deriv_check,
        "n_star": ns,
        "cache_curve": curve,
        "cache_first_request_ttft": {"warm_n": len(warm), "cold_n": len(cold),
                                     "warm_median_s": median(warm) if warm else None,
                                     "cold_median_s": median(cold) if cold else None},
        "cache_sweep_records": len(sweep), "cache_sweep_usd": sum(r.get("usd") or 0 for r in sweep),
        "fidelity": rows,
        "drift": drift,
        "primary_frontier_run": rev["primary_frontier_run"],
        "primary_frontier_cls_em": primary_em,
        "nodoc": nodoc,
        "paired_adapter_vs_primary": pair,
        "format_ladder": lad,
        "idle_box": idle,
        "prompt_pilot": pilot,
        "tuned_schedule": tuned,
        "rules_only": rules,
        "rules_only_paired": rules_pairs,
        "cost_ratios": ratios,
        "doclength_pair_4k_vs_64k": dl_pair,
        "llama70b": l70,
        "worked_laptop": worked,
        "full_test_4k_cached": full4k,
        "fixed_cost_sensitivity": sens,
        "study_totals": totals,
        "frontier_4k_cached_replicates": rep_usd,
        "adapter_minus_claude_cls_em": (adapter["cls"] - claude["cls"]) if adapter and claude else None,
        "claude_4k_rep_diff_cls_em": (reps[1]["metrics"]["classification"]["norm_em"]
                                      - reps[0]["metrics"]["classification"]["norm_em"]) if len(reps) == 2 else None,
    }
    (ROOT / "paper" / "numbers.json").write_text(json.dumps(numbers, indent=2, default=float) + "\n")

    # N* table
    def fmt(n):
        return "never" if n is None else f"{n:,.0f}"
    lines = ["| Document | Frontier mode | EUR/query (frontier) | " + " | ".join(
        f"N* {h['label']}" for h in hosted.values()) + " |",
        "|---|---|---|" + "---|" * len(hosted)]
    for L in LENGTHS:
        for kind in ("cached", "uncached"):
            f = front[(L, kind)]
            tag = "" if f["source"] == "measured" else " (derived)"
            lines.append(f"| {L} ({f['refdoc_tokens']:,} tok) | {kind}{tag} | {f['eur_per_query']:.5f} | "
                         + " | ".join(fmt(ns[k][L][kind]) for k in hosted) + " |")
    lines += ["", "| Scenario | Throughput (req/s) | Source | EUR/query self-hosted | C_train (EUR) |",
              "|---|---|---|---|---|"]
    lines += [f"| {h['label']} | {h['requests_per_s']:g} | {h['throughput_source']} | {h['eur_per_query']:.6f} | "
              f"{h['c_train_eur']:.2f} |" for h in hosted.values()]
    lap = hosted["laptop"]
    lines += ["", "| Scenario | Ceiling (req/s) | Queries per day at ceiling (24 h) |", "|---|---|---|",
              f"| {lap['label']} | {lap['requests_per_s']:g} ({lap['throughput_source']}) | "
              f"{lap['queries_per_day_at_ceiling']:,.0f} |"]
    table = "\n".join(lines)
    (ROOT / "paper" / "nstar.md").write_text(table + "\n")
    print(table)
    print("\nCache curve (first request of each probe):")
    print("| Gap (min) | n | Hits | Hit rate (95% CI) | Median measured gap (s) | Median TTFT (s) |")
    print("|---|---|---|---|---|---|")
    for c in curve:
        print(f"| {c['planned_gap_min']} | {c['n']} | {c['hits']} | {c['hit_rate']:.2f} "
              f"({c['ci95'][0]:.2f}-{c['ci95'][1]:.2f}) | {c['measured_gap_s_median']:.0f} | {c['ttft_s_median']:.2f} |")
    t = numbers["cache_first_request_ttft"]
    print(f"\nFirst-request TTFT: warm median {t['warm_median_s']:.3f} s (n={t['warm_n']}), "
          f"cold median {t['cold_median_s']:.3f} s (n={t['cold_n']})")
    if drift["variants"]:
        dl = ["| k | Arm | Pre-swap acc (95% CI) | Post-swap acc, all | Post, swapped records | Post, unswapped | "
              "Swapped answered with old label |", "|---|---|---|---|---|---|---|"]
        for v in drift["variants"]:
            for arm, a in v["arms"].items():
                f = lambda x: f"{x['acc']:.3f} ({x['ci95'][0]:.3f}-{x['ci95'][1]:.3f}), n={x['n']}"
                dl.append(f"| {v['k']} | {arm} | {f(a['pre'])} | {f(a['post_all'])} | {f(a['post_swapped'])} | "
                          f"{f(a['post_unswapped'])} | {a['post_swapped_answered_old_label']:.3f} |")
        dl += ["", f"Frontier document update per drift event: EUR {drift['frontier_update_eur']:.5f}", "",
               "| Scenario | C_retrain (EUR) | D* 4k cached | D* 4k uncached | D* 16k cached | D* 32k cached | D* 64k cached |",
               "|---|---|---|---|---|---|---|"]
        for key, h in hosted.items():
            b = drift["break_even_retrain_interval"][key]
            dl.append(f"| {h['label']} | {drift['retraining'][key]['c_retrain_eur']:.2f} | "
                      + " | ".join(fmt(b[c]) for c in ("4k_cached", "4k_uncached", "16k_cached", "32k_cached", "64k_cached")) + " |")
        (ROOT / "paper" / "drift.md").write_text("\n".join(dl) + "\n")
        print("\n" + "\n".join(dl))
    print("Uncached derivation check:", {L: f"{v['rel_error']:+.1%}" for L, v in deriv_check.items()})
    print("\nREVISION")
    print("nodoc:", json.dumps(nodoc, default=float))
    print("paired:", json.dumps(pair, default=float))
    for row in lad:
        print("ladder", row["model"], {a: (row[a]["raw_em"], row[a]["norm_em"], row[a]["extractor_em"])
                                     for a in ("base", "doc", "adapter") if a in row})
    print("idle box:", json.dumps(idle, default=float))
    print("drift before, same ids:", json.dumps(drift["before_swap_same_ids"], default=float))
    print("pilot:", pilot, "4k reps:", rep_usd)
    print("tuned schedule:", json.dumps(tuned, default=float))
    print("rules only:", json.dumps(rules, default=float))
    print("rules paired:", json.dumps(rules_pairs, default=float))
    print("cost ratios:", json.dumps(ratios, default=float))
    print("4k vs 64k:", dl_pair, "70B:", l70)
    print("worked laptop:", json.dumps(worked, default=float))
    print("sensitivity:", json.dumps(sens, default=float))
    print("totals:", json.dumps({k: v for k, v in totals.items() if not isinstance(v, dict)}, default=float))

    with open(ROOT / "telemetry" / "analysis.jsonl", "a") as f:
        f.write(json.dumps({"ts": numbers["generated"], "step": "analyze", "git_commit": commit,
                            "outputs": ["paper/numbers.json", "paper/nstar.md", "paper/drift.md", "paper/figures/crossover.pdf",
                                        "paper/figures/cache_curve.pdf", "paper/figures/fidelity.pdf"],
                            "fidelity_rows": [r["run"] for r in rows], "cache_probes": len(first)}) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
