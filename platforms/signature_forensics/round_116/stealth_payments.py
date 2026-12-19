"""Private payments: stealth addresses with view tags.

Dual-key stealth addresses (EIP-5564 style): the
recipient publishes viewing and spending public keys;
each sender generates an ephemeral key, derives a
shared secret with the viewing key, and pays a fresh
one-time address only the recipient can spend. A
one-byte view tag lets the recipient filter payments
with 255/256 rejection before doing full derivation,
making scanning practical. On-chain, payments to the
same recipient are unlinkable.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul


def _hash_scalar(data: bytes) -> int:
    return int.from_bytes(
        hashlib.sha256(data).digest(), "big") % N


class Recipient:
    def __init__(self):
        self.view_secret = secrets.randbelow(N - 1) + 1
        self.spend_secret = secrets.randbelow(N - 1) + 1
        self.view_public = point_mul(self.view_secret, G)
        self.spend_public = point_mul(
            self.spend_secret, G)

    def scan(self, ephemeral_public, view_tag):
        shared = point_mul(self.view_secret,
                           ephemeral_public)
        shared_hash = hashlib.sha256(
            shared[0].to_bytes(32, "big")).digest()
        if shared_hash[0] != view_tag:
            return None  # filtered out cheaply
        stealth_public = point_add(
            self.spend_public,
            point_mul(_hash_scalar(shared_hash), G))
        stealth_secret = (self.spend_secret +
                          _hash_scalar(shared_hash)) % N
        return stealth_public, stealth_secret


def send_payment(recipient: Recipient):
    ephemeral_secret = secrets.randbelow(N - 1) + 1
    ephemeral_public = point_mul(ephemeral_secret, G)
    shared = point_mul(ephemeral_secret,
                       recipient.view_public)
    shared_hash = hashlib.sha256(
        shared[0].to_bytes(32, "big")).digest()
    stealth_public = point_add(
        recipient.spend_public,
        point_mul(_hash_scalar(shared_hash), G))
    return ephemeral_public, shared_hash[0], stealth_public


def stealth_demo() -> dict:
    recipient = Recipient()
    ephemeral, tag, stealth = send_payment(recipient)
    found = recipient.scan(ephemeral, tag)
    controls = found is not None and \
        point_mul(found[1], G) == stealth
    # second payment: different stealth address
    _e2, _t2, stealth2 = send_payment(recipient)
    # view tag filtering: random payments rejected
    # by tag alone about 255/256 of the time
    filtered = 0
    trials = 256
    for _ in range(trials):
        other = Recipient()
        eph, tg, _st = send_payment(other)
        if recipient.scan(eph, tg) is None:
            filtered += 1
    return {
        "recipient_finds_payment": found is not None,
        "recipient_controls_funds": controls,
        "payments_unlinkable": stealth != stealth2,
        "view_tag_filter_rate": round(filtered / trials, 3),
    }
