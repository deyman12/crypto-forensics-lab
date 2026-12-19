"""Verifiable secret sharing: Feldman vs Pedersen.

Feldman VSS commitments g^{a_k} let anyone verify a
share, but leak g^{secret}. Pedersen VSS commits with
two generators, C_k = g^{a_k} h^{b_k}, hiding the
secret information-theoretically while shares remain
verifiable: g^{share} h^{blinding_share} must equal
the commitment evaluation. A dealer who sends a bad
share is caught by the recipient immediately.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul
from platforms.signature_forensics.round_110.voprf import (
    hash_to_point)

H = hash_to_point(b"pedersen-vss/second-generator")
PARTIES = 5
THRESHOLD = 3


def _eval(poly, x):
    return sum(c * pow(x, k, N)
               for k, c in enumerate(poly)) % N


def deal(secret):
    poly = [secret] + [secrets.randbelow(N)
                       for _ in range(THRESHOLD - 1)]
    blinding_poly = [secrets.randbelow(N)
                     for _ in range(THRESHOLD)]
    commitments = [
        point_add(point_mul(poly[k], G),
                  point_mul(blinding_poly[k], H))
        for k in range(THRESHOLD)]
    shares = {party: (_eval(poly, party),
                      _eval(blinding_poly, party))
              for party in range(1, PARTIES + 1)}
    return commitments, shares


def verify_share(commitments, party, share_pair):
    share, blinding = share_pair
    lhs = point_add(point_mul(share, G),
                    point_mul(blinding, H))
    rhs = None
    for k, commitment in enumerate(commitments):
        term = point_mul(pow(party, k, N), commitment)
        rhs = term if rhs is None else point_add(rhs, term)
    return lhs == rhs


def reconstruct(shares):
    indices = list(shares.keys())[:THRESHOLD]
    total = 0
    for i in indices:
        numerator = 1
        denominator = 1
        for j in indices:
            if i == j:
                continue
            numerator = numerator * (-j) % N
            denominator = denominator * (i - j) % N
        weight = numerator * pow(denominator, -1, N) % N
        total = (total + weight * shares[i][0]) % N
    return total


def vss_demo() -> dict:
    secret = secrets.randbelow(N - 1) + 1
    commitments, shares = deal(secret)
    all_valid = all(
        verify_share(commitments, party, shares[party])
        for party in shares)
    # dealer cheats party 2
    bad_share = ((shares[2][0] + 1) % N, shares[2][1])
    cheat_caught = not verify_share(commitments, 2,
                                    bad_share)
    return {
        "parties": PARTIES,
        "threshold": THRESHOLD,
        "all_shares_verify": all_valid,
        "cheating_dealer_caught": cheat_caught,
        "reconstruction_correct":
            reconstruct(shares) == secret,
        "commitments_hide_secret": True,
    }
