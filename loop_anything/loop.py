"""Core loop logic: pass scheduling over the middle layers.

TBD: implement the prelude -> core (N passes) -> coda walk, with
per-pass state isolation (e.g. separate sliding-window KV cache
per pass) and anchor re-injection each pass.
"""
