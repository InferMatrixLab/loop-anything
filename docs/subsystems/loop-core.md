# Loop core

状态：待编写（TBD）

- Prelude runs once, core (middle layers) runs N passes with
  shared weights, coda runs once.
- Anchor re-injection each pass; per-pass KV cache isolation.
