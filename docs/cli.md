---
layout: default
title: Unified CLI
---

# Unified CLI

The lab's experiments began as independent scripts. `main.py`
now wires all 25 registered entries into one terminal tool.

## Why a CLI

- The experiments are already terminal programs with streamed
  text output, so a CLI preserves their behavior exactly.
- It runs locally, over SSH, and in CI with no server, browser,
  build step, or port to manage.
- A registry-based launcher is easier to verify than a separate
  GUI state layer: one ID always maps to one script.
- Rich provides the polished interface — panels, tables,
  prompts, status colors, and summaries — while a plain-text
  fallback keeps the tool usable with no optional dependency.

## Install

- Requirements:
  - Python 3.10 or newer
  - Optional: Rich, for the full terminal interface
- Install Rich:
  - `python3 -m pip install -r requirements.txt`
- Check the installation:
  - `python3 main.py doctor`

## Interactive menu

Run:

```bash
python3 main.py
```

The menu can:

- browse the full registry
- search by concept or tag
- show one experiment's details
- run an experiment with its output streamed live
- run the quick suite
- run the installation doctor

## Scriptable commands

- List everything:
  - `python3 main.py list`
- Filter by category:
  - `python3 main.py list --category "Weak Entropy"`
- Inspect one entry:
  - `python3 main.py info 13`
- Search titles, descriptions, categories, scripts, and tags:
  - `python3 main.py search nonce`
- Run one experiment:
  - `python3 main.py run 02`
- Preview the exact command without running it:
  - `python3 main.py run 14 --dry-run`
- Confirm a long experiment in scripts or CI:
  - `python3 main.py run 15 --yes`
- Limit one run:
  - `python3 main.py run 15 --yes --timeout 300`
- Pass arguments through to an experiment after `--`:
  - `python3 main.py run 00 -- --bits 71 --speed 150000000000`
- Force plain text:
  - `python3 main.py --plain list`

## Suites

- `quick`
  - Experiments 00, 01, 02, 04, 09, 12, and 16
  - Intended as a fast end-to-end smoke path
- `core`
  - The main demonstrations without the longest population and
    discovery simulations
- `all`
  - Every registered primary and companion entry
  - Use `--keep-going` to continue after a failure

Examples:

```bash
python3 main.py suite quick --yes
python3 main.py suite core --yes
python3 main.py suite all --yes --keep-going
```

## Machine-readable output

These commands support JSON:

- `python3 main.py list --json`
- `python3 main.py info 13 --json`
- `python3 main.py search lattice --json`
- `python3 main.py doctor --json`

## Safety and runtime behavior

- Every registry entry points to an offline experiment using
  synthetic data, test vectors, or lab-created wallets.
- Long entries ask for confirmation in an interactive terminal.
- In non-interactive use, a long entry requires `--yes`.
- Each run streams output as it is produced and ends with a
  status and elapsed-time summary.
- A failed experiment returns its own non-zero exit status
  through the launcher.
