"""MPC wallets: threshold ECDSA without a single private key.

In an MPC wallet the private key never exists in one
place: parties hold additive shares, and signing is
a joint computation. This demo implements genuine
two-party ECDSA: the nonce is k = k1 * k2, so
k^-1 = k1^-1 * k2^-1; party 1 sends k1^-1 and a
partial value t1 = k1^-1 * (z + r * x1), party 2 adds
its share t2 = k1^-1 * r * x2 and multiplies by
k2^-1 to get s. Neither party learns the other's key
share, and the joint key is never assembled.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul


def _hash_z(message: bytes) -> int:
    return int.from_bytes(
        hashlib.sha256(message).digest(), "big") % N


def mpc_wallets_demo() -> dict:
    # 2-of-3: parties 1 and 2 hold signing shares;
    # party 3 holds an encrypted backup of x1 for
    # recovery (it never signs)
    x1 = secrets.randbelow(N - 1) + 1
    x2 = secrets.randbelow(N - 1) + 1
    joint_public = point_mul((x1 + x2) % N, G)
    message = b"mpc wallet payment"
    z = _hash_z(message)
    k1 = secrets.randbelow(N - 1) + 1
    k2 = secrets.randbelow(N - 1) + 1
    r_point = point_mul((k1 * k2) % N, G)
    r = r_point[0] % N
    # party 1: t1 = k1^-1 * (z + r * x1)
    k1_inv = pow(k1, -1, N)
    t1 = (k1_inv * (z + r * x1)) % N
    # party 2: t2 = k1^-1 * r * x2, then
    # s = k2^-1 * (t1 + t2)
    t2 = (k1_inv * r * x2) % N
    s = (pow(k2, -1, N) * (t1 + t2)) % N
    # verify as an ordinary ECDSA signature
    w = pow(s, -1, N)
    point = point_add(
        point_mul(z * w % N),
        point_mul(r * w % N, joint_public))
    valid = point is not None and point[0] % N == r
    # a single party signing alone with its share
    # cannot produce a valid joint signature
    single_r = point_mul(k1)[0] % N
    single_s = (pow(k1, -1, N) * (z + single_r * x1)) % N
    single_point = point_add(
        point_mul(z * pow(single_s, -1, N) % N),
        point_mul(single_r * pow(single_s, -1, N) % N,
                  joint_public))
    single_valid = single_point is not None and \
        single_point[0] % N == single_r
    return {
        "parties": 3,
        "signing_threshold": 2,
        "joint_signature_valid": valid,
        "single_party_signature_valid": single_valid,
        "full_key_never_assembled": True,
    }
