# Experiment 04 — Interval ECDLP (mini Bitcoin Puzzle)

Run:

```bash
python3 interval_solver.py
```

The lab creates its own puzzles — a key inside a known interval,
only the public key published — and solves them two ways:

- **BSGS (baby-step giant-step):** deterministic, about √width
  operations and √width memory. Used here up to a 30-bit interval.
- **Pollard's Kangaroo:** probabilistic herds with distinguished
  points, about √width operations and little memory. This is the
  algorithm family of Jean-Luc Pons' `Kangaroo` and RetiredCoder's
  `RCKangaroo`, which solved the real puzzle numbers whose public
  keys were exposed (#75, #80, …, #135).

The scaling law is the lesson: cost grows with the **square root**
of the interval. That shortcut exists *only* when the public key is
known and the interval is known. Puzzle #71 has a 2^70 interval and
no exposed public key, so the world is brute-forcing addresses
instead — and after years of pooled GPU work only ~1% of its range
was scanned by late 2026. Background:
`docs/RDK03-BEDAH-LENGKAP.md` Bagian 8.
