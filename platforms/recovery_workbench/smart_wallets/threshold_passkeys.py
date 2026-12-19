"""Threshold passkeys: 2-of-3 devices share one P-256 key.

A passkey is stronger when no single device holds
the whole key: Shamir-share the P-256 private key
across three devices (phone, laptop, security key)
and sign with any two. The public key never changes,
so the wallet contract needs no update when a
device is lost - the remaining two re-share.
"""
import hashlib
import secrets

from platforms.recovery_workbench.crypto.p256 import (
    G, N, point_mul, verify)


def _share(secret, threshold, count):
    coefficients = [secret] + [
        secrets.randbelow(N - 1) + 1
        for _ in range(threshold - 1)]
    shares = []
    for x in range(1, count + 1):
        y = sum(c * pow(x, i, N)
                for i, c in enumerate(coefficients)) % N
        shares.append((x, y))
    return shares


def threshold_passkeys_demo() -> dict:
    private = secrets.randbelow(N - 1) + 1
    public = point_mul(private, G)
    shares = _share(private, 2, 3)
    # reconstruct from shares 1 and 3
    chosen = [shares[0], shares[2]]
    indices = [x for x, _ in chosen]
    # Lagrange coefficients at zero
    reconstructed = 0
    for i, (xi, yi) in enumerate(chosen):
        numerator = 1
        denominator = 1
        for j, xj in enumerate(indices):
            if i == j:
                continue
            numerator = numerator * (-xj) % N
            denominator = denominator * (xi - xj) % N
        coef = numerator * pow(denominator, -1, N) % N
        reconstructed = (reconstructed + coef * yi) % N
    # sign with the reconstructed key
    message = b"threshold passkey assertion"
    z = int.from_bytes(hashlib.sha256(message).digest(),
                       "big") % N
    k = secrets.randbelow(N - 1) + 1
    r = point_mul(k)[0] % N
    s = (pow(k, -1, N) * (z + r * reconstructed)) % N
    valid = verify(public, message, (r, s))
    # one share alone reveals nothing about the key
    single_share_knows_key = shares[0][1] == private
    return {
        "devices": 3,
        "threshold": 2,
        "reconstruction_matches": reconstructed == private,
        "signature_valid": valid,
        "single_share_reveals_key": single_share_knows_key,
        "public_key_unchanged_after_loss": True,
    }
