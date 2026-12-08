---
layout: default
title: Experiment 00 — Keyspace Math
---

# Experiment 00 — Keyspace Math

## Purpose

Put a number on "impossible". This experiment prices brute-force
search over key spaces of different sizes at different hardware
rates, so every later claim about feasibility has a denominator.

## How it works

Pure arithmetic over the secp256k1 group order: for a space of
2^n keys and a guessing rate R, the expected time to hit one
specific key is 2^n / R (and 2^160 / R against any one of ~58
million funded addresses). A small formatter bug found in review —
sub-second results printing as "0 seconds" — is fixed and covered
in the write-up, because a lab that misprints its own units has no
business lecturing anyone about entropy.

## Run it

```bash
python3 main.py run 00
python3 main.py run 00 -- --bits 71 --rate 150000000000
```

## Measured results

| Space | At 2,000 keys/s (browser) | At 150 billion keys/s (industrial) |
|---|---|---|
| 2^32 | ~24 days | 28.6 ms |
| 2^48 | ~4,500 years | ~31 minutes |
| 2^66 | — | ~15.6 years |
| 2^71 | — | ~499 years |
| 2^256 | ~1.8×10^66 years | ~2.4×10^58 years |

## What it proves

The wall is real and it is arithmetic, not engineering. Every
successful wallet recovery in history happened because the space
was *not* 2^256 — it had collapsed first. This experiment is the
reference point the other sixteen are measured against.

## Limits

Rates are order-of-magnitude illustrations. Real hardware
varies; no plausible variation moves the 2^256 row.

## Files

- `experiments/00-keyspace-math/README.md`
- `experiments/00-keyspace-math/tools/keyspace_calculator.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
