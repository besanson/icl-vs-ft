#!/usr/bin/env python3
"""Convert a run's best checkpoint into a loadable adapter directory.

  .venv/bin/python scripts/best_to_dir.py <short-name>

For runs trained before scripts/train.sh wrote adapters/<name>/best/ itself:
takes the run's best_checkpoint from its telemetry/training.jsonl line and
writes adapters/<name>/best/{adapters.safetensors,adapter_config.json}.
Read-only on everything else (best.safetensors and checkpoints are left)."""

import hashlib
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    name = sys.argv[1]
    lines = [json.loads(l) for l in open(ROOT / "telemetry" / "training.jsonl") if l.strip()]
    runs = [r for r in lines if r.get("short_name") == name]
    if not runs:
        sys.exit(f"no telemetry/training.jsonl line for {name}")
    run = runs[-1]
    if run.get("status") != "ok" or not run.get("best_checkpoint"):
        sys.exit(f"{name}: status={run.get('status')} best_checkpoint={run.get('best_checkpoint')}; nothing to convert")
    adapter_dir = ROOT / run["adapter_path"]
    src = ROOT / run["best_checkpoint"]
    cfg = adapter_dir / "adapter_config.json"
    best = adapter_dir / "best"
    best.mkdir(exist_ok=True)
    shutil.copyfile(src, best / "adapters.safetensors")
    shutil.copyfile(cfg, best / "adapter_config.json")
    legacy = adapter_dir / "best.safetensors"
    same = sha(src) == sha(best / "adapters.safetensors")
    print(json.dumps({
        "name": name, "best_iter": run.get("best_iter"), "best_val_loss": run.get("best_val_loss"),
        "source": run["best_checkpoint"], "best_dir": str(best.relative_to(ROOT)),
        "copy_matches_source": same,
        "matches_legacy_best_safetensors": (sha(legacy) == sha(src)) if legacy.exists() else None,
    }))
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
