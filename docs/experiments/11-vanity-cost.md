---
layout: default
title: Experiment 11 — Vanity Cost
---

# Experiment 11 — Vanity Cost

## Purpose

Vanity addresses (a chosen prefix) are a public, intentional
weakening: every fixed character divides the search space by
~58. This experiment prices that vanity.

## How it works

A deterministic key stream (SHA256 counter) is searched for
prefixes of growing length; the measured hit counts are compared
against the ×58-per-character law.

## Run it

```bash
python3 main.py run 11
```

## Measured results

| Prefix | Tries to find | Lab rate |
|---|---|---|
| `B` | 26 | ~100 keys/s |
| `Bi` | 1,059 | ~100 keys/s |
| lengths 3–8 | extrapolated under the ×58 law | — |

## What it proves

Vanity is safe exactly as long as the generator is honest —
the 2022 Profanity incident (~$160M) was a vanity generator
with a 32-bit seed. The prefix was never the problem; the
entropy behind it was.

## Limits

The lab rate is pure Python; GPU vanity tools are ~10^6
times faster, which moves the affordable prefix length, not
the law.

## Files

- `experiments/11-vanity-cost/vanity_lab.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
