#!/usr/bin/env python3
"""Budget gate for any workflow that calls a paid API (CLAUDE.md rule 2).

Run it before the first paid request with the run's estimated cost:

    python gates/budget_gate.py --estimate-usd 3.21 --run eval_claude:sonnet-4k

The ceiling is $MAX_USD_PER_RUN (default 25). Prints one JSON decision line.
Exit 0 = allow, 1 = block (estimate over the ceiling), 2 = bad input.
"""

import argparse
import json
import math
import os
import sys

DEFAULT_MAX_USD = 25.0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--estimate-usd", type=float, required=True, help="estimated cost of the whole run")
    ap.add_argument("--run", default="", help="label for the log line")
    args = ap.parse_args()

    raw = os.environ.get("MAX_USD_PER_RUN", "")
    try:
        ceiling = float(raw) if raw.strip() else DEFAULT_MAX_USD
    except ValueError:
        print(json.dumps({"gate": "budget", "decision": "error", "reason": f"MAX_USD_PER_RUN={raw!r} is not a number"}))
        return 2
    est = args.estimate_usd
    if not math.isfinite(est) or est < 0 or not math.isfinite(ceiling) or ceiling < 0:
        print(json.dumps({"gate": "budget", "decision": "error", "reason": "estimate and ceiling must be finite and >= 0"}))
        return 2

    allow = est <= ceiling
    print(json.dumps({
        "gate": "budget",
        "run": args.run,
        "decision": "allow" if allow else "block",
        "estimate_usd": round(est, 4),
        "max_usd_per_run": ceiling,
        "ceiling_source": "MAX_USD_PER_RUN" if raw.strip() else "default",
    }))
    return 0 if allow else 1


if __name__ == "__main__":
    sys.exit(main())
