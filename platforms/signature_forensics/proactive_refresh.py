"""Proactive secret sharing: epoch share refresh.

A mobile adversary who compromises different parties
over time must never accumulate t shares of the same
sharing. At each epoch boundary, parties add shares
of a random zero-constant polynomial, producing fresh
shares of the same secret; old shares become useless
and mixing epochs reconstructs garbage. The secret
itself never changes and is never reconstructed.
"""
import secrets

MOD = (1 << 255) - 19
PARTIES = 5
THRESHOLD = 3


def _eval_poly(poly, x):
    return sum(coeff * pow(x, k, MOD)
               for k, coeff in enumerate(poly)) % MOD


def share_secret(secret):
    poly = [secret] + [secrets.randbelow(MOD)
                       for _ in range(THRESHOLD - 1)]
    return {party: _eval_poly(poly, party)
            for party in range(1, PARTIES + 1)}


def refresh(shares):
    """Each party deals a zero-constant polynomial;
    new share = old + sum of received refresh shares."""
    new_shares = dict(shares)
    for _dealer in shares:
        poly = [0] + [secrets.randbelow(MOD)
                      for _ in range(THRESHOLD - 1)]
        for party in new_shares:
            new_shares[party] = (
                new_shares[party] +
                _eval_poly(poly, party)) % MOD
    return new_shares


def reconstruct(shares):
    indices = list(shares.keys())[:THRESHOLD]
    total = 0
    for i in indices:
        numerator = 1
        denominator = 1
        for j in indices:
            if i == j:
                continue
            numerator = numerator * (-j) % MOD
            denominator = denominator * (i - j) % MOD
        weight = numerator * pow(denominator, -1, MOD) % MOD
        total = (total + weight * shares[i]) % MOD
    return total


def proactive_demo() -> dict:
    secret = secrets.randbelow(MOD)
    epoch0 = share_secret(secret)
    epoch1 = refresh(epoch0)
    epoch2 = refresh(epoch1)
    # mixed epochs: adversary got 2 shares in epoch0
    # and 1 in epoch1 - reconstruction fails
    mixed = {1: epoch0[1], 2: epoch0[2], 3: epoch1[3]}
    return {
        "epoch0_reconstructs":
            reconstruct(epoch0) == secret,
        "epoch1_reconstructs":
            reconstruct(epoch1) == secret,
        "epoch2_reconstructs":
            reconstruct(epoch2) == secret,
        "shares_actually_changed":
            epoch0[1] != epoch1[1] != epoch2[1],
        "mixed_epoch_reconstruction_fails":
            reconstruct(mixed) != secret,
    }
