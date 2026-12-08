# crypto-forensics-lab

[![CI](https://github.com/deyman12/crypto-forensics-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/deyman12/crypto-forensics-lab/actions/workflows/ci.yml)

A legal, educational laboratory for understanding how Bitcoin wallets
actually get compromised — and why normal wallets do not.

This repository was born from a full analysis of the viral Indonesian
Facebook tool suite "RDK03 — All in One Bitcoin Private Key Database".
The complete teardown (in Indonesian) lives in
[docs/RDK03-BEDAH-LENGKAP.md](docs/RDK03-BEDAH-LENGKAP.md).

## The one-sentence finding

Nobody breaks Bitcoin's cryptography. Every real-world "found wallet"
came from a **collapsed search space**: a deliberately tiny puzzle key,
a human-chosen brainwallet passphrase, a broken PRNG (Randstorm,
Milk Sad), or a leaked ECDSA nonce — never from guessing a normal
256-bit key.

## What is in here

- `docs/RDK03-BEDAH-LENGKAP.md` — the full research report:
  - what RDK03 / Ahmad Raj actually built, feature by feature
  - frame-by-frame reading of the demo video and screenshots
  - deep dives: Randstorm, Bitcoin Puzzle, brainwallets, Milk Sad,
    deterministic master seeds, ECDSA nonce reuse and lattice attacks,
    WIF recovery, mnemonic recovery, vanity / burn / solo-mining claims
  - a directory of the real sites, generators, open-source tools,
    pools, forums and researchers in this landscape
  - legality analysis and a claim-by-claim verdict (real vs theatre)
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
- `experiments/05-own-mnemonic-recovery/` — BTCRecover in spirit:
  the lab's own BIP39 wallet with one word blanked is recovered by
  checksum filtering (2048 → ~128 candidates) plus BIP32 derivation
  against its known first address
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
  does not change that, for the original RDK03 or for this lab.

## Quick start

```bash
python3 tools/keyspace_calculator.py
python3 experiments/01-weak-wallet-simulator/simulator.py
python3 experiments/02-nonce-reuse-auditor/auditor.py
python3 experiments/03-randstorm-mini/randstorm_mini.py
python3 experiments/04-interval-ecdlp/interval_solver.py
python3 experiments/05-own-mnemonic-recovery/recover_mnemonic.py
python3 tests/test_lab.py
```

No dependencies beyond Python 3.10+.

## License

MIT — see [LICENSE](LICENSE).
