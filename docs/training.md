# Training

Train a small loop adapter with the base model frozen.

- Adapter size target: ~100-200 MB (LoRA-style sites on the
  looped layers + gates).
- Single-GPU scale: the DeepSeek-V4.1 reference adapter trained
  on one 96 GB GPU for under $50.
- Per model, per task: a new adapter needs its own training run.
  The recipe is shared; the weights are not.

Status: TBD — training entrypoint is `loop_anything/train/`.
