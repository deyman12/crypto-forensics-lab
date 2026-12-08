---
layout: default
title: Experiment 14 — Dormant Reality Check (+ 14b Hunter Tournament)
---

# Experiment 14 — Dormant Reality Check (+ 14b Hunter Tournament)

## Purpose

The question the whole lab points at: are dormant wallets a
hunting ground? Three synthetic tests, then a strategy
tournament.

## How it works

Part 1 throws 4,000 uniform random keys at 2,000 synthetic
funded addresses. Part 2 plants 10 weak wallets among 1,990
strong ones and hunts with a phrase dictionary. Part 3 does the
real-world arithmetic (~58M funded addresses in a 2^160 address
space). The tournament (14b) pits four strategies — random
guessing, phrase dictionary, seed replay, interval walk —
against a labelled population of 1,530.

## Run it

```bash
python3 main.py run 14
python3 main.py run 14b
```

## Measured results

| Test | Result |
|---|---|
| Random keys vs funded set | **0 hits** in 4,000 tries (42 s) |
| Phrase hunt on planted population | 10 of 10 weak found in 0.2 s; **0 strong** |
| Real-world expectation at 150B keys/s | ~5.3×10^21 years for one random hit |
| Tournament: random / phrases / seeds / interval | 0 / 15 / 10 / 5 found — each strategy recovers *exactly its own slice* |
| Strong wallets taken by any strategy | **0 of 1,500** |

## What it proves

"Dormant" describes the owner's behaviour, not the wallet's
entropy. Every strategy harvests exactly the wallets whose
entropy collapsed in its particular way, and nothing else. The
authorized hunting ground for this curiosity is the Bitcoin
Puzzle, whose creator offered the funds on purpose.

## Limits

Synthetic populations have planted proportions; the real
on-chain mix differs. The zero-for-strong result does not
depend on the mix.

## Files

- `experiments/14-dormant-reality-check/dormant_reality.py`
- `experiments/14-dormant-reality-check/hunter_tournament.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
