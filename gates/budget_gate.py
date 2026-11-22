#!/usr/bin/env python3
"""Budget gate for any workflow that calls a paid API (CLAUDE.md rule 2).

Run it before the first paid request. Two ways to give it the cost:

  1. A ready estimate (any caller):
       python gates/budget_gate.py --estimate-usd 3.21 --run cache_sweep:x

  2. Token counts, priced here from configs/pricing.yaml (scripts/eval_claude.py):
       python gates/budget_gate.py --run eval_claude:sonnet-32k-sub \
           --model claude-sonnet-5-5 --requests 225 --prefix-tokens 46211 --cached \
           --other-input-tokens 81000 --max-output-tokens 128 --concurrency 1

     --prefix-tokens is the shared, cacheable prefix (the reference document),
     sent on every request; --other-input-tokens is the sum over all requests
     of the rest of the input. With --cached the prefix is priced at the
     documented 5-minute TTL: the first `concurrency` requests write it
     (cache_write_5m; parallel first requests can all miss) and every later
     request reads it (cache_read). That holds while consecutive requests are
     less than 5 minutes apart, which a sequential eval at ~1-5 s per request
     satisfies; a run that pauses longer than that pays extra writes.
     Without --cached the prefix is priced as plain input.

     The line also carries estimate_usd_all_writes: the previous rule, every
     cached request priced as a cache write (all input at
     max(input, cache_write_5m)). It is logged for comparison only; the
     decision uses estimate_usd.

The ceiling is $MAX_USD_PER_RUN (default 25). Prints one JSON decision line.
Exit 0 = allow, 1 = block (estimate over the ceiling), 2 = bad input.
"""

import argparse
import json
import math
import os
import sys
from pathlib import Path

DEFAULT_MAX_USD = 25.0
PRICING = Path(__file__).resolve().parent.parent / "configs" / "pricing.yaml"


def priced_estimate(args) -> dict:
    import yaml
    pricing = yaml.safe_load(Path(args.pricing).read_text())
    p = pricing["models"].get(args.model)
    if p is None:
        raise ValueError(f"no pricing for {args.model} in {args.pricing}")
    n, prefix, other = args.requests, args.prefix_tokens, args.other_input_tokens
    out = n * args.max_output_tokens * p["output"]
    if args.cached and prefix > 0 and n > 0:
        writes = min(max(args.concurrency, 1), n)
        reads = n - writes
        prefix_usd = writes * prefix * p["cache_write_5m"] + reads * prefix * p["cache_read"]
        old_in_rate = max(p["input"], p["cache_write_5m"])
        old = ((n * prefix + other) * old_in_rate + out) / 1e6
        method = "cache_5m: first write, rest read"
    else:
        writes, reads = 0, 0
        prefix_usd = n * prefix * p["input"]
        old = ((n * prefix + other) * p["input"] + out) / 1e6
        method = "uncached"
    new = (prefix_usd + other * p["input"] + out) / 1e6
    return {"estimate_usd": new, "estimate_usd_all_writes": old, "estimate_method": method,
            "estimate_inputs": {"model": args.model, "requests": n, "prefix_tokens": prefix,
                                "other_input_tokens": other, "max_output_tokens": args.max_output_tokens,
                                "cached": args.cached, "concurrency": args.concurrency,
                                "cache_writes": writes, "cache_reads": reads,
                                "pricing_as_of": pricing.get("as_of")}}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--estimate-usd", type=float, help="estimated cost of the whole run")
    ap.add_argument("--run", default="", help="label for the log line")
    ap.add_argument("--model", help="price token counts for this model (configs/pricing.yaml)")
    ap.add_argument("--pricing", default=str(PRICING))
    ap.add_argument("--requests", type=int, default=0)
    ap.add_argument("--prefix-tokens", type=int, default=0)
    ap.add_argument("--other-input-tokens", type=float, default=0)
    ap.add_argument("--max-output-tokens", type=int, default=0)
    ap.add_argument("--cached", action="store_true")
    ap.add_argument("--concurrency", type=int, default=1)
    args = ap.parse_args()

    def err(reason):
        print(json.dumps({"gate": "budget", "run": args.run, "decision": "error", "reason": reason}))
        return 2

    if (args.estimate_usd is None) == (args.model is None):
        return err("give exactly one of --estimate-usd or --model (with token counts)")
    raw = os.environ.get("MAX_USD_PER_RUN", "")
    try:
        ceiling = float(raw) if raw.strip() else DEFAULT_MAX_USD
    except ValueError:
        return err(f"MAX_USD_PER_RUN={raw!r} is not a number")

    extra = {}
    if args.model is not None:
        if min(args.requests, args.prefix_tokens, args.max_output_tokens, args.concurrency) < 0 or args.other_input_tokens < 0:
            return err("token counts must be >= 0")
        try:
            extra = priced_estimate(args)
        except (ValueError, KeyError, OSError) as e:
            return err(str(e))
        est = extra.pop("estimate_usd")
    else:
        est = args.estimate_usd
    if not math.isfinite(est) or est < 0 or not math.isfinite(ceiling) or ceiling < 0:
        return err("estimate and ceiling must be finite and >= 0")

    allow = est <= ceiling
    rec = {
        "gate": "budget",
        "run": args.run,
        "decision": "allow" if allow else "block",
        "estimate_usd": round(est, 4),
        "max_usd_per_run": ceiling,
        "ceiling_source": "MAX_USD_PER_RUN" if raw.strip() else "default",
    }
    if extra:
        extra["estimate_usd_all_writes"] = round(extra["estimate_usd_all_writes"], 4)
        rec.update(extra)
    print(json.dumps(rec))
    return 0 if allow else 1


if __name__ == "__main__":
    sys.exit(main())
