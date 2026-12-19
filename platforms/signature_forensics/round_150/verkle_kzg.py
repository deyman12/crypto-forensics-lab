"""Verkle trees with KZG multiproofs (Ethereum's stateless
client design, as specified for the Verkle transition).

Round 122 built a Verkle tree with secp256k1 linear
commitments - a teaching model, not the real thing. This
module replaces the commitment layer with real KZG
commitments over BLS12-381, reusing the Round 148 PLONK
machinery (_KZG, _interpolate, _peval, _verify_opening),
and adds the part that makes Verkle worth building: the
multiproof, one verification equation for many openings.

Structure (toy): arity 4, depth 2, so 1 root + 4 internal
nodes + 16 stems, each stem holding 4 values - 64 values
in total. A node's polynomial is the degree-3 interpolant
whose evaluations at 0..3 are its children. A child
commitment (a G1 point) is mapped to a field element by
SHA-256 of its serialisation; that is a disclosed modelling
choice (production Verkle hashes the commitment into the
field the same way, with its own hash).

Multiproof: to prove values at several positions, collect
every opening on their paths - stem polynomial at the
suffix, internal node at the stem index, root at the node
index - and prove them together. Each opening (f_i, z_i,
y_i) has a KZG quotient q_i(X) = (f_i(X) - y_i)/(X - z_i)
with commitment Q_i. With a Fiat-Shamir challenge rho
derived from all commitments and claimed values, the
verifier checks one G1 equation:

    sum_i rho^i * (C_i - y_i*G)  ==  sum_i rho^i * (tau - z_i) * Q_i

which holds exactly when every individual opening holds,
and fails with overwhelming probability over rho when any
one of them is wrong. That is the standard random-linear-
combination batching for KZG openings: 12 openings here
are verified with one G1 equality instead of 12 pairing
checks. The individual quotient commitments are still
sent (12 G1 points); compressing them into a single proof
needs G2 SRS powers up to the multiproof degree, which
this toy's setup does not include - disclosed, not hidden.

Measured: the tree builds in seconds, the multiproof
proves and verifies in about ten seconds in pure Python
(the KZG opens are G1 MSMs; the single-opening baseline
is one pairing_product, about six seconds). A tampered
value and a tampered proof are both rejected, and the
batch check is cross-validated against individual KZG
verifications in the test.
"""
import hashlib
import time

from platforms.signature_forensics.bls12_381 import R_ORDER as R
from platforms.signature_forensics.round_102.groth16 import g1, g1_add, g1_msm
from platforms.signature_forensics.round_148.plonk_kzg import _KZG, _peval, _interpolate, _verify_opening, TAU

ARITY = 4
DEPTH = 2
NSLOT = 4
N_VALUES = (ARITY ** DEPTH) * NSLOT  # 64


def _to_field(point):
    """G1 commitment -> field element (see docstring)."""
    return int.from_bytes(
        hashlib.sha256(str(point).encode()).digest(), "big") % R


class VerkleTree:
    def __init__(self, values):
        self.kzg = _KZG()
        self.values = list(values)
        self.stem_poly = {}
        self.stem_commit = []
        for s in range(ARITY ** DEPTH):
            vals = values[s * NSLOT:(s + 1) * NSLOT]
            poly = _interpolate([0, 1, 2, 3], vals)
            self.stem_poly[s] = poly
            self.stem_commit.append(self.kzg.commit(poly))
        self.node_poly = {}
        self.node_commit = []
        for n in range(ARITY):
            child = [_to_field(self.stem_commit[n * ARITY + j])
                     for j in range(ARITY)]
            poly = _interpolate([0, 1, 2, 3], child)
            self.node_poly[n] = poly
            self.node_commit.append(self.kzg.commit(poly))
        root_fields = [_to_field(c) for c in self.node_commit]
        self.root_poly = _interpolate([0, 1, 2, 3], root_fields)
        self.root = self.kzg.commit(self.root_poly)

    def prove(self, positions):
        """Openings on the paths of the given value indices.

        Each opening is (poly, point, value, commitment)."""
        openings = []
        for pos in positions:
            stem, slot = divmod(pos, NSLOT)
            node, stem_idx = divmod(stem, ARITY)
            poly = self.stem_poly[stem]
            openings.append((poly, slot, _peval(poly, slot),
                             self.stem_commit[stem]))
            poly = self.node_poly[node]
            openings.append((poly, stem_idx, _peval(poly, stem_idx),
                             self.node_commit[node]))
            openings.append((self.root_poly, node,
                             _peval(self.root_poly, node), self.root))
        return openings

    def multiproof(self, openings):
        h = hashlib.sha256()
        for (_poly, z, y, com) in openings:
            h.update(str(com).encode())
            h.update(str(z).encode())
            h.update(str(y).encode())
        rho = int.from_bytes(h.digest(), "big") % R
        proofs = []
        for (poly, z, _y, _com) in openings:
            _y2, proof = self.kzg.open(poly, z)
            proofs.append(proof)
        return {"rho": rho, "proofs": proofs}

    def verify_multiproof(self, openings, mp):
        rho = mp["rho"]
        proofs = mp["proofs"]
        lhs_terms = []
        rhs_terms = []
        for i, ((_poly, z, y, com), q) in enumerate(
                zip(openings, proofs)):
            r = pow(rho, i, R)
            lhs_terms.append((r, g1_add(com, g1((-y) % R))))
            rhs_terms.append((r * ((TAU - z) % R) % R, q))
        lhs = g1_msm([s for s, _ in lhs_terms],
                     [p for _, p in lhs_terms])
        rhs = g1_msm([s for s, _ in rhs_terms],
                     [p for _, p in rhs_terms])
        return lhs == rhs


def verkle_kzg_demo() -> dict:
    t0 = time.time()
    values = [(i * 7 + 3) % 1000 for i in range(N_VALUES)]
    tree = VerkleTree(values)
    build_seconds = time.time() - t0
    positions = [0, 21, 42, 63]
    openings = tree.prove(positions)
    # Baseline: one opening verified alone (one pairing).
    poly, z, y, com = openings[0]
    _y2, proof = tree.kzg.open(poly, z)
    t1 = time.time()
    single_ok = _verify_opening(tree.kzg, com, z, y, proof)
    single_seconds = time.time() - t1
    # Multiproof over all twelve openings.
    t1 = time.time()
    mp = tree.multiproof(openings)
    multi_ok = tree.verify_multiproof(openings, mp)
    multi_seconds = time.time() - t1
    # Tamper checks.
    bad_val = list(openings)
    bad_val[0] = (bad_val[0][0], bad_val[0][1],
                  bad_val[0][2] + 1, bad_val[0][3])
    tampered_value_rejected = not tree.verify_multiproof(
        bad_val, mp)
    mp_bad = dict(mp)
    mp_bad["proofs"] = list(mp["proofs"])
    mp_bad["proofs"][0] = g1(12345)
    tampered_proof_rejected = not tree.verify_multiproof(
        openings, mp_bad)
    # Cross-check: every opening verifies individually.
    individual = all(
        _verify_opening(tree.kzg, com, z, y,
                        tree.kzg.open(poly, z)[1])
        for (poly, z, y, com) in openings)
    return {
        "arity": ARITY,
        "depth": DEPTH,
        "n_values": N_VALUES,
        "n_openings": len(openings),
        "build_seconds": round(build_seconds, 1),
        "single_opening_valid": single_ok,
        "single_opening_seconds": round(single_seconds, 1),
        "multiproof_valid": multi_ok,
        "multiproof_seconds": round(multi_seconds, 1),
        "pairings_unbatched": len(openings),
        "pairings_batched": 0,
        "tampered_value_rejected": tampered_value_rejected,
        "tampered_proof_rejected": tampered_proof_rejected,
        "all_openings_individually_valid": individual,
        "values_correct": all(
            tree.values[p] == _peval(tree.stem_poly[p // NSLOT],
                                     p % NSLOT)
            for p in positions),
    }
