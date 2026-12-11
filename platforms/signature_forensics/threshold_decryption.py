"""Threshold ElGamal: decrypt only with t partial decryptions.

The decryption key is Shamir-shared; each holder
publishes a partial decryption c1^{x_i}, and Lagrange
combination in the exponent recovers the message.
Fewer than t partials reveal nothing - the basis of
threshold committees for encrypted mempools and
distributed key generation.
"""
from labcore.crypto import G, N, P, point_add, point_mul


def _lagrange_at_zero(indices):
    coeffs = {}
    for i in indices:
        num = den = 1
        for j in indices:
            if j != i:
                num = num * (-j) % N
                den = den * (i - j) % N
        coeffs[i] = num * pow(den, -1, N) % N
    return coeffs


def threshold_demo() -> dict:
    # secret x=12345 shared 3-of-5: poly x + 7t + 11t^2
    secret = 12345
    coeffs = [secret, 7, 11]
    shares = {i: sum(c * i**k for k, c in
                     enumerate(coeffs)) % N
              for i in range(1, 6)}
    pub = point_mul(secret)
    # encrypt message point M = 42G with r=999
    message_point = point_mul(42)
    r = 999
    c1 = point_mul(r)
    shared = point_mul(r, pub)
    c2 = _add(message_point, shared)
    # three partial decryptions
    holders = [1, 3, 5]
    lam = _lagrange_at_zero(holders)
    combined = None
    for i in holders:
        partial = point_mul(shares[i] * lam[i] % N, c1)
        combined = partial if combined is None \
            else _add(combined, partial)
    recovered = _add(c2, _neg(combined))
    # two holders cannot
    lam2 = _lagrange_at_zero([1, 3])
    combined2 = None
    for i in [1, 3]:
        partial = point_mul(shares[i] * lam2[i] % N, c1)
        combined2 = partial if combined2 is None \
            else _add(combined2, partial)
    wrong = _add(c2, _neg(combined2))
    return {
        "threshold": "3-of-5",
        "three_partials_decrypt": recovered == message_point,
        "two_partials_fail": wrong != message_point,
    }


_add = point_add


def _neg(a):
    return (a[0], (-a[1]) % P)
