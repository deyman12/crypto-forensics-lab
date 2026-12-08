---
layout: default
title: Experiment 13 — HNP Lattice
---

# Experiment 13 — HNP Lattice

## Purpose

The Hidden Number Problem: if every ECDSA nonce is merely
*small* (or otherwise biased), no single signature leaks
anything — but six of them together leak everything, via
lattice reduction.

## How it works

With k_i = t_i·d + u_i (mod n), the nonces form an
approximately-orthogonal lattice problem. The lab builds the
standard embedding lattice and reduces it with a from-scratch
exact LLL (Fractions; naive full Gram–Schmidt recomputation —
kept deliberately, see Limits). Extraction verifies candidate
keys against all signatures and rejects near-miss rows.

## Run it

```bash
python3 main.py run 13
```

## Measured results

| Configuration | Result |
|---|---|
| Nonces < 2^128, 6 signatures, dimension 8 | key recovered, LLL 29.0 s |
| CI regression config: nonces < 2^160, 5 signatures | key recovered, 13.5 s |
| Recovered address | matches the signer, verified |

## What it proves

Bias is cumulative evidence. This is the attack class behind
real nonce-bias thefts, and the reason Flagship 1 exists: its
fast incremental LLL solves the 2^160 case in 0.4 s and maps
the whole feasibility frontier.

## Limits

**This experiment's LLL is the naive textbook version.** The
lab originally concluded "dimension dominates LLL cost" from
it; that conclusion was an implementation artifact and is
formally retracted in Flagship 1's correction note. The slow
code stays as the historical record.

## Files

- `experiments/13-hnp-lattice/hnp_lattice.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
