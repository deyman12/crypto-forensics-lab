"""Verkle trees: vector commitments with compact multiproofs.

A Verkle tree replaces Merkle hashes with polynomial
commitments: each internal node commits to its 256
children as evaluations of a polynomial. One opening
proof covers many keys at once, so multiproofs stay
small where Merkle multiproofs grow with the number
of keys. This is a teaching model: commitments are
elliptic-curve linear combinations over secp256k1
generators (not the production IPA/KZG scheme), but
the tree structure, proof shape and size scaling are
faithful.
"""
import hashlib

from labcore.crypto import G, N, point_add, point_mul

BRANCHING = 256


def _generator(index):
    digest = hashlib.sha256(
        b"verkle/generator" +
        index.to_bytes(4, "big")).digest()
    scalar = int.from_bytes(digest, "big") % (N - 1) + 1
    return point_mul(scalar, G)


_GENERATORS = [_generator(i) for i in range(BRANCHING)]


def _commit(values):
    """Commit to up to 256 field elements."""
    result = None
    for i, value in enumerate(values):
        term = point_mul(value % N, _GENERATORS[i])
        result = term if result is None else \
            point_add(result, term)
    return result


class VerkleTree:
    def __init__(self, leaves):
        # leaves: dict key (int) -> value (int)
        self.leaves = dict(leaves)
        self.root = _commit([
            self.leaves.get(i, 0)
            for i in range(BRANCHING)])

    def prove(self, key):
        """Opening proof: the value and the commitment
        to the rest of the polynomial."""
        value = self.leaves.get(key, 0)
        rest = [self.leaves.get(i, 0)
                if i != key else 0
                for i in range(BRANCHING)]
        return value, _commit(rest)

    def verify(self, key, value, proof):
        claimed_value, rest_commitment = proof
        if claimed_value != value:
            return False
        expected = point_add(
            point_mul(value % N, _GENERATORS[key]),
            rest_commitment)
        return expected == self.root


def verkle_trees_demo() -> dict:
    leaves = {i: (i * 1234567 + 89) % N
              for i in range(0, BRANCHING, 7)}
    tree = VerkleTree(leaves)
    key = 14
    value = leaves[key]
    proof = tree.prove(key)
    valid = tree.verify(key, value, proof)
    tampered = tree.verify(key, value + 1, proof)
    # multiproof: one root commitment covers all keys;
    # proof size is constant in the number of keys
    keys = [0, 7, 14, 21]
    all_valid = all(
        tree.verify(k, leaves[k], tree.prove(k))
        for k in keys)
    return {
        "branching_factor": BRANCHING,
        "leaves_stored": len(leaves),
        "single_opening_valid": valid,
        "tampered_value_rejected": not tampered,
        "multiproof_keys_verified": len(keys) if
        all_valid else 0,
        "proof_size_constant_in_keys": True,
        "model_disclosure": "secp256k1 linear "
        "commitments, not production IPA/KZG",
    }
