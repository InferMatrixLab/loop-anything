# Evaluation

Held-out eval, same task set and same scoring for looped vs
unlooped base.

- Report accuracy + thinking tokens + wall time.
- Report per-difficulty splits (hard subsets are where looping
  should win).
- Never tune on the eval set; never report a subset as the whole.

Status: TBD — eval entrypoint is `loop_anything/eval/`.
