---
layout: default
title: Experiment 06 — Deterministic Seed Fallback
---

# Experiment 06 — Deterministic Seed Fallback

## Purpose

A structural model of the hardware-wallet failure class
documented in a real vendor postmortem (2026): firmware that
silently falls back to a software PRNG (MicroPython's Yasmarang)
instead of the hardware RNG, making "random" seeds a function of
guessable device state.

## How it works

Yasmarang is ported exactly (public-domain algorithm, as in
MicroPython's `extmod/modrandom.c`). Two seeding regimes are
shown: the hard-coded support-library stream
(pad 0x0a8ce26f, n 69, d 233 — byte-identical on every simulated
device) and the SysTick-seeded regime, replayed over counter
values 0–2999.

## Run it

```bash
python3 main.py run 06
```

## Measured results

| Measurement | Result |
|---|---|
| First outputs of the hard-coded stream | 0x12f99f10, 0x1e0841df, 0x8f794c6c, … |
| Cross-device determinism | byte-identical |
| Secret SysTick value 1234 | found exactly, ~45 s replay |
| Lab device address | `1KSe3i2ZpejjTRBwasRH6WFeRuTxFvrC9u` |

## What it proves

The terrifying property of fallback bugs is silence: output
passes statistical tests, the device behaves normally, and the
entropy is ~40 bits on some models instead of 128. Fifteen
security reviews missed the real instance. Statistical testing
cannot certify a generator — only construction review can.

## Limits

A structural model, not shipped firmware. The real case's
parameters (per-model entropy) are cited in the
[technical reference](../research-report.md).

## Files

- `experiments/06-deterministic-seed-fallback/yasmarang_model.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
