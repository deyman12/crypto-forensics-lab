---
layout: default
title: Experiment 10 — Brain Drain
---

# Experiment 10 — Brain Drain

## Purpose

How fast do human-chosen brainwallet passphrases fall? Three
tiers of human behaviour, in the order a dictionary attacker
tries them.

## How it works

Tier 1: single common words. Tier 2: famous quotes. Tier 3:
pairs of common words. Keys are SHA256(phrase); the search is
pure dictionary order — no cleverness, which is the point.

## Run it

```bash
python3 main.py run 10
```

## Measured results

| Tier | Target | Found at |
|---|---|---|
| 1 — single word | `galaxy` | candidate 760, 7.7 s |
| 2 — famous quote | `to be or not to be` | candidate **1** |
| 3 — word pair | `arrive comic` | candidate 2,038 of 40,000, 20.2 s |

## What it proves

Human "random" choices are a ranked list, and the attacker
has the same list. Historical scans found nearly every funded
brainwallet already drained — the tier-2 result (candidate #1)
is why.

## Limits

The lab dictionary is small; real attackers use billions of
phrases from dumps and culture corpora. That widens coverage,
not the conclusion.

## Files

- `experiments/10-brain-drain/brain_drain.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
