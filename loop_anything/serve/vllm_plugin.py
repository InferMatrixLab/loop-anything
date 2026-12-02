"""vLLM plugin for serving looped models.

TBD: loop-aware forward pass, per-pass KV cache isolation.
Reference: the DeepSeek-V4.1 loop plugin pattern (upstream vLLM
model + per-pass sliding-window cache).
"""
