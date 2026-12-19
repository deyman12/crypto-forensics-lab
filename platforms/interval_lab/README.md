# Flagship 3, Interval Solver Laboratory

Run: `python3 -m platforms.interval_lab.run` or
`python3 main.py run F3`.

Modules:

- `solvers/solvers.py`. BSGS and Pollard Kangaroo from Experiment 04
- `solvers/scaling_fit.py`, empirical scaling exponents fitted from
  the benchmark (BSGS/Kangaroo slopes vs. the theoretical 0.5)
- `solvers/benchmark.py`, repeated per-width benchmarks with 95%
  intervals and solved counts
- `solvers/model.py`, the Experiment 00 keyspace pricing model
- `kangaroo/modular.py`. Kangaroo with partial key information
  (key known modulo m): 3,344 total ops vs 4,332
  classic at modulus 7
- `kangaroo/dp_server_mirror.py`, the van Oorschot-Wiener DP
  server with canonical (mirror) tame storage
- `kangaroo/dp_tuning.py`, dp_bits swept at 2^22: steps flat
  while storage collapses 2,354 -> 45 (dp 2 -> 8); the
  turn comes at dp_bits=10
- `kangaroo/multitarget.py`, multi-target BSGS: one baby-step
  table amortized across targets (~2x per-target saving
  at 4 targets)
- `kangaroo/mirror_dp.py`, canonical storage in the DP Kangaroo:
  total steps ~20% below classic, wild phase several times
  shorter, fewer points stored (530 vs 587)
- `kangaroo/herds.py`, three herds (second offset wild herd): wall
  steps fall ~35-75% at 2^22; parallelism trades total work
  for wall-clock time
- `kangaroo/negation2.py`, the negation map rescued by construction:
  walk full, store canonical (mirror trail); solves reliably,
  sqrt(2) advantage not measurable at lab scale
- `kangaroo/negation.py`, the negation map, measured: the quotient
  walk cycles (~110 distinct points in 3,113 tame steps);
  a documented negative result with its diagnostic
- `kangaroo/dp_server.py`, van Oorschot-Wiener architecture: tame and
  wild herd processes feeding a shared DP server over a queue
- `kangaroo/multiproc.py`, real multi-process partitioned search
  with measured wall-time on this machine
- `kangaroo/adaptive.py`, jump-table shape comparison (uniform vs.
  mean-matched powers-of-two); no reliable edge at lab scale
- `kangaroo/dp_sweep.py`, distinguished-point density sweep: steps
  vs. stored points across the dp_bits dial
- `kangaroo/dp_kangaroo.py`, distinguished-points Kangaroo with both
  herds storing only DPs (bounded memory, production form)
- `kangaroo/parallel.py`, simulated parallel Kangaroo over partitioned
  intervals, reporting wall-clock steps vs. total operations
- `solvers/tradeoff.py`, tuned BSGS with an explicit baby-step size,
  measuring the memory/operations trade-off around sqrt(width)
- `run.py`, scaling rows at 2^18/2^22/2^26 plus brute-force
  pricing for 2^32 … 2^256

Unifies Experiments 00, 04, and 07.

Round 29 (outside the premise): `kangaroo/cwalk.py` runs Kangaroo walk segments in compiled C - measured ~1.13x raw over the lab's Python walk, eaten by end-to-end noise; OpenSSL's generic EC arithmetic is affine and inversion-bound. The bridge route is measured and closed.
