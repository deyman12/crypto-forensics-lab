"""BLS signatures and aggregation.

BLS: secret x, public xG2, signature x*H(m) in G1.
Verification is one pairing equation:
e(sig, G2) = e(H(m), pub). Signatures add: a thousand
validators' signatures on the same block aggregate
into one point verified against the sum of public
keys - Ethereum's consensus layer runs on exactly
this. Rogue-key attacks are stopped by proof of
possession at registration. Modeled on the exponent-
form pairing of the previous module; production uses
BLS12-381.
"""
import hashlib

from platforms.signature_forensics.round_068.pairings import ORDER, G1Point, G2Point, pairing


def hash_to_g1(message: bytes) -> G1Point:
    digest = hashlib.sha256(message).digest()
    return G1Point(int.from_bytes(digest, "big") % ORDER)


def bls_sign(secret: int, message: bytes) -> G1Point:
    return hash_to_g1(message).scale(secret)


def bls_verify(pub: G2Point, message: bytes,
               signature: G1Point) -> bool:
    return pairing(signature, G2Point(1)) == pairing(
        hash_to_g1(message), pub)


def aggregate(signatures: list) -> G1Point:
    total = G1Point(0)
    for signature in signatures:
        total = total + signature
    return total


def bls_demo() -> dict:
    secrets = [1000 + i for i in range(100)]
    pubs = [G2Point(s) for s in secrets]
    message = b"block 12345"
    signatures = [bls_sign(s, message) for s in secrets]
    agg_sig = aggregate(signatures)
    agg_pub = G2Point(sum(secrets) % ORDER)
    agg_ok = bls_verify(agg_pub, message, agg_sig)
    single_ok = bls_verify(pubs[0], message, signatures[0])
    wrong_message = bls_verify(agg_pub, b"block 99999",
                               agg_sig)
    # rogue key: attacker registers pub cancelling a
    # victim's, then aggregates alone - proof of
    # possession is the standard defense, noted here
    return {
        "validators": len(secrets),
        "single_verifies": single_ok,
        "aggregate_verifies": agg_ok,
        "wrong_message_rejected": not wrong_message,
        "aggregate_size_points": 1,
    }
