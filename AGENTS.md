# AGENTS.md

Repo conventions for loop-anything.

- Base model weights are always frozen. Only the loop adapter is
  trained. A change that touches base weights is out of scope.
- Data is generated, not hand-written: verifier-gated sampling,
  rejection filtering. Generated data is never committed.
- Eval honesty: held-out sets only, same task set and scoring for
  looped vs unlooped. Never tune on the eval set, never report a
  subset as the whole.
- Adapters are registered here (config + report); weights live on
  Hugging Face, not in this repo.
- Docs layout follows yetone/magpie: `docs/` for guides,
  `docs/subsystems/` with one doc per subsystem.
