---
layout: default
title: Experiment 15 — Unknown-Weakness Discovery
---

# Experiment 15 — Unknown-Weakness Discovery

## Purpose

Experiments 01–14 assume the weakness class is *known*. This
one simulates the harder, realer problem: a population contains
a flaw nobody has named yet. How does discovery actually
happen?

## How it works

812 synthetic wallets hide 12 from a secret flawed-device
class (UID-XOR-timer seeding). Phase 1 runs the known playbook
(brainwallets, MWC1616 replay, LCG replay, interval walk,
counter hashing). Phase 2 forms a new hypothesis from the
device evidence. Phase 3 exploits the named class.

## Run it

```bash
python3 main.py run 15
```

## Measured results

| Phase | Candidates | Result |
|---|---|---|
| 1 — known playbook | 6,864 across 5 hypotheses | no match (56 s) |
| 2 — new hypothesis (UID ⊕ timer) | match at candidate 641 | class identified |
| 3 — exploitation | — | **12 of 12 flawed recovered; 0 of 800 strong** (38 s) |

## What it proves

Discovery is slow, hypothesis-driven, and mostly failure;
exploitation, once the class is named, is a short script. That
asymmetry is the real economics of wallet security research —
and of its disclosure, which is Experiment 16.

## Limits

The hidden class is discoverable by design (its evidence is
in the scenario). Real classes hide better; the phase structure
and the asymmetry are the transferable content.

## Files

- `experiments/15-unknown-weakness-discovery/discovery_sim.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
