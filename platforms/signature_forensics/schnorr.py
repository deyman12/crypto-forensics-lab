"""Schnorr signature forensics (the detector's second
scheme).

Everything else in this platform is ECDSA. Schnorr
signatures (BIP340 in Bitcoin) fail differently in one way
and identically in another: nonce reuse is just as fatal,
but the algebra is linear — s1 - s2 = (e1 - e2) * d, so the
key falls out of one modular inverse, no lattice required.

This is a lab variant of BIP340: the challenge is
SHA256(Rx || Px || m) without tagged hashes or the even-Y
normalization, so the forensics are transparent. The
verification equation and the reuse attack are the real
ones.
"""
import hashlib

from labcore.crypto import G, N, point_add, point_mul


def _challenge(rx: int, px: int, msg: bytes) -> int:
    h = hashlib.sha256(rx.to_bytes(32, "big") + px.to_bytes(32, "big")
                       + msg).digest()
    return int.from_bytes(h, "big") % N


def schnorr_sign(priv: int, msg: bytes, nonce: int):
    """Returns (R_point, s). The nonce is a parameter so the
    lab can force reuse - production signers must never
    reuse or bias it."""
    pub = point_mul(priv)
    r_point = point_mul(nonce)
    e = _challenge(r_point[0], pub[0], msg)
    s = (nonce + e * priv) % N
    return r_point, s


def schnorr_verify(pub, r_point, s: int, msg: bytes) -> bool:
    e = _challenge(r_point[0], pub[0], msg)
    return point_mul(s) == point_add(r_point, point_mul(e, pub))


def recover_with_pubkey(sig1, sig2, msg1: bytes, msg2: bytes, pub):
    """Key recovery from two signatures sharing an R (nonce
    reuse). The challenge hashes bind the pubkey, which the
    auditor has - it is public by definition."""
    (r1, s1), (r2, s2) = sig1, sig2
    assert r1 == r2, "nonce reuse requires identical R"
    e1 = _challenge(r1[0], pub[0], msg1)
    e2 = _challenge(r2[0], pub[0], msg2)
    return (s1 - s2) * pow(e1 - e2, -1, N) % N


def schnorr_demo() -> dict:
    import secrets
    priv = secrets.randbelow(N - 1) + 1
    pub = point_mul(priv)
    nonce = secrets.randbelow(N - 1) + 1
    sig1 = schnorr_sign(priv, b"lab message one", nonce)
    sig2 = schnorr_sign(priv, b"lab message two", nonce)
    ok_clean = schnorr_verify(pub, sig1[0], sig1[1], b"lab message one")
    recovered = recover_with_pubkey(sig1, sig2, b"lab message one",
                                    b"lab message two", pub)
    return {"verify_ok": ok_clean, "reuse_recovered": recovered == priv}
