"""Blind signatures: signed without being seen.

Chaum's blind signature lets a signer sign a message
they cannot see, and later cannot link to the signing
session. RSA form: the requester multiplies the message
hash by r^e, the signer raises to d, the requester
divides out r - the result is an ordinary RSA signature
on the original message. Schnorr form blinds the nonce
and challenge instead. This is the issuance primitive
behind ecash: the mint signs coins it cannot trace
when they are spent, and double-spending is caught by
serial numbers, not by identity.
"""
import hashlib
import math

from labcore.crypto import N, point_add, point_mul


# --- RSA (textbook, small primes for the demo) ---
def rsa_keypair(p: int, q: int, e: int = 65537):
    n = p * q
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    return (n, e), (n, d)


def rsa_blind(message_hash: int, public, r: int) -> int:
    n, e = public
    return message_hash * pow(r, e, n) % n


def rsa_sign_blinded(blinded: int, private) -> int:
    n, d = private
    return pow(blinded, d, n)


def rsa_unblind(signed_blinded: int, public, r: int) -> int:
    n, _e = public
    return signed_blinded * pow(r, -1, n) % n


def rsa_verify(message_hash: int, signature: int,
               public) -> bool:
    n, e = public
    return pow(signature, e, n) == message_hash % n


# --- Schnorr blind signature ---
def _enc(point) -> bytes:
    x, y = point
    return bytes([0x02 | (y & 1)]) + x.to_bytes(32, "big")


def _challenge(r_point, pub, message: bytes) -> int:
    return int.from_bytes(hashlib.sha256(
        _enc(r_point) + _enc(pub) + message).digest(),
        "big") % N


def schnorr_blind_demo(secret: int, message: bytes) -> dict:
    pub = point_mul(secret)
    signer_nonce = 4242
    r_signer = point_mul(signer_nonce)
    # requester blinds: R' = R + aG + bP, challenge e'
    a, b = 111, 222
    r_blinded = point_add(
        point_add(r_signer, point_mul(a)),
        point_mul(b, pub))
    e_blinded = _challenge(r_blinded, pub, message)
    e_signer = (e_blinded + b) % N
    s_signer = (signer_nonce + e_signer * secret) % N
    s_final = (s_signer + a) % N
    # verify as ordinary Schnorr under R'
    lhs = point_mul(s_final)
    rhs = point_add(r_blinded,
                    point_mul(e_blinded, pub))
    return {"verifies": lhs == rhs,
            "signer_saw_blinded_r": r_blinded != r_signer}


def blind_demo() -> dict:
    # two Mersenne primes (demo size only)
    p = 2 ** 127 - 1
    q = 2 ** 107 - 1
    public, private = rsa_keypair(p, q)
    message_hash = int.from_bytes(
        hashlib.sha256(b"one coin").digest(), "big") \
        % public[0]
    r = 123456789101112131415
    assert math.gcd(r, public[0]) == 1
    blinded = rsa_blind(message_hash, public, r)
    signed_blinded = rsa_sign_blinded(blinded, private)
    signature = rsa_unblind(signed_blinded, public, r)
    schnorr = schnorr_blind_demo(0xB11D, b"one coin")
    return {
        "rsa_signature_verifies": rsa_verify(
            message_hash, signature, public),
        "blinded_differs": blinded != message_hash,
        "signer_cannot_link": signed_blinded != signature,
        "schnorr_blind_verifies": schnorr["verifies"],
        "schnorr_r_blinded": schnorr["signer_saw_blinded_r"],
    }
