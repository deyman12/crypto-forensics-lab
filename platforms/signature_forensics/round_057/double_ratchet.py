"""Signal double ratchet: keys that heal.

Every message gets its own key from a symmetric chain
that ratchets forward and deletes old keys, so
compromising today's state cannot decrypt yesterday's
messages (forward secrecy). Each reply also performs a
fresh Diffie-Hellman ratchet step, mixing new entropy
into the root key, so an attacker who stole the state
is locked out again after one honest round trip
(post-compromise security). The two ratchets - DH and
symmetric - are the double ratchet behind Signal.
Built on this lab's X25519 and ChaCha20-Poly1305.
"""
import hashlib

from platforms.recovery_workbench.chacha_poly import (
    aead_decrypt, aead_encrypt)
from platforms.recovery_workbench.crypto.x25519_noise import (
    BASE, hkdf, x25519)


def _chain_step(chain_key: bytes):
    message_key = hkdf(chain_key, b"", b"message")
    next_chain = hkdf(chain_key, b"", b"chain")
    return message_key, next_chain


class RatchetSession:
    def __init__(self, root_key: bytes, my_dh_priv: bytes,
                 their_dh_pub: bytes = None):
        self.root_key = root_key
        self.my_dh_priv = my_dh_priv
        self.my_dh_pub = x25519(my_dh_priv, BASE)
        self.their_dh_pub = their_dh_pub
        self.send_chain = None
        self.recv_chain = None
        self.counter = 0
        if their_dh_pub is not None:
            self._dh_ratchet(their_dh_pub)

    def _dh_ratchet(self, their_pub: bytes):
        secret = x25519(self.my_dh_priv, their_pub)
        self.root_key = hkdf(self.root_key, secret, b"root")
        self.send_chain = hkdf(self.root_key, b"", b"send")
        self.recv_chain = hkdf(self.root_key, b"", b"recv")
        self.their_dh_pub = their_pub

    def rotate_dh(self, new_priv: bytes):
        """New DH keypair + root ratchet against the
        peer's current public key: the healing step."""
        self.my_dh_priv = new_priv
        self.my_dh_pub = x25519(new_priv, BASE)
        if self.their_dh_pub is not None:
            secret = x25519(new_priv, self.their_dh_pub)
            self.root_key = hkdf(
                self.root_key, secret, b"root")
            self.send_chain = hkdf(
                self.root_key, b"", b"send")
            self.recv_chain = hkdf(
                self.root_key, b"", b"recv")

    def encrypt(self, plaintext: bytes) -> dict:
        message_key, self.send_chain = _chain_step(
            self.send_chain)
        nonce = self.counter.to_bytes(12, "little")
        self.counter += 1
        ciphertext, tag = aead_encrypt(
            message_key, nonce, plaintext)
        return {"dh_pub": self.my_dh_pub,
                "nonce": nonce, "ciphertext": ciphertext,
                "tag": tag}

    def decrypt(self, message: dict):
        if message["dh_pub"] != self.their_dh_pub:
            # peer rotated: DH ratchet step, then mirror
            # chains (their send is our recv)
            secret = x25519(self.my_dh_priv,
                            message["dh_pub"])
            self.root_key = hkdf(
                self.root_key, secret, b"root")
            self.recv_chain = hkdf(
                self.root_key, b"", b"send")
            self.send_chain = hkdf(
                self.root_key, b"", b"recv")
            self.their_dh_pub = message["dh_pub"]
        message_key, self.recv_chain = _chain_step(
            self.recv_chain)
        return aead_decrypt(
            message_key, message["nonce"],
            message["ciphertext"], message["tag"])


def double_ratchet_demo() -> dict:
    root = hashlib.sha256(b"shared root").digest()
    alice_priv = hashlib.sha256(b"alice dh 1").digest()
    bob_priv = hashlib.sha256(b"bob dh 1").digest()
    bob_pub = x25519(bob_priv, BASE)
    alice = RatchetSession(root, alice_priv, bob_pub)
    bob = RatchetSession(root, bob_priv)
    # bob initializes recv from alice's first message
    m1 = alice.encrypt(b"hello bob")
    p1 = bob.decrypt(m1)
    m2 = alice.encrypt(b"second message")
    p2 = bob.decrypt(m2)
    # forward secrecy: old message key is gone; replaying
    # m1 against the advanced chain fails
    replay = bob.decrypt(m1)
    # bob replies after rotating DH: healing step
    bob.rotate_dh(hashlib.sha256(b"bob dh 2").digest())
    # bob's send chain mirrors alice's recv after ratchet
    m3 = bob.encrypt(b"hi alice")
    p3 = alice.decrypt(m3)
    return {
        "first_message": p1 == b"hello bob",
        "second_message": p2 == b"second message",
        "replay_rejected": replay is None,
        "reply_after_dh_rotation": p3 == b"hi alice",
    }
