"""Polynonce: ECDSA nonces that follow a polynomial.

A signer whose nonces walk a simple progression -
k_i = a + i*b, or k_i = a + i*b + i^2*c - leaks the
secret key to anyone holding a few signatures, no lattice
required. Each signature gives one linear equation

    k_i = t_i * d + u_i   (mod n),
    t_i = r_i / s_i,  u_i = z_i / s_i,

and the progression contributes the unknowns a, b (, c)
next to d. Three signatures close the arithmetic case
(3 equations, 3 unknowns); four close the quadratic.
This is the failure mode of hand-rolled deterministic
nonce schemes ("just increment a counter and hash it
later" - or worse, don't), and of RNGs whose output is
an arithmetic walk. The screening function tests the
hypothesis against a corpus and only reports a key that
verifies against the signer's public key, so random
nonces produce a clean negative.
"""
import hashlib

from labcore.crypto import N, address_of, ecdsa_sign, pub_of

from platforms.signature_forensics.musig2 import solve_mod_system


def _tu(r, s, z):
    s_inv = pow(s, -1, N)
    return r * s_inv % N, z * s_inv % N


def recover_arithmetic(sigs):
    """sigs: [(r, s, z), ...] with k_i = a + i*b.
    Returns the secret key candidate or None."""
    if len(sigs) < 3:
        return None
    matrix, rhs = [], []
    for i, (r, s, z) in enumerate(sigs[:3]):
        t, u = _tu(r, s, z)
        # a + i*b - t*d = u
        matrix.append([1, i, (-t) % N])
        rhs.append(u)
    sol = solve_mod_system(matrix, rhs)
    return None if sol is None else sol[2]


def recover_quadratic(sigs):
    """sigs: [(r, s, z), ...] with k_i = a + i*b + i^2*c."""
    if len(sigs) < 4:
        return None
    matrix, rhs = [], []
    for i, (r, s, z) in enumerate(sigs[:4]):
        t, u = _tu(r, s, z)
        matrix.append([1, i, i * i, (-t) % N])
        rhs.append(u)
    sol = solve_mod_system(matrix, rhs)
    return None if sol is None else sol[3]


def screen(sigs, pubkey_point):
    """Test both progressions; return (kind, key) only
    when the recovered key matches the public key."""
    for kind, fn in (("arithmetic", recover_arithmetic),
                     ("quadratic", recover_quadratic)):
        d = fn(sigs)
        if d and pub_of(d) == pubkey_point:
            return kind, d
    return None, None


def _z(msg: bytes) -> int:
    return int.from_bytes(hashlib.sha256(msg).digest(), "big")


def polynonce_demo() -> dict:
    priv = 0xC0FFEE1234567890ABCDEF1234567890ABCDEF1234567890
    a, b, c = 0xA11CE, 0xB0B, 0xCA7
    arith = [ecdsa_sign(priv, _z(f"msg {i}".encode()), a + i * b)
             + (_z(f"msg {i}".encode()),) for i in range(5)]
    quad = [ecdsa_sign(priv, _z(f"q {i}".encode()),
                       a + i * b + i * i * c)
            + (_z(f"q {i}".encode()),) for i in range(6)]
    # control: hashed nonces (no progression) must not
    # produce a verified key
    ctrl = []
    for i in range(6):
        k = int.from_bytes(hashlib.sha256(
            b"nonce" + i.to_bytes(4, "big")).digest(), "big") % N
        z = _z(f"c {i}".encode())
        ctrl.append(ecdsa_sign(priv, z, k) + (z,))
    kind_a, key_a = screen(arith, pub_of(priv))
    kind_q, key_q = screen(quad, pub_of(priv))
    kind_c, _ = screen(ctrl, pub_of(priv))
    return {
        "address": address_of(priv),
        "arithmetic_kind": kind_a,
        "arithmetic_recovered": key_a == priv,
        "arithmetic_sigs_needed": 3,
        "quadratic_kind": kind_q,
        "quadratic_recovered": key_q == priv,
        "quadratic_sigs_needed": 4,
        "control_kind": kind_c,
    }
