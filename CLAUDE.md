# CLAUDE.md

## Rules

1. Never commit secrets or API keys.
2. Every workflow that calls a paid API must run `gates/budget_gate.py` as its first step.
3. Every run appends one JSONL line to `telemetry/`.
