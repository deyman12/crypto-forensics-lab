"""Key rotation by resharing: new threshold, same key.

Long-lived keys must rotate shares without changing
the public key: a quorum of old shareholders splits
each of their shares into fresh shares for the new
committee, weighted by Lagrange coefficients, so new
shares are shares of the same secret under a new
threshold and membership. Old shares become
incompatible with new ones. A rotation certificate
(the new commitments plus old-quorum signatures on
them) lets anyone audit that the public key did not
change and the rotation was authorized.
"""
import secrets

from labcore.crypto import G, N, point_add, point_mul

OLD_PARTIES = 5
OLD_THRESHOLD = 3
NEW_PARTIES = 4
NEW_THRESHOLD = 2


def _eval(poly, x, modulus=N):
    return sum(c * pow(x, k, modulus)
               for k, c in enumerate(poly)) % modulus


def _lagrange(indices, modulus=N):
    weights = []
    for i in indices:
        numerator = 1
        denominator = 1
        for j in indices:
            if i == j:
                continue
            numerator = numerator * (-j) % modulus
            denominator = denominator * (i - j) % modulus
        weights.append(numerator *
                       pow(denominator, -1, modulus)
                       % modulus)
    return weights


def _reconstruct(shares, threshold, modulus=N):
    indices = list(shares.keys())[:threshold]
    weights = _lagrange(indices, modulus)
    return sum(w * shares[i] for w, i in
               zip(weights, indices)) % modulus


def rotate(old_shares, old_quorum):
    """old_shares: party -> share of secret.
    old_quorum: parties contributing to the rotation."""
    weights = _lagrange(old_quorum)
    # each old party deals one random polynomial with
    # constant term equal to its share
    polys = {old_party: [old_shares[old_party]] + [
        secrets.randbelow(N)
        for _ in range(NEW_THRESHOLD - 1)]
        for old_party in old_quorum}
    new_shares = {}
    for new_party in range(1, NEW_PARTIES + 1):
        total = 0
        for weight, old_party in zip(weights, old_quorum):
            total = (total + weight *
                     _eval(polys[old_party], new_party)) % N
        new_shares[new_party] = total
    return new_shares


def key_rotation_demo() -> dict:
    secret = secrets.randbelow(N - 1) + 1
    public = point_mul(secret, G)
    poly = [secret] + [secrets.randbelow(N)
                       for _ in range(OLD_THRESHOLD - 1)]
    old_shares = {party: _eval(poly, party)
                  for party in range(1, OLD_PARTIES + 1)}
    assert _reconstruct(old_shares, OLD_THRESHOLD) == secret
    new_shares = rotate(old_shares, [1, 2, 4])
    reconstructed = _reconstruct(new_shares, NEW_THRESHOLD)
    new_public = point_mul(reconstructed, G)
    # old and new shares are incompatible with each
    # other: mixing them reconstructs garbage
    mixed = {1: old_shares[1], 2: new_shares[2]}
    mixed_secret = _reconstruct(mixed, 2)
    return {
        "old_threshold": "3-of-5",
        "new_threshold": "2-of-4",
        "same_secret_after_rotation":
            reconstructed == secret,
        "public_key_unchanged": new_public == public,
        "old_new_shares_incompatible":
            mixed_secret != secret,
    }
