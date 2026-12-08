---
layout: default
title: Experiment 12 — Burn Address
---

# Experiment 12 — Burn Address

## Purpose

Construct an address nobody can ever spend from — and be
precise about what was actually constructed.

## How it works

A chosen 20-byte ASCII payload (`EaterAddressDontSend`)
becomes the hash160; Base58Check wraps it into
`17KrNWL7xYasQpwoiA6VgMwYxrPy6nSn5Y`, and the decode round trip
is verified in the run.

## Run it

```bash
python3 main.py run 12
```

## Measured results

| Check | Result |
|---|---|
| Address constructed | `17KrNWL7xYasQpwoiA6VgMwYxrPy6nSn5Y` |
| Base58Check decode round trip | verified |
| Private key exists? | No — the payload was chosen, not hashed from a key |

## What it proves

The narration limit matters: payload-ASCII construction makes
the *hash* spell the pattern, not the address text (unlike the
famous `1BitcoinEaterAddressDontSendf59kuE`, whose readable
form costs a partial vanity search). A string-first variant was
tried and produced poor readability, so it was not adopted —
the experiment documents both.

## Limits

Unspendability rests on nobody knowing a key whose hash160
equals the payload — a preimage assumption, stated openly.

## Files

- `experiments/12-burn-address/burn_maker.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
