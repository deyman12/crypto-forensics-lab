---
layout: default
title: Flagship Platforms
---

# Flagship Platforms

Five platforms deepen the experiments into layered research
systems on the shared [`labcore`](architecture.md) foundation.
Each is a package of single-responsibility modules with a
`run.py` that narrates the platform end to end. Run any of
them with `python3 main.py run F1` … `F5`.

## At a glance

| Platform | Question it answers | Headline result |
|---|---|---|
| F1 Signature Forensics | Given signatures, when is the key actually recoverable? | Detector precision/recall 1.00; HNP ladder recovers most (2^240, 17) instances |
| F2 Weak Entropy Observatory | Given a victim pubkey, which weak family made it — and how fast can you prove it? | Discovery 19.8 s → 4.4 s; adaptive plans find victims fixed plans miss |
| F3 Interval Solver Laboratory | What does interval ECDLP really cost, and how do solvers scale? | Empirical exponents 0.46–0.48 vs theory 0.5; real multi-process and DP-server solvers |
| F4 Recovery Workbench | What can an owner actually recover, and how long will it take? | Two-word pipeline fully measured; Stage A 10.3 s → 3.9 s; Stage B ~176 derivations/s parallel |
| F5 Adversarial Economics | After a weakness is found, who ends up with the funds? | Late patch is the costliest failure; owner word-of-mouth triples the saved share |

## F1 — Signature Forensics Platform

Evidence-based ECDSA auditing: a case is CRITICAL only when a
key is recovered and verified against its address.

- **Corpus & detection** — `corpus.py` (ground-truth cases:
  reuse, high-S, small-nonce, clean), `detector.py` (v2, with
  HNP screening), `evaluator.py` (precision/recall against
  recoverable-in-principle ground truth)
- **Lattice stack** — `hnp.py`, `fastlattice.py` (incremental
  exact LLL, ~33x the naive version), `leak.py` (known-MSB
  variant), `frontier.py` (feasibility map + combination
  rescue), `multistart.py` (randomized re-basing),
  `bkz.py` + `bkz_progressive.py` (projected-block BKZ ladder)
- **Measured frontier** — at nonce bound 2^240 with 17
  signatures (272 leaked bits), plain LLL recovers roughly a
  third of instances; the full ladder recovers roughly three
  quarters. At 12 signatures (192 leaked bits) recovery is
  impossible in principle, and the platform says so.

## F2 — Weak Entropy Observatory

Hypothesis-driven weak-generator discovery over synthetic
populations.

- **Core** — `families.py` (budgeted candidate spaces),
  `population.py`, `discovery.py` (fast Jacobian conversion)
- **Reasoning** — `prioritize.py` (transparent point scores),
  `bayes.py` (naive-Bayes posterior with stated priors),
  `dsl.py` (generator families as data, compiled at runtime)
- **Search strategies** — `adaptive.py` (posterior-sized
  plans), `sequential.py` (iterative deepening with posterior
  re-ranking), `distributed.py` (one worker per family),
  `trials.py` (randomized blind trials: 4/4 families found,
  zero false discoveries), `batch.py` (batch-inversion census
  — a documented 0.99x negative result)

## F3 — Interval Solver Laboratory

BSGS and Pollard's Kangaroo, measured rather than asserted.

- **Solvers** — `solvers.py`, `tradeoff.py` (memory/time
  tuning), `dp_kangaroo.py` (distinguished points, both herds),
  `dp_sweep.py` (DP density vs memory), `adaptive.py`
  (jump-table shapes — no reliable edge at lab scale)
- **Parallel forms** — `parallel.py` (simulated partitions),
  `multiproc.py` (real worker processes, 2.24x best case on
  the lab machine), `dp_server.py` (van Oorschot–Wiener:
  herd processes feeding a shared DP server)
- **Scaling law** — `scaling_fit.py` fits the lab's own data:
  BSGS exponent 0.475, Kangaroo 0.46, theory 0.5. The
  square-root law survives contact with measurement.

## F4 — Own-Wallet Recovery Workbench

Owner-side BIP39 recovery, scoped strictly to wallets the
operator owns.

- **Feasibility** — `estimator.py` (exact candidate and
  survivor counts for 1–3 missing words, with verdicts),
  `mnemonic.py` (checksum filtering, one-word recovery),
  `paths.py` (12 BIP44 paths mapped)
- **Speed** — `stagea.py` (integer-domain Stage A: 10.3 s →
  3.9 s), `fastderive.py` (Jacobian CKD: 33 ms → 9 ms per
  derivation), `stageb_parallel.py` (~176 derivations/s),
  `full_stageb.py` (the complete two-word Stage B, executed
  to completion: all 261,955 survivors derived, the missing
  pair found at survivor #244,427 in 1,768.3 s ≈ 29.5 min —
  verified, not estimated)
- **Modern addresses** — `segwit.py` (BIP84) and `taptree.py`
  (BIP341 script path), verified byte-exact against the
  public BIP86/BIP84 test vectors
- **Honesty module** — `three_word.py`: measured slices
  extrapolate to ~538M Stage B survivors for three missing
  words; the module documents why no partial pruning exists
  (SHA-256 avalanche) and returns a verdict instead of a
  fantasy

## F5 — Adversarial Economics Simulator

What happens *after* a weakness exists: sweepers, owners,
disclosure timing, and communication.

- **Models** — `tournament.py` (strategy tournament on
  synthetic dormant populations), `scenarios.py` (aggregate
  disclosure scenarios), `agents.py` (agent-based variant),
  `network.py` + `topology.py` + `hub_defense.py` (owner
  communication networks)
- **Meta-analysis** — `sweep.py` (sensitivity over dormant
  fraction × patch delay), `calibrate.py` (agent model fitted
  to the aggregate target, with identifiability caveats),
  `recheck.py` (reproducibility audit of every headline
  number), `bootstrap.py` (Monte Carlo intervals)
- **Standing findings** — a late patch costs owners more than
  a leak; silence saves nobody; even perfect coordination
  saves only reachable owners; word-of-mouth is the single
  biggest lever the models contain (13.9% → 50.4% saved)
