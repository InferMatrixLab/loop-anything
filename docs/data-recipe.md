# Data recipe

Verifier-gated self-generated data. No human labels.

1. Collect problems with an automatic verifier (unit tests for
   code, reference answers for math).
2. Sample many solutions per problem from the base model.
3. Keep only traces the verifier accepts; prefer shorter thinking
   traces.
4. Train the loop adapter on the kept traces, base frozen.

Data layout lives in `data/`; generated data is NOT committed
(see `data/README.md`).
