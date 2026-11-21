"""Run `mlx_lm.lora` unchanged, but also record its metrics as JSONL.

mlx-lm >= 0.32 renders training progress with a rich console UI that no
longer prints peak memory, and `lora.run()` ignores any callback passed to it
(it rebuilds one from --report-to). So we patch `get_reporting_callbacks` to
chain in a callback that appends every train/val report to $MLX_METRICS_FILE,
then hand off to the stock `mlx_lm.lora.main()` with the original argv.

It also replaces mlx-lm's loss function with a copy that fixes an
off-by-one (see `fixed_loss` below). The installed mlx-lm is not modified.

Usage: python scripts/mlx_lora_logged.py <any mlx_lm.lora args>
"""

import json
import os
import sys
import time

import mlx.core as mx
import mlx.nn as nn
import mlx_lm
import mlx_lm.lora as lora
import mlx_lm.tuner.trainer as trainer
from mlx_lm.tuner.callbacks import TrainingCallback

METRICS_FILE = os.environ.get("MLX_METRICS_FILE")

# --- loss off-by-one fix ---------------------------------------------------
# Bug in mlx-lm 0.32.2, mlx_lm/tuner/trainer.py, default_loss():
#
#     steps = mx.arange(1, targets.shape[1] + 1)
#     mask = mx.logical_and(steps >= lengths[:, 0:1], steps <= lengths[:, 1:])
#
# targets[:, j] is token j+1 of the sequence, and steps[j] == j+1, so the mask
# keeps target token indices offset..length INCLUSIVE. A sequence of `length`
# tokens has indices 0..length-1, so index `length` is always the first
# padding token (iterate_batches pads with 0, which is "!" for Llama 3).
# Every example is therefore also scored on predicting "!" after <|eot_id|>.
# With --mask-prompt and 2-3 token answers that pad token is 25-33% of the
# scored tokens: it inflated the starting val loss to ~16 and spent training
# signal teaching the model to emit "!" after end-of-turn. Fix: `<` instead
# of `<=`, so the last scored target is the final real token (<|eot_id|>).
#
# train() and evaluate() bind default_loss as a default argument at
# definition time and lora.py never passes loss=, so reassigning
# trainer.default_loss would do nothing; we swap the bound defaults instead.
PATCHED_MLX_LM_VERSION = "0.32.2"


def fixed_loss(model, batch, lengths):
    inputs = batch[:, :-1]
    targets = batch[:, 1:]

    logits = model(inputs)

    steps = mx.arange(1, targets.shape[1] + 1)
    mask = mx.logical_and(steps >= lengths[:, 0:1], steps < lengths[:, 1:])

    ce = nn.losses.cross_entropy(logits, targets) * mask
    ntoks = mask.sum()
    ce = ce.astype(mx.float32).sum() / ntoks

    return ce, ntoks


def _install_loss_fix():
    if mlx_lm.__version__ != PATCHED_MLX_LM_VERSION:
        sys.exit(
            f"mlx_lora_logged.py: loss fix was written against mlx-lm "
            f"{PATCHED_MLX_LM_VERSION}, found {mlx_lm.__version__}. Re-check "
            f"trainer.default_loss and update the patch before training."
        )
    swapped = 0
    for fn in (trainer.train, trainer.evaluate):
        defaults = fn.__defaults__ or ()
        if any(d is trainer.default_loss for d in defaults):
            fn.__defaults__ = tuple(
                fixed_loss if d is trainer.default_loss else d for d in defaults
            )
            swapped += 1
    if swapped != 2:
        sys.exit("mlx_lora_logged.py: could not install loss fix "
                 f"(patched {swapped}/2 of train, evaluate)")
    trainer.default_loss = fixed_loss


_install_loss_fix()


class JsonlCallback(TrainingCallback):
    def __init__(self, path, wrapped=None):
        self.path = path
        self.wrapped = wrapped

    def _write(self, kind, info):
        with open(self.path, "a") as f:
            f.write(json.dumps({"kind": kind, "t": time.time(), **info}) + "\n")

    def on_train_loss_report(self, train_info):
        self._write("train", train_info)
        if self.wrapped:
            self.wrapped.on_train_loss_report(train_info)

    def on_val_loss_report(self, val_info):
        self._write("val", val_info)
        if self.wrapped:
            self.wrapped.on_val_loss_report(val_info)


if METRICS_FILE:
    _orig = lora.get_reporting_callbacks

    def _patched(*args, **kwargs):
        return JsonlCallback(METRICS_FILE, wrapped=_orig(*args, **kwargs))

    lora.get_reporting_callbacks = _patched

if __name__ == "__main__":
    sys.argv[0] = "mlx_lm.lora"
    lora.main()
