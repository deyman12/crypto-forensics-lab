"""BLS aggregate signatures and the rogue-key attack.

Aggregating BLS signatures over BLS12-381: many
signers, one signature point, verification by pairing
against the sum of public keys. Without proof of
possession at key registration, an attacker registers
a rogue key cancelling the victim's and forges an
aggregate alone - demonstrated here with real
pairings. Proof of possession (signing your own
public key) blocks registration of such keys.
"""
import secrets

from platforms.signature_forensics.round_105.bbs_signatures import (
    hash_to_g1)
from platforms.signature_forensics.bls12_381 import (
    FP, FP2, G2_GENERATOR, R_ORDER, fp12_mul, pairing,
    point_add, point_mul)

R = R_ORDER


def g1_mul(scalar, point):
    return point_mul(FP, scalar % R, point, 4)


def g1_add(p, q):
    if p is None:
        return q
    if q is None:
        return p
    return point_add(FP, p, q, 4)


def g2_mul(scalar, point=G2_GENERATOR):
    return point_mul(FP2, scalar % R, point, (4, 4))


def g2_add(p, q):
    return point_add(FP2, p, q, (4, 4))


def aggregate_verify(publics, message, aggregate_sig):
    total_public = publics[0]
    for public in publics[1:]:
        total_public = g2_add(total_public, public)
    left = pairing(aggregate_sig, G2_GENERATOR)
    right = pairing(hash_to_g1(message), total_public)
    return left == right


def aggregate_rogue_demo() -> dict:
    message = b"block 12345"
    secrets_list = [secrets.randbelow(R - 1) + 1
                    for _ in range(4)]
    publics = [g2_mul(s) for s in secrets_list]
    message_point = hash_to_g1(message)
    aggregate_sig = None
    for secret in secrets_list:
        aggregate_sig = g1_add(
            aggregate_sig, g1_mul(secret, message_point))
    honest_ok = aggregate_verify(publics, message,
                                 aggregate_sig)
    # rogue key attack: attacker key = a*G2 - victim_pub
    victim_secret = secrets_list[0]
    attacker_secret = secrets.randbelow(R - 1) + 1
    rogue_public = g2_add(
        g2_mul(attacker_secret),
        g2_mul(-victim_secret))
    # attacker alone signs; aggregate of victim+rogue
    # public keys is attacker_secret*G2, so it verifies
    forged_sig = g1_mul(attacker_secret, message_point)
    rogue_ok = aggregate_verify(
        [publics[0], rogue_public], message, forged_sig)
    # proof of possession: rogue key holder cannot sign
    # their own public key (they do not know its secret:
    # attacker_secret - victim_secret)
    pop_message = b"proof-of-possession"
    pop_sig = g1_mul(attacker_secret,
                     hash_to_g1(pop_message))
    pop_valid = aggregate_verify(
        [rogue_public], pop_message, pop_sig)
    return {
        "signers": 4,
        "honest_aggregate_verifies": honest_ok,
        "rogue_key_forgery_verifies": rogue_ok,
        "rogue_proof_of_possession_valid": pop_valid,
    }
