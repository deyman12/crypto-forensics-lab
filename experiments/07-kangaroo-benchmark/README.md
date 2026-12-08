# Experiment 07 — Benchmark: BSGS vs. Kangaroo vs. brute force

Run:

```bash
python3 benchmark.py
```

Measured on the lab's own puzzles (pure Python; absolute times
are not representative of GPU tools — the *ratios* are the
result):

- Each +4 bits of interval width multiplies brute-force cost
  by 16, but multiplies BSGS and Kangaroo operations only by
  ~4 — the square-root law, measured rather than asserted.
- BSGS pays for its determinism with square-root memory (it
  stores every baby step); Kangaroo runs in near-constant memory
  but with probabilistic runtime. That trade-off is exactly why
  the real puzzle ecosystem uses Kangaroo-family tools
  (Jean-Luc Pons' `Kangaroo`, RetiredCoder's `RCKangaroo`) for
  the public-key numbers, and pooled brute force for the rest.
- Extrapolation anchor: a 70-bit interval implies ~2^35 solver
  operations with a known public key, versus the full 2^70 by
  brute force without one — the quantitative reason Puzzle #71
  remains unsolved while higher public-key numbers fell.

Background: research report section 6, and Experiment 04 for the
solvers themselves.
