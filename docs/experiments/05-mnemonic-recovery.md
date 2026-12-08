---
layout: default
title: Experiment 05 — Own-Mnemonic Recovery (+ 05b Two-Word Timing)
---

# Experiment 05 — Own-Mnemonic Recovery (+ 05b Two-Word Timing)

## Purpose

The owner-side problem: you have your own BIP39 phrase with
one word missing (then two). What does recovery actually cost?
Everything here uses a lab-generated phrase and real
BIP39/BIP32/BIP44 derivation.

## How it works

The lab phrase (entropy from a lab string) derives
`1KeGopGcwDSbafsxbKduhBmJUtn7uC2e7b` at m/44'/0'/0'/0/0. Stage A
filters candidates by the BIP39 checksum; Stage B derives the
address for each survivor and compares. The two-word companion
(05b) blanks positions 2 and 7 and times both stages.

## Run it

```bash
python3 main.py run 05
python3 main.py run 05b            # timing study
python3 main.py run 05b -- --full  # complete Stage B (long)
```

## Measured results

| Case | Candidates | Checksum survivors | Result |
|---|---|---|---|
| 1 missing word | 2,048 | 114 | found after 110 derivations, ~3.5 s |
| 2 missing words — Stage A | 4,194,304 pairs | 261,955 | 10.6 s (reference) / 3.9 s (fast, Flagship 4) |
| 2 missing words — Stage B | 261,955 derivations | — | **executed in full: pair found at survivor #244,427 in 1,768.3 s (~29.5 min) parallel** (~40 ms each reference; ~10 ms fast) |
| 3 missing words | 8.6×10^9 | ~5.4×10^8 | impractical — see Flagship 4's framework |

## What it proves

Checksum filtering is the whole game: it divides Stage B work
by ~16 per missing word position. One word is an afternoon
errand; two words are an hours-scale job (Flagship 4 runs it to
completion); three are a different profession.

## Limits

Owner's own wallet only — that is the scope and the point.
PBKDF2 makes every Stage B candidate pay full price; there is
no shortcut around the seed derivation.

## Files

- `experiments/05-own-mnemonic-recovery/recover_mnemonic.py`
- `experiments/05-own-mnemonic-recovery/two_word_timing.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
