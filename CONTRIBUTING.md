# Contributing

This is a defensive research lab. Contributions are welcome when
they teach how wallet compromise works — and stay inside the lines
in [ETHICS.md](ETHICS.md).

## Ground rules

- Experiments must be runnable, self-contained, and honest about
  their simplifications. A result you cannot reproduce is a claim,
  not an experiment.
- Prefer primary sources: disclosures, CVEs, papers, specifications,
  on-chain records. Social-media screenshots are leads, not evidence.
- Keep documents as structured lists rather than wide tables where
  practical; they read better on mobile.
- No code whose purpose is finding or taking other people's funds.
  Pull requests adding mainnet scanners, funded-address target
  lists, or sweeping logic will be closed.

## Workflow

- Open an issue first for a new experiment (template provided).
- Run `python tests/test_lab.py` before submitting.
- CI runs the test suite on Python 3.10–3.12 for every push and PR.
