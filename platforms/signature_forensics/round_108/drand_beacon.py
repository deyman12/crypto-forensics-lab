"""drand-style threshold BLS randomness beacon.

A dealer Shamir-shares a BLS secret among n nodes;
any t of them produce partial signatures on the round
number, combined by Lagrange interpolation into one
BLS signature anyone can verify against the group
public key. The beacon output is the hash of that
signature: unpredictable before t partials exist,
deterministic and publicly verifiable after.

Dealer-based setup here; production drand uses
distributed key generation. Hash-to-G1 is
try-and-increment with cofactor clearing.
"""
import hashlib
import secrets

from platforms.signature_forensics.bls12_381 import (
    FP, FP2, G2_GENERATOR, P_FIELD, R_ORDER,
    pairing_product, point_add, point_mul)
from platforms.signature_forensics.round_105.bbs_signatures import (
    hash_to_g1)

R = R_ORDER


def round_point(round_number: int):
    return hash_to_g1(b"drand/round" +
                      round_number.to_bytes(8, "big"))


def setup(threshold: int, node_count: int):
    secret = secrets.randbelow(R - 1) + 1
    coefficients = [secret] + [
        secrets.randbelow(R) for _ in range(threshold - 1)]
    shares = {}
    for node in range(1, node_count + 1):
        value = 0
        for coeff in reversed(coefficients):
            value = (value * node + coeff) % R
        shares[node] = value
    group_public = point_mul(FP2, secret, G2_GENERATOR,
                             (4, 4))
    return shares, group_public


def partial_sign(share: int, round_number: int):
    return point_mul(FP, share, round_point(round_number),
                     4)


def lagrange_at_zero(nodes):
    coefficients = {}
    for node in nodes:
        numerator, denominator = 1, 1
        for other in nodes:
            if other == node:
                continue
            numerator = numerator * (-other) % R
            denominator = denominator * (node - other) % R
        coefficients[node] = numerator * pow(
            denominator, R - 2, R) % R
    return coefficients


def combine(partials: dict):
    coefficients = lagrange_at_zero(list(partials))
    result = None
    for node, partial in partials.items():
        term = point_mul(FP, coefficients[node], partial, 4)
        result = term if result is None else point_add(
            FP, result, term, 4)
    return result


def verify_beacon(group_public, round_number: int,
                  signature) -> bool:
    # e(sig, P2) == e(H(round), group_public)
    point = round_point(round_number)
    neg_sig = (signature[0], (-signature[1]) % P_FIELD)
    from platforms.signature_forensics.bls12_381 import FP12
    return pairing_product([
        (neg_sig, G2_GENERATOR),
        (point, group_public)]) == FP12.one


def beacon_output(signature) -> bytes:
    return hashlib.sha256(
        signature[0].to_bytes(48, "big") +
        signature[1].to_bytes(48, "big")).digest()


def drand_demo() -> dict:
    shares, group_public = setup(threshold=3, node_count=5)
    round_number = 424242
    partials = {node: partial_sign(shares[node],
                                   round_number)
                for node in (1, 3, 5)}
    signature = combine(partials)
    valid = verify_beacon(group_public, round_number,
                          signature)
    wrong_round = verify_beacon(group_public,
                                round_number + 1, signature)
    # a different quorum produces the identical signature
    partials2 = {node: partial_sign(shares[node],
                                    round_number)
                 for node in (2, 3, 4)}
    signature2 = combine(partials2)
    return {
        "threshold": "3-of-5",
        "beacon_valid": valid,
        "wrong_round_rejected": not wrong_round,
        "quorums_agree": signature == signature2,
        "output_bytes": len(beacon_output(signature)),
    }
