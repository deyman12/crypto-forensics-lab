---
layout: default
title: Experiment 08 — Mempool Sweeper Simulation
---

# Experiment 08 — Mempool Sweeper Simulation

## Purpose

Solving a puzzle is not the same as *keeping* the prize. When
a claim transaction reveals the solution publicly, faster bots
can front-run it. This discrete-event simulation models both
races.

## How it works

A deposit race (sweeper bots react in seconds; the owner in
30 minutes) and a claim race: inside a 600-second block window,
a bot must re-solve a model interval and outbid the fee. The
modelled defence is direct-to-miner submission, which removes
the public mempool from the loop.

## Run it

```bash
python3 main.py run 08
```

## Measured results

| Race | Result |
|---|---|
| Deposit to a known weak address | bots at t+2 s and t+9 s beat the owner (t+1800 s) |
| Claim race | bot solves the 2^22 model interval in 0.32 s, inside one block window, and outbids |
| Defence | direct-to-miner submission removes the race |

## What it proves

This is not hypothetical: a real Puzzle claim was hijacked
from the mempool in September 2024, and later solvers submit
directly to miners. The lesson generalizes — *publishing a
solution is a race condition*.

## Limits

A model, not a mempool: real miner policy, fee markets, and
propagation are abstracted away.

## Files

- `experiments/08-mempool-sweeper-sim/mempool_sim.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
