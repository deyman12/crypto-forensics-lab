---
layout: default
title: Experiment 03 — Randstorm Mini (+ 03b Entropy Audit)
---

# Experiment 03 — Randstorm Mini (+ 03b Entropy Audit)

## Purpose

A faithful small model of the Randstorm class (Unciphered,
2023): browser wallets generated with the MWC1616 generator
behind `Math.random()`, seeded by the creation timestamp.

## How it works

The generator is modelled exactly:

```text
s0 = 18273*(s0 & 0xFFFF) + (s0 >> 16)
s1 = 36909*(s1 & 0xFFFF) + (s1 >> 16)
output = ((s0 & 0xFFFF) << 16) | (s1 & 0xFFFF)
```

A wallet is generated at a secret timestamp; the audit replays
±1000 s of candidate timestamps and compares derived addresses.

## Run it

```bash
python3 main.py run 03
python3 main.py run 03b
```

## Measured results

| Measurement | Result |
|---|---|
| Secret timestamp 1325376777 | found after 1,778 candidates (~18 s) |
| Derived key | exact match |
| 03b: top-byte chi-square over 65,536 seeds | ≈ 0.0 (counts 255–257, expected 256) |
| 03b: seeds matching top 16 bits of one output | 15 of 1,000,000 (theory ≈ 16) |
| 03b: full first output | identifies the seed uniquely |

## What it proves

Two lessons. First, timestamp seeding collapses 2^256 to the
number of seconds in the plausible window. Second (03b), the
generator's output is *suspiciously uniform* — statistical tests
on outputs alone would never have caught this bug class. The flaw
is in the seeding, not the stream.

## Limits

A teaching model of the bug class, not a byte-exact
reproduction of any shipped wallet. Pure-Python derivation makes
the replay slower than the real attack by orders of magnitude.

## Files

- `experiments/03-randstorm-mini/randstorm_mini.py`
- `experiments/03-randstorm-mini/entropy_audit.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
