---
layout: default
title: Experiment 16 — Disclosure Race
---

# Experiment 16 — Disclosure Race

## Purpose

A weakness is discovered privately. From that moment, owners,
sweepers, and the disclosure calendar race. This population
Monte Carlo prices the calendar.

## How it works

10,000 vulnerable wallets, 365 days, four scenarios. Sweepers
exploit from discovery (or from a leak); owners migrate only
after disclosure plus a patch, and 40% are modelled as dormant
and never act. Twelve runs per scenario.

## Run it

```bash
python3 main.py run 16
```

## Measured results

| Scenario | Swept | Saved | Still at risk |
|---|---|---|---|
| A — coordinated disclosure, patch day 90 | 60.3% | **39.7%** | 0.0% |
| B — patch 30 days late | 84.0% | 16.0% | 0.0% |
| C — leak day 60, disclosure day 90 | 64.9% | 35.1% | 0.0% |
| D — silence, quiet rediscovery day 180 | 52.5% | 0.0% | 47.5% |

## What it proves

Three findings survive every model Flagship 5 later built:
a **late patch is the most expensive failure** (worse than a
leak), **silence saves nobody**, and even perfect coordination
saves only the owners who can be reached. The saved share is
capped by the dormant fraction, not by goodwill.

## Limits

Percentages are model-level, not predictions: Flagship 5's
agent-based variant disagrees on levels (13.9% saved) while
agreeing on every invariant, and its calibration work documents
exactly that gap.

## Files

- `experiments/16-disclosure-race/disclosure_race.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
