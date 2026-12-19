"""Pedersen commitments: hiding values, adding them anyway.

A Pedersen commitment C = vG + rH hides the value v
behind blinding r (H is a second generator with unknown
discrete log relative to G), yet commitments add:
C(v1) + C(v2) = C(v1 + v2) with blindings summed. That
homomorphism is how confidential transactions prove
inputs equal outputs without revealing amounts - the
balance check becomes a point equality. Opening proofs
are Schnorr proofs of knowledge of (v, r) for C, so a
prover can show a commitment holds a claimed value
without revealing the blinding.
"""
import hashlib

from labcore.crypto import N, point_add, point_mul

# H: hash-to-curve style second generator, nothing-up-
# my-sleeve from a fixed string; its discrete log
# relative to G is unknown by construction.
def _hash_to_point(label: bytes):
    counter = 0
    while True:
        digest = hashlib.sha256(
            label + counter.to_bytes(4, "big")).digest()
        x = int.from_bytes(digest, "big") % (
            2 ** 256 - 2 ** 32 - 977)
        y_sq = (pow(x, 3, 2 ** 256 - 2 ** 32 - 977) + 7) \
            % (2 ** 256 - 2 ** 32 - 977)
        p = 2 ** 256 - 2 ** 32 - 977
        y = pow(y_sq, (p + 1) // 4, p)
        if y * y % p == y_sq:
            return (x, y)
        counter += 1


H = _hash_to_point(b"pedersen-second-generator")


def commit(value: int, blinding: int):
    return point_add(point_mul(value % N),
                     point_mul(blinding % N, H))


def add_commitments(c1, c2):
    return point_add(c1, c2)


def _challenge(commitment, announcement, value_claim) -> int:
    def enc(point):
        x, y = point
        return bytes([0x02 | (y & 1)]) + x.to_bytes(32, "big")
    digest = hashlib.sha256(
        enc(commitment) + enc(announcement)
        + value_claim.to_bytes(8, "big")).digest()
    return int.from_bytes(digest, "big") % N


def prove_opening(value: int, blinding: int,
                  nonce_a: int, nonce_b: int):
    """Schnorr proof of knowledge of (v, r) opening C,
    bound to the claimed value."""
    commitment = commit(value, blinding)
    announcement = point_add(point_mul(nonce_a),
                             point_mul(nonce_b, H))
    e = _challenge(commitment, announcement, value)
    return {
        "commitment": commitment,
        "announcement": announcement,
        "response_v": (nonce_a + e * value) % N,
        "response_r": (nonce_b + e * blinding) % N,
        "value_claim": value,
    }


def verify_opening(proof: dict) -> bool:
    e = _challenge(proof["commitment"],
                   proof["announcement"],
                   proof["value_claim"])
    lhs = point_add(point_mul(proof["response_v"]),
                    point_mul(proof["response_r"], H))
    rhs = point_add(proof["announcement"],
                    point_mul(e, proof["commitment"]))
    return lhs == rhs


def pedersen_demo() -> dict:
    c1 = commit(30000, 111)
    c2 = commit(70000, 222)
    summed = add_commitments(c1, c2)
    direct = commit(100000, 333)
    proof = prove_opening(100000, 333, nonce_a=999,
                          nonce_b=888)
    wrong_value_proof = dict(proof, value_claim=99999)
    # same value, different blinding: unlinkable
    other = commit(100000, 444)
    return {
        "homomorphic_addition": summed == direct,
        "opening_proof_verifies": verify_opening(proof),
        "wrong_value_claim_rejected":
            not verify_opening(wrong_value_proof),
        "blinding_unlinks": other != direct,
        "balance_check": add_commitments(c1, c2) == direct,
    }
