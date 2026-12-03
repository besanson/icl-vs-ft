# ICL vs Fine-Tuning TCO Testbed

Code for the paper **Where Self-Hosted Fine-Tuning Overtakes Frontier In-Context Learning**, Gaston Besanson (Universidad Torcuato Di Tella), December 2026. arXiv: [2612.03778](https://arxiv.org/abs/2612.03778).

## Citation

```bibtex
@misc{besanson2026selfhosted,
  title         = {Where Self-Hosted Fine-Tuning Overtakes Frontier In-Context Learning},
  author        = {Besanson, Gaston},
  year          = {2026},
  month         = dec,
  eprint        = {2612.03778},
  archivePrefix = {arXiv},
  url           = {https://arxiv.org/abs/2612.03778}
}
```

`data/rejected.jsonl` is not tracked in git: regenerate it (with `data/clean.jsonl` and the train/valid/test splits) from `data/raw_full.jsonl` (the full `scripts/curate.py` output; `data/raw.jsonl` is a 200-record sample) with `python gates/dq_gate.py --input data/raw_full.jsonl` (the gate defaults to `data/raw.jsonl`).

Test data: `data/test.jsonl.gz` (gzip of `data/test.jsonl`, ids in `data/test_ids.json`) and `data/test_sub.jsonl` are committed with SHA-256 checksums in `data/SHA256SUMS`. `scripts/regenerate_test.sh` regenerates them from Open-Orca/OpenOrca (revision pinned in `scripts/curate.py`, seed 42) and checks the checksums; `scripts/rescore.py` recomputes every run's accuracy from the stored predictions in `telemetry/eval/` without model or API access.
