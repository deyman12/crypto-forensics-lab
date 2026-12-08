---
layout: default
title: Experiment 09 — Scanner Audit
---

# Experiment 09 — Scanner Audit

## Purpose

An auditor's discipline, encoded: given an address's
signatures, decide what is *provable*. Three cases — true nonce
reuse, high-S signatures only, and a clean signer.

## How it works

The auditor attempts algebraic recovery (Experiment 02) and
reports CRITICAL only when a recovered key verifies against the
case address. High-S alone is reported as INFO: it is a
malleability footnote, not a leak.

## Run it

```bash
python3 main.py run 09
```

## Measured results

| Case | Content | Verdict |
|---|---|---|
| A | nonce reuse | **CRITICAL** — key recovered and verified |
| B | 3 forced high-S signatures | INFO only |
| C | clean signatures | OK |

## What it proves

Two implementation subtleties carry the lesson: normalizing a
reuse case to low-S requires flipping *both* s values (equivalent
to nonce −k), and a detector that flags suspicion instead of
proof trains its operator to ignore it. Flagship 1 turns this
into a full forensics platform with precision/recall scoring.

## Limits

Reuse detection requires both signatures to be available and
share r. Biased-but-not-reused nonces need Experiment 13.

## Files

- `experiments/09-scanner-audit/scanner_audit.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
