"""Ed25519 (RFC 8032): the signature scheme that cannot
reuse a nonce.

ECDSA's fatal flaw is the signing nonce: reuse it once
and the key falls out of two equations. Ed25519 removes
the choice - the nonce is derived deterministically as
r = H(prefix || message), where the prefix is half of
the hashed private key. Same key, same message: same
signature, byte for byte. Different messages: unrelated
nonces, and the reuse algebra has nothing to grab.

Implemented from RFC 8032 and verified against its test
vectors. The demo signs two messages, shows the
signatures are deterministic, attempts the ECDSA reuse
recovery against them (it produces a key that does not
match), and checks the known sharp edges: S-malleability
(S + L also satisfies naive verification equations) and
small-order public keys.
"""
import hashlib

from platforms.recovery_workbench.multichain import (
    _ED_B, _ED_D, _ED_P, _ed_add, _ed_mul)

L = 2 ** 252 + 27742317777372353535851937790883648493


def _encode_point(point) -> bytes:
    x, y = point
    return (y | ((x & 1) << 255)).to_bytes(32, "little")


def _decode_point(data: bytes):
    y = int.from_bytes(data, "little") & ((1 << 255) - 1)
    sign = data[31] >> 7
    x_sq = (y * y - 1) * pow(_ED_D * y * y + 1, -1, _ED_P) \
        % _ED_P
    x = pow(x_sq, (_ED_P + 3) // 8, _ED_P)
    if (x * x - x_sq) % _ED_P != 0:
        x = x * pow(2, (_ED_P - 1) // 4, _ED_P) % _ED_P
    if (x * x - x_sq) % _ED_P != 0:
        raise ValueError("point not on curve")
    if (x & 1) != sign:
        x = _ED_P - x
    return x, y


def _expand(seed32: bytes):
    h = hashlib.sha512(seed32).digest()
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    return a, h[32:]


def public_key(seed32: bytes) -> bytes:
    a, _ = _expand(seed32)
    return _encode_point(_ed_mul(a))


def sign(seed32: bytes, message: bytes) -> bytes:
    a, prefix = _expand(seed32)
    pub = _encode_point(_ed_mul(a))
    r = int.from_bytes(
        hashlib.sha512(prefix + message).digest(),
        "little") % L
    r_point = _ed_mul(r)
    r_enc = _encode_point(r_point)
    k = int.from_bytes(
        hashlib.sha512(r_enc + pub + message).digest(),
        "little") % L
    s = (r + k * a) % L
    return r_enc + s.to_bytes(32, "little")


def verify(pub: bytes, message: bytes, sig: bytes,
           strict_s: bool = True) -> bool:
    if len(sig) != 64:
        return False
    r_enc, s = sig[:32], int.from_bytes(sig[32:], "little")
    if strict_s and s >= L:
        return False
    try:
        r_point = _decode_point(r_enc)
        a_point = _decode_point(pub)
    except ValueError:
        return False
    k = int.from_bytes(
        hashlib.sha512(r_enc + pub + message).digest(),
        "little") % L
    # [S]B == R + [k]A
    return _ed_mul(s) == _ed_add(r_point,
                                 _mul_point(k, a_point))


def _mul_point(scalar: int, point):
    result = (0, 1)
    addend = point
    while scalar:
        if scalar & 1:
            result = _ed_add(result, addend)
        addend = _ed_add(addend, addend)
        scalar >>= 1
    return result


def is_small_order(pub: bytes) -> bool:
    """True if [8]A is the identity: the key lives in the
    small subgroup and signatures under it are forgeable
    in batch/cofactored verification contexts."""
    try:
        point = _decode_point(pub)
    except ValueError:
        return False
    return _mul_point(8, point) == (0, 1)


def ed25519_demo() -> dict:
    seed = bytes.fromhex(
        "9d61b19deffd5a60ba844af492ec2cc44449c5697b326919"
        "703bac031cae7f60")
    pub = public_key(seed)
    sig1 = sign(seed, b"message one")
    sig1_again = sign(seed, b"message one")
    sig2 = sign(seed, b"message two")
    # ECDSA-style reuse recovery attempt: treat (R, S) as
    # (r, s) with z = H(message); the recovered scalar
    # does not reproduce the public key.
    r1 = int.from_bytes(sig1[:32], "little") % L
    s1 = int.from_bytes(sig1[32:], "little")
    s2 = int.from_bytes(sig2[32:], "little")
    z1 = int.from_bytes(hashlib.sha512(b"message one").digest(),
                        "little") % L
    z2 = int.from_bytes(hashlib.sha512(b"message two").digest(),
                        "little") % L
    k_guess = ((z1 - z2) * pow(s1 - s2, -1, L)) % L
    d_guess = ((s1 * k_guess - z1) * pow(r1, -1, L)) % L
    reuse_recovers = _encode_point(_ed_mul(d_guess)) == pub
    # S-malleability: S + L satisfies the equation but is
    # rejected by strict verification
    malleated = sig1[:32] + (s1 + L).to_bytes(32, "little")
    return {
        "rfc8032_vector1_pubkey": pub.hex() == (
            "d75a980182b10ab7d54bfed3c964073a0ee172f3daa623"
            "25af021a68f707511a"),
        "rfc8032_vector1_signature": sign(seed, b"").hex() == (
            "e5564300c360ac729086e2cc806e828a84877f1eb8e5d97"
            "4d873e065224901555fb8821590a33bacc61e39701cf9b4"
            "6bd25bf5f0595bbe24655141438e7a100b"),
        "public_key": pub.hex(),
        "deterministic": sig1 == sig1_again,
        "different_messages_different_r": sig1[:32] != sig2[:32],
        "verify_ok": verify(pub, b"message one", sig1),
        "ecdsa_reuse_algebra_recovers_key": reuse_recovers,
        "malleated_s_rejected_strict": not verify(
            pub, b"message one", malleated),
        "malleated_s_accepted_lax": verify(
            pub, b"message one", malleated, strict_s=False),
        "identity_is_small_order": is_small_order(
            (1).to_bytes(32, "little")),
    }
