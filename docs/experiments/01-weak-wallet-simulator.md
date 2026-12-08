---
layout: default
title: Experiment 01 — Weak-Wallet Simulator
---

# Experiment 01 — Weak-Wallet Simulator

## Purpose

The counterpoint to Experiment 00: build wallets the way broken
systems built them, then take them back with a dictionary and a
toy seed sweep.

## How it works

Four brainwallets are derived from passphrases in a tiny lab
dictionary (key = SHA256 of the phrase), and one wallet from a
toy 32-bit-seeded PRNG. The "attacker" knows only the public
addresses — and the *classes* of weakness, never the secrets.

## Run it

```bash
python3 main.py run 01
```

## Measured results

| Wallet class | Method | Result |
|---|---|---|
| 4 brainwallets | dictionary of lab phrases | all recovered |
| 1 toy-PRNG wallet (seed 1234) | seed sweep 1000–1999 | recovered |
| **Total** | | **5 of 5 in ~2.7 s** |

## What it proves

Recovery is not about the key — it is about the *generator*.
When generation collapses the space to a dictionary or a seed
range, the 2^256 wall from Experiment 00 is simply not there.

## Limits

The toy PRNG is a teaching model, not a real wallet's
generator. Real instances of the class are Experiments 03 and 06.

## Files

- `experiments/01-weak-wallet-simulator/simulator.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
