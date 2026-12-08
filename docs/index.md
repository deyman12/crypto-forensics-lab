---
layout: default
title: Crypto Forensics Lab
---

# Crypto Forensics Lab

How Bitcoin wallets actually get compromised — and why normal
wallets do not.

Nobody breaks Bitcoin's cryptography. Every real-world "found
wallet" came from a **collapsed search space**: a deliberately tiny
puzzle key, a human-chosen brainwallet passphrase, a broken random
number generator, or a leaked signing nonce. Never from guessing a
normal 256-bit key.

## Read

- [Weak-Wallet Hunting: A Technical Reference](research-report.md) —
  keyspace math, Randstorm, the Bitcoin Puzzle, brainwallets,
  Milk Sad and the other 32-bit entropy failures, ECDSA nonce reuse
  and lattice attacks, WIF and mnemonic recovery, and a directory
  of the public sites, tools, pools, and research groups working
  in this area.
- [Unified CLI](cli.md) — how the `main.py` launcher wires every
  experiment into one Rich terminal interface, with suites,
  search, JSON output, and runtime confirmations.

## Run the experiments

All experiments are offline and synthetic (Python 3.10+). The
repository now includes one unified launcher:

```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

`main.py` opens an interactive Rich menu covering all 25
registered experiment entries, with search, detailed info,
runtime confirmations, suite profiles (`quick`, `core`, `all`),
and a `doctor` check. If Rich is not installed, the launcher
falls back to plain text; the individual experiments themselves
remain dependency-free.

Source code lives in the repository:

- Experiment 00 — Keyspace math: how long 2^256 really takes
- Experiment 01 — Weak wallet simulator: brainwallet and 32-bit
  seed wallets created by the lab, then re-derived from their
  addresses alone (5 of 5 recovered)
- Experiment 02 — ECDSA nonce reuse: the lab recovers its own key
  from two of its own signatures with algebra, no search
- Experiment 03 — Randstorm, miniaturized: an MWC1616 generator
  seeded by timestamp, replayed second by second
- Experiment 04 — Interval ECDLP: a mini Bitcoin Puzzle solved with
  BSGS and Pollard's Kangaroo
- Experiment 05 — Own-wallet recovery: a BIP39 phrase with one word
  missing, recovered by checksum filtering and BIP32 derivation;
  plus the measured two-word timing curve (Stage A 10.6 s, Stage B
  ~2.9 hours in pure Python — the GPU boundary)
- Experiment 06 — The deterministic seed fallback: an exact port
  of MicroPython's Yasmarang PRNG, seeded by non-secret inputs and
  masked by a hard-coded stream, modeling the Coldcard incident;
  a timer-window replay re-derives the lab device's wallet
- Experiment 07 — Benchmark: BSGS vs. Pollard's Kangaroo vs.
  brute force at 20/24/28-bit intervals, measuring the
  square-root scaling law
- Experiment 08 — Sweeper bots and mempool front-running: a
  discrete-event model of the deposit race and the puzzle-claim
  race (Puzzle #66 pattern)
- Experiment 09 — Scanner audit: nonce reuse graded CRITICAL
  with the key recovered as proof, high-S graded INFO, clean
  graded OK — a calibration standard for scanner output
- Experiment 10 — The brain drain: brainwallet cracking times
  measured across phrase tiers (word, quotation, word pair)
- Experiment 11 — Vanity cost: pattern search measured, the
  ×58-per-character law extrapolated from a measured rate
- Experiment 12 — Burn addresses: constructing a valid burn
  address from a chosen ASCII payload, and why it can never
  be spent from
- Experiment 13 — Hidden Number Problem: a signer with biased
  (small) nonces loses its key to a pure-Python LLL lattice
  attack from just 6 signatures
- Experiment 14 — The dormant-wallet reality check: a hunter
  tournament over a synthetic dormant population — every
  strategy recovers exactly its own weak slice, 0 of 1,500
  strong wallets fall
- Experiment 15 — Discovering an unknown weakness: a simulated
  research loop from victim pubkeys — the known playbook fails
  (6,864 candidates), a new hypothesis matches (641 more), and
  the named class is then swept completely (12 of 12)
- Experiment 16 — The disclosure race: after a class is named,
  owners, vendor and sweepers race — coordination saves 39.7%
  of the population in the model, a late patch only 16.0%,
  silence 0%

## Flagship platforms

The experiments are also unified into five deeper platforms,
registered in the CLI as F1–F5 and built on the shared `labcore`
foundation:

- F1 — Lattice & Signature Forensics (Experiments 02+09+13):
  a synthetic signature corpus with ground truth, an
  evidence-based detector scored for precision and recall, and
  an HNP recovery stage
- F2 — Weak Entropy Observatory (01+03+06+10+15): a registry of
  weak generator families, configurable synthetic populations,
  and a budgeted hypothesis-discovery engine
- F3 — Interval Solver Laboratory (00+04+07): repeatable
  BSGS/Kangaroo benchmarks with confidence intervals, priced by
  the keyspace model
- F4 — Own-Wallet Recovery Workbench (05+02+09): a feasibility
  estimator for 1–3 missing BIP39 words and address-verified
  one-word recovery
- F5 — Adversarial Economics Simulator (08+14+16): strategy
  tournaments and disclosure-race scenarios over shared
  synthetic populations

## Ethics

This is a defensive research lab. Experiments use synthetic keys,
test vectors, and the lab's own wallets only. Recovering your own
wallet, auditing your own addresses, testnet work, and the
intentionally public Bitcoin Puzzle are the legitimate arenas for
this knowledge. Taking funds from someone else's wallet — dormant
or not — is theft.
