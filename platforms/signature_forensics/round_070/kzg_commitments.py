"""KZG polynomial commitments: commit once, open anywhere.

Commit to a polynomial p with one group element
C = p(tau)G from a trusted setup of powers of tau.
Opening at point z with value y gives a quotient
polynomial q = (p - y)/(X - z) and proof q(tau)G;
verification is one pairing equation. Constant-size
commitments and proofs regardless of degree - the
engine under PLONK and Ethereum's blob data
availability (EIP-4844). Modeled in exponent form:
the setup secret tau is explicit here, which in
production must be destroyed (the ceremony).
"""
from platforms.signature_forensics.round_068.pairings import ORDER, G1Point, G2Point, pairing

TAU = 0x7A11  # toxic waste: must be destroyed in reality


def evaluate(coeffs: list, x: int) -> int:
    return sum(c * pow(x, i, ORDER)
               for i, c in enumerate(coeffs)) % ORDER


def commit(coeffs: list) -> G1Point:
    return G1Point(evaluate(coeffs, TAU))


def open_at(coeffs: list, z: int):
    y = evaluate(coeffs, z)
    # synthetic division of (p(X) - y) by (X - z)
    shifted = list(coeffs)
    shifted[0] = (shifted[0] - y) % ORDER
    quotient = [0] * (len(coeffs) - 1)
    carry = 0
    for i in range(len(coeffs) - 1, 0, -1):
        carry = (shifted[i] + carry) % ORDER
        quotient[i - 1] = carry
        carry = carry * z % ORDER
    proof = G1Point(evaluate(quotient, TAU))
    return y, proof


def verify(commitment: G1Point, z: int, y: int,
           proof: G1Point) -> bool:
    # e(C - yG, G2) == e(proof, (tau - z)G2)
    left = pairing(G1Point(commitment.exponent - y),
                   G2Point(1))
    right = pairing(proof, G2Point(TAU - z))
    return left == right


def kzg_demo() -> dict:
    coeffs = [5, 1, 0, 1]  # x^3 + x + 5
    commitment = commit(coeffs)
    y, proof = open_at(coeffs, 3)
    return {
        "value_at_3": y,
        "opening_verifies": verify(commitment, 3, y, proof),
        "wrong_value_rejected":
            not verify(commitment, 3, y + 1, proof),
        "commitment_size_points": 1,
        "proof_size_points": 1,
    }
