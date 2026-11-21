# CLAUDE.md

## Rules

1. Never commit secrets or API keys.
2. Every workflow that calls a paid API must run `gates/budget_gate.py` as its first step.
3. Every run appends one JSONL line to `telemetry/`.
4. Keep files over 1 MB out of git. Raw powermetrics logs in `telemetry/energy/` grow about 0.5 MB per hour of training: keep them on disk and add them to `.gitignore`. Before committing, check with `find . -size +1M -not -path './.venv/*' -not -path './.git/*' -not -path './adapters/*'`.
