"""Identity-based encryption: your name is your key.

Boneh-Franklin IBE: a private key generator holds
master secret s; anyone can encrypt to an identity
string (an email address) using H(ID) as the public
key, and the PKG issues the matching private key
s*H(ID) after authenticating the owner. No certificates,
no key directory - but the PKG can decrypt everything,
the escrow tradeoff that kept IBE niche. Modeled on
the exponent-form pairing.
"""
import hashlib

from platforms.recovery_workbench.chacha_poly import (
    aead_decrypt, aead_encrypt)

from platforms.signature_forensics.round_068.pairings import ORDER, G1Point, G2Point, pairing


def _hash_identity(identity: str) -> G1Point:
    digest = hashlib.sha256(identity.encode()).digest()
    return G1Point(int.from_bytes(digest, "big") % ORDER)


class PKG:
    def __init__(self, master_secret: int):
        self.master_secret = master_secret
        self.public = G2Point(master_secret)

    def extract(self, identity: str) -> G1Point:
        return _hash_identity(identity).scale(
            self.master_secret)


def ibe_encrypt(pkg_public: G2Point, identity: str,
                plaintext: bytes, randomness: int):
    # session key from e(H(ID), P_pub)^r
    shared = pairing(_hash_identity(identity),
                     pkg_public) * randomness % ORDER
    key = hashlib.sha256(
        shared.to_bytes(32, "big")).digest()
    ciphertext, tag = aead_encrypt(
        key, b"\x00" * 12, plaintext)
    return G2Point(randomness), ciphertext, tag


def ibe_decrypt(private_key: G1Point, encrypted):
    r_pub, ciphertext, tag = encrypted
    shared = pairing(private_key, r_pub)
    key = hashlib.sha256(
        shared.to_bytes(32, "big")).digest()
    return aead_decrypt(key, b"\x00" * 12,
                        ciphertext, tag)


def ibe_demo() -> dict:
    pkg = PKG(0x5EC0E7)
    encrypted = ibe_encrypt(
        pkg.public, "alice@example.com",
        b"for alice only", 777)
    alice_key = pkg.extract("alice@example.com")
    bob_key = pkg.extract("bob@example.com")
    alice_reads = ibe_decrypt(alice_key, encrypted)
    bob_reads = ibe_decrypt(bob_key, encrypted)
    return {
        "alice_decrypts": alice_reads == b"for alice only",
        "bob_cannot": bob_reads is None,
        "identity_is_public_key": True,
    }
