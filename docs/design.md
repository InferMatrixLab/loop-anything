# Design

Loop mechanism: prelude / core / coda.

- Prelude runs once: tokens -> internal representation.
- Core (middle layers) runs N passes with the same weights.
- Coda runs once: internal state -> next-token prediction.
- Each pass is anchored on the prelude output so the loop does not
  drift away from the input.
- Gates control how much each pass writes back (naive overwrite
  blows up activation norms).

Status: TBD — pick the first target model, then pin down its
prelude/core/coda split and pass count.
