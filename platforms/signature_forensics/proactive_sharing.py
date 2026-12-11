"""Proactive secret sharing: refresh shares, same secret.

A mobile adversary who compromises one server per
epoch eventually collects t shares - unless shares
are periodically refreshed: each holder adds a share
of zero (a polynomial with zero constant term), so
old shares become useless while the secret is
unchanged. The adversary must compromise t servers
within one epoch.
"""
from labcore.crypto import N


def _eval(coeffs, x):
    return sum(c * x**k for k, c in enumerate(coeffs)) % N


def _reconstruct(shares):
    total = 0
    for i, y in shares.items():
        num = den = 1
        for j in shares:
            if j != i:
                num = num * (-j) % N
                den = den * (i - j) % N
        total = (total + y * num * pow(den, -1, N)) % N
    return total


def proactive_demo() -> dict:
    secret = 777
    coeffs = [secret, 5, 9]
    shares = {i: _eval(coeffs, i) for i in range(1, 6)}
    # refresh: add zero-constant polynomial 3t + 4t^2
    refresh = [0, 3, 4]
    new_shares = {i: (shares[i] + _eval(refresh, i)) % N
                  for i in shares}
    same_secret = _reconstruct(
        {i: new_shares[i] for i in (1, 2, 3)}) == secret
    # mixing old and new shares fails
    mixed = {1: shares[1], 2: new_shares[2],
             3: new_shares[3]}
    mixed_fails = _reconstruct(mixed) != secret
    shares_changed = all(new_shares[i] != shares[i]
                         for i in shares)
    return {
        "secret_preserved": same_secret,
        "shares_changed": shares_changed,
        "mixed_epoch_shares_fail": mixed_fails,
    }
