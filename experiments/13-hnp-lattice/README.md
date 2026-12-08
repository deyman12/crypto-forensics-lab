# Experiment 13 — Hidden Number Problem: biased nonces meet a lattice

Run:

```bash
python3 hnp_lattice.py   # ~30 seconds: exact Fraction LLL, dimension 8
```

The deepest attack in this lab, and the executable form of
report section 10.3:

- The lab signer never reuses a nonce (Experiment 02's algebra
  does not apply) — but every nonce is **small**: drawn below
  2^128, so the top half of every nonce is always zero.
- Each signature gives `k = t·d + u (mod n)` with `t`, `u`
  computable from public data and the unknown `k` known to be
  small. Six signatures are 6 × 128 = 768 bits of structural
  constraint on a 256-bit secret.
- The constraint system is embedded as a lattice whose unusually
  short vector encodes all six nonces plus the key. An exact LLL
  implementation (Fraction arithmetic, written for this lab, no
  dependencies) reduces the basis in ~30 seconds; the key is
  extracted from a reduced row and **verified against every
  signature** — near-miss short vectors fail verification, the
  true row is self-certifying. The recovered key re-derives the
  signer's address exactly.

Scaling honesty: production HNP work (the nonce-bias literature
behind scanner labels like "Short Nonce (Lattice)") uses
fpylll/SageMath with BKZ reduction, dozens to hundreds of
signatures, and much smaller biases. This teaching version uses
a large bias and few signatures so pure Python finishes. The
gradient is the lesson: shrink the known part of each nonce and
the attack needs more signatures and stronger reduction; remove
the bias entirely (RFC 6979 deterministic nonces, proper RNG)
and no feasible number of signatures suffices.
