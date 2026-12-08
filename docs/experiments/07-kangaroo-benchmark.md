---
layout: default
title: Experiment 07 — Kangaroo Benchmark
---

# Experiment 07 — Kangaroo Benchmark

## Purpose

Measure the square-root law instead of quoting it: BSGS and
Kangaroo benchmarked side by side as puzzle width grows.

## How it works

Widths 2^20, 2^24, 2^28 are solved by both algorithms with
operation counts and wall times recorded; brute-force growth
(×16 per 4 bits) is the baseline.

## Run it

```bash
python3 main.py run 07
```

## Measured results

| Width | BSGS | Kangaroo |
|---|---|---|
| 2^20 | 992 ops, 0.03 s | 3,120 ops, 0.18 s |
| 2^24 | 3,968 ops, 0.11 s | 5,016 ops, 0.45 s |
| 2^28 | 15,872 ops, 0.43 s | 20,911 ops, 1.82 s |

Per +4 bits: brute force ×16, BSGS operations ×4 exactly.

## What it proves

At lab widths BSGS wins on constants; Kangaroo's advantage is
memory (it stores almost nothing). Flagship 3 fits the scaling
exponents from this data (0.46–0.48 measured, 0.5 theory) and
adds the distinguished-point form.

## Limits

Constants are implementation- and machine-specific; the
exponents are the durable content.

## Files

- `experiments/07-kangaroo-benchmark/benchmark.py`

---
[← Experiments index](index.md) · [Usage guide](../usage.md)
