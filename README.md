# crypto-forensics-lab

[![CI](https://github.com/deyman12/crypto-forensics-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/deyman12/crypto-forensics-lab/actions/workflows/ci.yml)

A legal, educational laboratory for understanding how Bitcoin wallets
actually get compromised — and why normal wallets do not.

**Documentation site (GitHub Pages):**
https://deyman12.github.io/crypto-forensics-lab/

## The one-sentence finding

Nobody breaks Bitcoin's cryptography. Every real-world "found wallet"
came from a **collapsed search space**: a deliberately tiny puzzle key,
a human-chosen brainwallet passphrase, a broken PRNG (Randstorm,
Milk Sad), or a leaked ECDSA nonce — never from guessing a normal
256-bit key.

## What is in here

- `main.py` — the unified command-line launcher for every
  experiment: an interactive Rich menu, searchable registry,
  runtime warnings, suite runner, and installation doctor. It
  falls back to plain text if Rich is not installed.
- `requirements.txt` — the one optional interface dependency
  (Rich). The experiments themselves remain dependency-free.
- `labcore/` — the shared foundation for the flagship platforms:
  crypto and BIP re-exports, the weak-generator family registry,
  statistics, benchmarking, synthetic populations, and evidence
  manifests
- `platforms/` — five flagship research platforms that unify the
  experiments into deeper systems:
  - `signature_forensics/` (F1) — signature corpus, evidence-based
    detector, detector evaluation, HNP stage (02+09+13)
  - `entropy_observatory/` (F2) — generator families, populations,
    budgeted discovery engine (01+03+06+10+15)
  - `interval_lab/` (F3) — repeatable solver benchmarks and
    keyspace pricing (00+04+07)
  - `recovery_workbench/` (F4) — feasibility estimator and
    own-wallet mnemonic recovery (05+02+09)
  - `adversarial_econ/` (F5) — strategy tournaments and
    disclosure-race scenarios (08+14+16)
- `docs/` — the documentation site source (GitHub Pages):
  - `docs/research-report.md` — a technical reference on weak-wallet
    hunting: keyspace math, Randstorm, the Bitcoin Puzzle,
    brainwallets, Milk Sad and other 32-bit entropy failures,
    deterministic master seeds, ECDSA nonce reuse and lattice
    attacks, WIF and mnemonic recovery, vanity / burn / mining
    claims, plus a directory of the public sites, tools, pools and
    research groups in this landscape
  - `docs/index.md` — the site home page
- `experiments/00-keyspace-math/` — the arithmetic of impossibility,
  runnable via `tools/keyspace_calculator.py`
- `experiments/01-weak-wallet-simulator/` — the lab creates its OWN
  weak wallets (brainwallet + 32-bit-seed classes) offline and shows
  them being re-derived from their addresses alone
- `experiments/02-nonce-reuse-auditor/` — the lab signs with its OWN
  key, deliberately reuses a nonce, and recovers its own key from the
  two signatures with textbook algebra
- `experiments/03-randstorm-mini/` — a miniature Randstorm: an
  MWC1616 generator (the V8 `Math.random()` of the era) seeded by
  timestamp, and a replay attack that re-derives the lab wallet's
  key from its creation window alone
- `experiments/04-interval-ecdlp/` — the lab's own mini Bitcoin
  Puzzle, solved with BSGS and with Pollard's Kangaroo, measuring
  the square-root scaling law that governs the real puzzle
- `experiments/05-own-mnemonic-recovery/` — recovery in the spirit
  of BTCRecover: the lab's own BIP39 wallet with one word blanked
  is recovered by checksum filtering (2048 → ~128 candidates) plus
  BIP32 derivation against its known first address
- `experiments/06-deterministic-seed-fallback/` — the Coldcard
  pattern modeled faithfully: an exact port of MicroPython's
  Yasmarang PRNG seeded by non-secret inputs (chip ID, clock, a
  millisecond timer) and XORed with a hard-coded second stream
  that is identical on every device; a replay over the timer
  window re-derives the lab device's BIP39 wallet
- `experiments/07-kangaroo-benchmark/` — BSGS vs. Pollard
  Kangaroo vs. brute force, measured at 20/24/28-bit intervals:
  solver operations grow ~4× per +4 bits while brute force
  grows 16× (the square-root law, measured)
- `experiments/08-mempool-sweeper-sim/` — a discrete-event model
  of the two races that decide weak-wallet outcomes: the deposit
  race (sweeper bots in seconds vs. the owner in human time) and
  the puzzle-claim front-running race (solver time vs. block
  interval, modeled on Puzzle #66)
- `experiments/09-scanner-audit/` — an honest vulnerability
  scanner grading three lab keys: nonce reuse (CRITICAL, with
  the key actually recovered as proof), high-S only (INFO), and
  clean (OK) — a calibration standard for scanner output
- `experiments/10-brain-drain/` — brainwallet cracking measured
  by phrase tier: single dictionary word (seconds), famous
  quotation (instant), two common words (minutes at lab speed)
- `experiments/11-vanity-cost/` — vanity pattern search measured
  at 1–2 characters (~100 keys/s in pure Python) with the
  ×58-per-character law extrapolated to length 8
- `experiments/12-burn-address/` — constructing a valid burn
  address from a chosen ASCII hash160 payload, with the decode
  round trip verified and the 2^160 preimage argument made
  concrete
- `experiments/13-hnp-lattice/` — the Hidden Number Problem:
  a signer whose nonces are all below 2^128 loses its key to a
  lattice attack — an exact pure-Python LLL reduces the basis
  (dimension 8, ~30 s) and the key is recovered from 6 signatures
  and verified against all of them
- `experiments/14-dormant-reality-check/` — the dormant-wallet
  hunting reality check: random hunting scores zero, a synthetic
  dormant population (1,500 strong / 30 weak-by-construction) is
  hunted by four strategies, and each strategy recovers exactly
  its own collapsed-entropy slice — 0 of 1,500 strong wallets —
  plus the expected-value arithmetic (~5×10^21 years per random
  hit at pool speed)
- `experiments/15-unknown-weakness-discovery/` — how new
  weakness classes are actually discovered: a researcher with 3
  victim pubkeys tests the known playbook (6,864 candidates, no
  match), expands the hypothesis space with a device-PRNG family
  (match after 641 more candidates), then sweeps the population
  — 12 of 12 flawed wallets recovered, 0 of 800 strong
- `experiments/16-disclosure-race/` — the three-way race after
  a disclosure: coordinated disclosure saves 39.7% of a
  vulnerable population in the model, announcing 30 days before
  the patch saves only 16.0%, a pre-disclosure leak 35.1%, and
  silence 0% — the dormant share is swept in every scenario
- `data/bip39-english.txt` — the official BIP39 English wordlist
- `tools/secp256k1_lab.py` — minimal pure-Python secp256k1 helpers,
  verified against publicly documented test vectors
- `tests/` — verification tests (`python3 tests/test_lab.py`)

## Ethics — read before anything else

See [ETHICS.md](ETHICS.md). In short:

- Experiments run on synthetic keys invented by the lab, on test
  vectors, or on data the lab generated itself. No network calls,
  no balance scanning, no third-party addresses as targets.
- Recovering **your own** wallet, auditing **your own** addresses,
  testnet/regtest work, and the intentionally-public Bitcoin Puzzle
  are the legitimate arenas for this knowledge.
- Taking funds from someone else's wallet — dormant or not — is
  theft, regardless of how the private key was found. A disclaimer
  does not change that.

## Quick start

Install the optional Rich interface, then launch the unified
tool:

```bash
python3 -m pip install -r requirements.txt
python3 main.py
```

The launcher opens an interactive menu. The same registry is
also scriptable:

```bash
python3 main.py list
python3 main.py info 13
python3 main.py search nonce
python3 main.py run 02
python3 main.py run F1
python3 main.py run F3
python3 main.py run 00 -- --bits 71 --speed 150000000000
python3 main.py run 14 --dry-run
python3 main.py suite quick --yes
python3 main.py suite all --yes --keep-going
python3 main.py doctor
```

Long experiments ask for confirmation in a terminal and require
`--yes` in non-interactive use. Without Rich installed, the same
commands use a clean plain-text interface.

Every individual experiment can still be run directly, for
example:

```bash
python3 experiments/02-nonce-reuse-auditor/auditor.py
python3 experiments/13-hnp-lattice/hnp_lattice.py
python3 tests/test_lab.py
```

The experiments themselves need nothing beyond Python 3.10+.

## License

MIT — see [LICENSE](LICENSE).
