---
layout: default
title: Usage Guide
---

# Usage Guide

This is the page to read first when you come back to this
repository after a few months. It covers installation, the
unified CLI, running experiments and platforms individually,
running the test suite, and the conventions every run follows.

> **Scope in one line:** everything here is synthetic and
> offline. Experiments generate their own wallets, keys, and
> populations. Nothing connects to the Bitcoin network, and
> nothing targets a wallet you do not own.

## Contents of this guide

- [Requirements](#requirements)
- [Installation](#installation)
- [The 60-second tour](#the-60-second-tour)
- [The unified CLI](#the-unified-cli)
- [Running things directly](#running-things-directly)
- [Suites](#suites)
- [Tests](#tests)
- [How long things take](#how-long-things-take)
- [Troubleshooting](#troubleshooting)

## Requirements

- **Python 3.10 or newer** (CI tests 3.10, 3.11, and 3.12).
- **No dependencies** for the experiments themselves — the
  standard library only.
- **Optional:** the `rich` package for the pretty CLI. Without
  it, the same CLI falls back to clean plain text.

```bash
python3 --version        # 3.10+
pip install rich         # optional, for the Rich interface
```

## Installation

```bash
git clone https://github.com/deyman12/crypto-forensics-lab.git
cd crypto-forensics-lab
python3 main.py doctor   # verifies every registered script exists and parses
```

Expected doctor output (abridged):

```text
OK   25/25 registered scripts present and parsing
OK   Verification tests present: tests/test_lab.py
```

## The 60-second tour

```bash
python3 main.py list                 # everything in the lab, with runtimes
python3 main.py run 00               # keyspace math — instant, start here
python3 main.py run 01               # crack 5 synthetic weak wallets in ~3 s
python3 main.py suite quick          # 7 fast experiments end to end
```

If you only ever run three things, run those. They establish
the lab's central claim in under a minute: weak wallets fall
instantly, and the math says normal ones do not.

## The unified CLI

`main.py` is the single entry point. It never reimplements an
experiment — it launches the same scripts you could run
directly, streams their output live, and reports status and
elapsed time.

### Interactive menu

```bash
python3 main.py          # or: python3 main.py menu
```

The menu lets you browse by category, search by keyword,
inspect an entry's details, run it, run a suite, or run the
doctor check.

### Scriptable commands

| Command | Purpose |
|---|---|
| `list` | List all 25 registered entries with runtime labels |
| `info <id>` | Details for one entry: purpose, path, runtime |
| `search <text>` | Search ids, titles, and descriptions |
| `run <id>` | Run one experiment or platform |
| `suite <profile>` | Run a suite: `quick`, `core`, or `all` |
| `doctor` | Verify the registry against the files on disk |

### Entry ids

Ids are forgiving: `3`, `03`, `14-b`, `14B`, and `05b` all
resolve. The registry has three families of ids:

- **Experiments** — `00` to `16`
- **Companions** — `03b` (entropy audit), `05b` (two-word
  timing), `14b` (hunter tournament)
- **Flagship platforms** — `F1` to `F5`

### Passing arguments to an experiment

Everything after `--` goes to the experiment untouched:

```bash
python3 main.py run 00 -- --bits 71 --rate 150000000000
python3 main.py run 05b -- --full        # complete Stage B (long)
```

### Long runs and confirmations

Entries labelled `long` ask for confirmation in interactive
use. In scripts, pass `--yes` or the run is refused:

```bash
python3 main.py run F1 --yes             # ~2-3 minutes
python3 main.py run 16 --dry-run         # show what would run, run nothing
```

### JSON output

`list`, `info`, `search`, and `doctor` accept `--json` for
machine-readable output:

```bash
python3 main.py list --json | python3 -m json.tool | head -30
```

## Running things directly

Every experiment is a standalone script; the CLI is a
convenience, not a requirement.

```bash
# One experiment
python3 experiments/01-weak-wallet-simulator/simulator.py

# One flagship platform
python3 -m platforms.signature_forensics.run

# The shared-library demos live inside each platform's run.py
```

Direct runs behave identically to CLI runs — the CLI streams
the same output.

## Suites

| Profile | Contents | Typical wall time |
|---|---|---|
| `quick` | 00, 01, 02, 04, 09, 12, 16 | ~5 seconds |
| `core` | quick + 03, 05, 07, 08, 10, 11 | ~1 minute |
| `all` | every registry entry in order | ~10 minutes |

```bash
python3 main.py suite quick --yes
```

## Tests

```bash
python3 tests/test_lab.py
```

The suite covers the cryptographic primitives against public
test vectors (SegWit and Taproot addresses byte-exact), every
experiment's headline claim, and every flagship platform's
current behaviour — including the negative results (batch
inversion's 0.99x, the shaped jump table's non-advantage), so
a regression that "improves" a number dishonestly fails CI.

Expect ~90 seconds on an idle machine; longer if the machine
is busy.

## How long things take

Runtimes below are measured on the lab's development machine
(pure Python — your numbers will differ, the ratios are the
point).

| Entry | Label | Measured |
|---|---|---|
| Experiments 00, 02, 09, 12 | fast | under 2 s each |
| Experiment 03 (Randstorm replay) | medium | ~18 s |
| Experiment 05 (one-word recovery) | medium | ~4 s |
| Experiment 05b Stage A | medium | ~4 s (fast filter) |
| Experiment 13 (HNP, naive LLL) | long | ~13-29 s |
| Experiment 14/14b/15 | long | 30 s - 2 min |
| F1 Signature Forensics | long | ~2-3 min |
| F2 Entropy Observatory | long | ~50 s |
| F3 Interval Lab | medium | ~10 s |
| F4 Recovery Workbench | medium | ~25 s |
| F5 Adversarial Economics | long | ~1 min |
| Full two-word Stage B (`full_stageb.py`) | background job | 29.5 min (measured, completed) |

## Troubleshooting

- **`ModuleNotFoundError: No module named 'labcore'`** — run
  from the repository root, or through `main.py`, which sets
  the paths up for you.
- **The CLI looks plain** — `rich` is not installed. Install
  it, or accept the plain-text fallback; behaviour is
  identical.
- **A long run was refused in a script** — add `--yes`.
- **Experiment 13 seems slow** — it is: it keeps the naive,
  textbook LLL on purpose as a historical record. The fast
  incremental LLL lives in Flagship 1 (`fastlattice.py`) and
  solves the same instance ~33x faster.
- **Numbers differ slightly between runs** — Monte Carlo
  experiments (08, 14b, 16, F5) use seeded randomness for
  their headline figures; unseeded demos vary within the
  intervals published in Flagship 5's `bootstrap.py`.

## Where to go next

- [Architecture](architecture.md) — how `labcore`, the
  experiments, and the platforms fit together.
- [Experiments index](experiments/index.md) — every
  experiment, what it proves, and its measured results.
- [Flagship platforms](platforms.md) — the five deep platforms
  built on the shared core.
- [Limitations & scope](limitations.md) — what this lab
  deliberately does not do, and where its numbers stop being
  meaningful.
