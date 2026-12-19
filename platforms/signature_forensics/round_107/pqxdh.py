"""PQXDH: X3DH extended with an ML-KEM shared secret.

Signal's post-quantum handshake: the initiator runs
the classic X3DH Diffie-Hellman combinations against
the responder's identity key, signed prekey and
one-time prekey, and additionally encapsulates to the
responder's ML-KEM prekey. The session key mixes all
DH outputs with the KEM shared secret, so breaking it
requires breaking both the elliptic-curve DH and the
lattice KEM. Curve here is secp256k1 (Signal uses
X25519); ML-KEM is the Round 103 implementation.
"""
import hashlib
import hmac
import secrets

from labcore.crypto import G, N, point_mul
from platforms.signature_forensics.round_103 import ml_kem


def hkdf(ikm, info, length=32):
    prk = hmac.new(b"\xff" * 32, ikm,
                   hashlib.sha256).digest()
    out, block, counter = b"", b"", 1
    while len(out) < length:
        block = hmac.new(prk, block + info +
                         bytes([counter]),
                         hashlib.sha256).digest()
        out += block
        counter += 1
    return out[:length]


def dh(secret, public):
    return point_mul(secret, public)[0].to_bytes(
        32, "big")


class Responder:
    """Bob: publishes a prekey bundle."""

    def __init__(self):
        self.identity_secret = secrets.randbelow(N - 1) + 1
        self.identity_public = point_mul(
            self.identity_secret, G)
        self.signed_prekey_secret = \
            secrets.randbelow(N - 1) + 1
        self.signed_prekey_public = point_mul(
            self.signed_prekey_secret, G)
        self.onetime_secret = secrets.randbelow(N - 1) + 1
        self.onetime_public = point_mul(
            self.onetime_secret, G)
        self.kem_ek, self.kem_dk = ml_kem.keygen()

    def bundle(self):
        return {
            "identity": self.identity_public,
            "signed_prekey": self.signed_prekey_public,
            "onetime_prekey": self.onetime_public,
            "kem_ek": self.kem_ek,
        }


def initiate(identity_secret, bundle):
    """Alice: returns (session_key, initial_message)."""
    ephemeral_secret = secrets.randbelow(N - 1) + 1
    ephemeral_public = point_mul(ephemeral_secret, G)
    dh1 = dh(identity_secret, bundle["signed_prekey"])
    dh2 = dh(ephemeral_secret, bundle["identity"])
    dh3 = dh(ephemeral_secret, bundle["signed_prekey"])
    dh4 = dh(ephemeral_secret, bundle["onetime_prekey"])
    kem_shared, kem_ciphertext = ml_kem.encapsulate(
        bundle["kem_ek"])
    session_key = hkdf(dh1 + dh2 + dh3 + dh4 + kem_shared,
                       b"pqxdh/session")
    initial = {
        "identity": point_mul(identity_secret, G),
        "ephemeral": ephemeral_public,
        "kem_ciphertext": kem_ciphertext,
    }
    return session_key, initial


def respond(responder: Responder, initial):
    dh1 = dh(responder.signed_prekey_secret,
             initial["identity"])
    dh2 = dh(responder.identity_secret,
             initial["ephemeral"])
    dh3 = dh(responder.signed_prekey_secret,
             initial["ephemeral"])
    dh4 = dh(responder.onetime_secret,
             initial["ephemeral"])
    kem_shared = ml_kem.decapsulate(
        responder.kem_dk, initial["kem_ciphertext"])
    return hkdf(dh1 + dh2 + dh3 + dh4 + kem_shared,
                b"pqxdh/session")


def encrypt_message(session_key, plaintext: bytes):
    nonce = secrets.token_bytes(16)
    stream = b""
    counter = 0
    while len(stream) < len(plaintext):
        stream += hmac.new(
            session_key, nonce + counter.to_bytes(4, "big"),
            hashlib.sha256).digest()
        counter += 1
    ciphertext = bytes(a ^ b for a, b in
                       zip(plaintext, stream))
    tag = hmac.new(session_key, nonce + ciphertext,
                   hashlib.sha256).digest()
    return nonce + ciphertext + tag


def decrypt_message(session_key, blob: bytes):
    nonce, tag = blob[:16], blob[-32:]
    ciphertext = blob[16:-32]
    expected = hmac.new(session_key, nonce + ciphertext,
                        hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected):
        return None
    stream = b""
    counter = 0
    while len(stream) < len(ciphertext):
        stream += hmac.new(
            session_key, nonce + counter.to_bytes(4, "big"),
            hashlib.sha256).digest()
        counter += 1
    return bytes(a ^ b for a, b in zip(ciphertext, stream))


def pqxdh_demo() -> dict:
    bob = Responder()
    alice_identity = secrets.randbelow(N - 1) + 1
    alice_key, initial = initiate(alice_identity,
                                  bob.bundle())
    bob_key = respond(bob, initial)
    message = b"first post-quantum message"
    blob = encrypt_message(alice_key, message)
    decrypted = decrypt_message(bob_key, blob)
    # tampered KEM ciphertext yields a different key
    tampered = dict(initial)
    ct = initial["kem_ciphertext"]
    tampered["kem_ciphertext"] = bytes([ct[0] ^ 1]) + ct[1:]
    tampered_key = respond(bob, tampered)
    return {
        "session_keys_match": alice_key == bob_key,
        "first_message_decrypts": decrypted == message,
        "tampered_kem_key_differs":
            tampered_key != alice_key,
        "kem_ciphertext_bytes": len(ct),
    }
