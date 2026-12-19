"""Private set intersection: common items, nothing else.

Two parties find which elements they share without
revealing the rest of their sets. Diffie-Hellman PSI:
hash each element to a curve point, raise to your
secret, exchange, raise again - both sides end with
H(x)^(ab) for every element, and matching values mark
the intersection. Non-matching elements are random
points that reveal nothing. Contact discovery and
private audience measurement run on this idea.
"""
import hashlib

from labcore.crypto import point_mul
from platforms.signature_forensics.round_051.pedersen import (
    _hash_to_point)


def _enc(point) -> bytes:
    x, y = point
    return bytes([0x02 | (y & 1)]) + x.to_bytes(32, "big")


def _blind(elements: list, secret: int) -> dict:
    return {element: point_mul(
        secret, _hash_to_point(element.encode()))
        for element in elements}


def psi(alice_set: list, bob_set: list,
        alice_secret: int, bob_secret: int) -> set:
    alice_blinded = _blind(alice_set, alice_secret)
    bob_blinded = _blind(bob_set, bob_secret)
    # each side raises the other's blinded points
    alice_double = {_enc(point_mul(bob_secret, point))
                    for point in alice_blinded.values()}
    bob_double = {_enc(point_mul(alice_secret, point))
                  for point in bob_blinded.values()}
    common_values = alice_double & bob_double
    # map back through alice's own double-blinded values
    intersection = set()
    for element, point in alice_blinded.items():
        if _enc(point_mul(bob_secret, point)) \
                in common_values:
            intersection.add(element)
    return intersection


def psi_demo() -> dict:
    alice = ["alice@example.com", "bob@example.com",
             "carol@example.com", "dave@example.com"]
    bob = ["carol@example.com", "erin@example.com",
           "alice@example.com", "frank@example.com"]
    result = psi(alice, bob, 111, 222)
    disjoint = psi(["a"], ["b"], 111, 222)
    return {
        "intersection": sorted(result),
        "intersection_correct": result == {
            "alice@example.com", "carol@example.com"},
        "disjoint_empty": disjoint == set(),
    }
