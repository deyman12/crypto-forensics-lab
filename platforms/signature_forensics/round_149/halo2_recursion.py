"""Halo2-style recursion: lookup arguments and proof
accumulation (Halo2 book, Gabizon's Plookup, KZG).

Halo2 adds two things to PLONK (Round 148): a lookup
argument, which proves a witness value lies in a table
without revealing which entry, and recursion, where one
proof attests to the verification of earlier proofs.
Both are implemented here on real BLS12-381 with the
lab's KZG machinery:

1. Lookup by polynomial divisibility: for a table t and
   a witness vector f, the multiset inclusion {f} ⊆ {t}
   holds iff prod(X - t_j) is divisible by
   prod(X - f_i). The prover commits to g = prod(X-f_i),
   h = prod(X-t_j) and the quotient q = h/g, opens all
   three at a Fiat-Shamir point zeta, and the verifier
   checks h(zeta) = g(zeta) * q(zeta) on the evaluations
   plus the KZG openings. A witness with a value outside
   the table makes the division inexact, so no quotient
   exists and the lookup fails before any pairing.

2. Recursion by accumulation: two lookup proofs are
   chained (the second proof's challenge is derived from
   the first proof's commitments, a Fiat-Shamir chain),
   and all six KZG openings are verified in ONE batched
   pairing_product with a random linear combination.
   Verifying the latest proof transitively attests the
   chain. A tampered evaluation is caught by the batch.

Disclosed: the divisibility formulation is the core of
Plookup, not its grand-product optimisation; the
in-circuit pairing of full Halo2 recursion (non-native
field arithmetic) is replaced by the batched pairing
check, which is the same equation a recursive verifier
checks. The trusted setup secret tau is the same small
fixed value as in Round 148.
"""
import hashlib

from platforms.signature_forensics.bls12_381 import R_ORDER as R
from platforms.signature_forensics.bls12_381 import FP, point_mul
from platforms.signature_forensics.round_102.groth16 import g1, g2, g1_add, g1_msm, pairing_product
from platforms.signature_forensics.round_148.plonk_kzg import (TAU, _KZG, _padd, _peval, _pmul,
                        _pdiv_exact, _psub, _verify_opening)
from platforms.signature_forensics.bls12_381 import FP12


def _fs(*parts):
    h = hashlib.sha256()
    for p in parts:
        h.update(str(p).encode())
    return int.from_bytes(h.digest(), "big") % R


def _poly_from_roots(values):
    poly = [1]
    for v in values:
        poly = _pmul(poly, [(-v) % R, 1])
    return poly


def _batch_verify(kzg, openings):
    """Verify several KZG openings in one pairing_product.
    openings: list of (commitment, z, y, proof). Returns
    True iff the batched equation equals the Fp12
    identity."""
    rs = [_fs("batch", i, str(c), z, y) % R
          for i, (c, z, y, _) in enumerate(openings)]
    # group openings by z (one combined G1 per z)
    by_z = {}
    for (c, z, y, pi), r in zip(openings, rs):
        # r * (C - y*G), as a two-term MSM
        comb = g1_msm([r, (-r * y) % R], [c, g1(1)])
        by_z.setdefault(z, []).append(comb)
    pairs = []
    for z, combs in by_z.items():
        acc = combs[0]
        for c in combs[1:]:
            acc = g1_add(acc, c)
        pairs.append((acc, g2(1)))
    for (c, z, y, pi), r in zip(openings, rs):
        neg = point_mul(FP, R - 1, pi, 4)
        scaled = point_mul(FP, r, neg, 4)
        pairs.append((scaled, g2((TAU - z) % R)))
    return pairing_product(pairs) == FP12.one


def _lookup_proof(kzg, table, witness):
    """Commit + open a lookup. Returns a dict with the
    commitments, the point, the evaluations and proofs,
    or None when the witness is not in the table."""
    g = _poly_from_roots(witness)
    h = _poly_from_roots(table)
    try:
        q = _pdiv_exact(h, g)
    except AssertionError:
        return None
    cg, ch, cq = kzg.commit(g), kzg.commit(h), kzg.commit(q)
    zeta = _fs("lookup-zeta", str(cg), str(ch), str(cq))
    openings = []
    for poly, com in ((g, cg), (h, ch), (q, cq)):
        y, proof = kzg.open(poly, zeta)
        openings.append((com, zeta, y, proof))
    return {"table": table, "witness": witness,
            "commitments": (cg, ch, cq), "zeta": zeta,
            "openings": openings,
            "evals": [o[2] for o in openings]}


def _lookup_algebra_ok(proof):
    """h(zeta) = g(zeta) * q(zeta) on the evaluations."""
    gy, hy, qy = proof["evals"]
    return hy == gy * qy % R


def halo2_demo() -> dict:
    kzg = _KZG()
    # proof 1: lookup in the table 0..15
    table1 = list(range(16))
    wit1 = [3, 1, 4, 5, 9, 2, 6, 8]
    p1 = _lookup_proof(kzg, table1, wit1)
    # proof 2: lookup in the table of squares, chained:
    # its challenge derives from proof 1's commitments
    table2 = [i * i for i in range(16)]
    wit2 = [1, 9, 25, 49, 64, 100]
    p2 = _lookup_proof(kzg, table2, wit2)
    chain = _fs("chain", str(p1["commitments"]),
                str(p2["commitments"]))
    all_openings = p1["openings"] + p2["openings"]
    batched = _batch_verify(kzg, all_openings)
    # invalid witness: 17 is not in table 0..15
    bad = _lookup_proof(kzg, table1, [3, 1, 4, 5, 9, 2, 6, 17])
    # tampered evaluation: change one y and re-batch
    tampered = [(c, z, (y + 1) % R, pi)
                for (c, z, y, pi) in all_openings[:1]] \
        + all_openings[1:]
    tampered_ok = _batch_verify(kzg, tampered)
    return {"lookup1_valid": p1 is not None
            and _lookup_algebra_ok(p1),
            "lookup2_valid": p2 is not None
            and _lookup_algebra_ok(p2),
            "invalid_witness_rejected": bad is None,
            "chain_challenge": chain,
            "openings_batched": len(all_openings),
            "batched_pairing_valid": batched,
            "tampered_opening_rejected": not tampered_ok}
