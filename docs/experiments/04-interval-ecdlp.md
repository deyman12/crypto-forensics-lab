---
layout: default
title: Experiment 04 — Interval ECDLP
---

# Experiment 04 — Interval ECDLP

## Purpose

When a key is known to lie in a small interval [2^(n−1), 2^n) —
the Bitcoin Puzzle's design — generic square-root algorithms
apply. This experiment builds both classic solvers.

## How it works

Baby-step giant-step (BSGS) trades memory for time;
Pollard's Kangaroo walks two herds that collide. Both solvers
verify the candidate key against the public key and the interval
before returning, so a wrong sub-range returns `None`, not a
wrong answer.

## Run it

```bash
python3 main.py run 04
```

## Measured results

| Puzzle width | BSGS | Kangaroo |
|---|---|---|
| 2^24 | 3,968 ops, 0.11 s | — |
| 2^30 | 31,743 ops, 0.86 s (vs ~268M brute-force average) | — |
| 2^22 | — | 4,332 steps, 0.28 s |

## What it proves

Interval knowledge changes the problem class: cost grows as
the *square root* of the width. That is why the Puzzle's low
numbers fell and why its high numbers (width 2^70 with no public
key) remain a wall — square root of astronomical is still
astronomical. Flagship 3 industrializes these solvers.

## Limits

Teaching implementations: the Kangaroo here checks every
wild position; the production distinguished-point form is in
Flagship 3.

## Files

- `experiments/04-interval-ecdlp/interval_solver.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
