---
layout: default
title: Experiment 02 — Nonce-Reuse Auditor
---

# Experiment 02 — Nonce-Reuse Auditor

## Purpose

The oldest ECDSA failure: sign two messages with the same
nonce k, and the private key falls out of two equations of
school algebra.

## How it works

The lab signs twice with nonce 987654321 under a lab key, then
recovers k from (s1 − s2) and the key from s1·k − z1, verifying
the recovered key against the original address
(`1HPKDBChKN4p66ppDoaFurWnwqWssqgKjv`).

## Run it

```bash
python3 main.py run 02
```

## Measured results

| Step | Result |
|---|---|
| Nonce recovery | exact |
| Private-key recovery | exact |
| Address match | verified |

## What it proves

Nonce reuse is not a statistical attack — it is deterministic
and instant. This is why Android's 2013 SecureRandom failure
(nonce collisions) drained real wallets, and why deterministic
nonces (RFC 6979) and Schnorr signatures exist.

## Limits

Requires the *same* r in both signatures, which is publicly
visible. Partial leakage instead of full reuse is Experiment 13.

## Files

- `experiments/02-nonce-reuse-auditor/auditor.py`
- `tools/secp256k1_lab.py` (`recover_from_nonce_reuse`)

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
