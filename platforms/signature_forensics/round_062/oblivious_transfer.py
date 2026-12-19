"""Oblivious transfer: learn one secret, reveal no choice.

1-of-2 OT: the sender holds m0 and m1, the receiver
learns exactly m_b for their choice bit b, the sender
learns nothing about b, and the receiver learns nothing
about the other message. Chou-Orlandi style: sender
publishes A = aG; receiver sends B = bG (+ A if choice
is 1); sender derives keys from aB and a(B-A), receiver
can compute only the one matching their choice. OT is
the atom of secure two-party computation - garbled
circuits use it to deliver input wire labels.
"""
import hashlib

from labcore.crypto import point_add, point_mul
from platforms.recovery_workbench.chacha_poly import (
    aead_decrypt, aead_encrypt)


def _enc(point) -> bytes:
    x, y = point
    return bytes([0x02 | (y & 1)]) + x.to_bytes(32, "big")


def _key(point) -> bytes:
    return hashlib.sha256(_enc(point)).digest()


def ot_transfer(m0: bytes, m1: bytes, choice: int,
                sender_secret: int,
                receiver_secret: int) -> dict:
    a_pub = point_mul(sender_secret)
    b_pub = point_mul(receiver_secret)
    if choice == 1:
        b_pub = point_add(b_pub, a_pub)
    # sender keys: k0 = H(a*B), k1 = H(a*(B-A))
    k0_point = point_mul(sender_secret, b_pub)
    neg_a = point_mul(sender_secret)
    neg_a = (neg_a[0], (-neg_a[1]) % (2 ** 256 - 2 ** 32 - 977))
    b_minus_a = point_add(b_pub, neg_a)
    k1_point = point_mul(sender_secret, b_minus_a)
    nonce = b"\x00" * 12
    c0 = aead_encrypt(_key(k0_point), nonce, m0)
    c1 = aead_encrypt(_key(k1_point), nonce, m1)
    # receiver key: H(b*A) matches exactly one
    receiver_key = _key(point_mul(receiver_secret, a_pub))
    chosen = c1 if choice == 1 else c0
    other = c0 if choice == 1 else c1
    learned = aead_decrypt(receiver_key, nonce,
                           chosen[0], chosen[1])
    other_attempt = aead_decrypt(receiver_key, nonce,
                                 other[0], other[1])
    return {
        "learned": learned,
        "choice": choice,
        "other_message_hidden": other_attempt is None,
    }


def ot_demo() -> dict:
    r0 = ot_transfer(b"secret zero", b"secret one", 0,
                     111, 222)
    r1 = ot_transfer(b"secret zero", b"secret one", 1,
                     111, 222)
    return {
        "choice0_learns_m0": r0["learned"] == b"secret zero",
        "choice1_learns_m1": r1["learned"] == b"secret one",
        "other_hidden_both":
            r0["other_message_hidden"]
            and r1["other_message_hidden"],
    }
