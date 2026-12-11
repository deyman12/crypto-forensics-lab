"""Nullifiers: anonymous spends that cannot repeat.

Shielded pools (Zcash, Tornado-style) publish a
nullifier hash derived from the note secret at spend
time. The network rejects any nullifier seen before,
preventing double-spends, while the nullifier itself
reveals nothing about which deposit it came from -
unlinkability with uniqueness.
"""
import hashlib


def nullifier(note_secret: bytes, leaf_index: int) -> str:
    return hashlib.sha256(
        b"nullifier:" + note_secret
        + leaf_index.to_bytes(8, "big")).hexdigest()


class NullifierSet:
    def __init__(self):
        self.seen = set()

    def spend(self, nf: str) -> bool:
        if nf in self.seen:
            return False
        self.seen.add(nf)
        return True


def nullifier_demo() -> dict:
    pool = NullifierSet()
    nf_alice = nullifier(b"alice-note-secret", 7)
    nf_bob = nullifier(b"bob-note-secret", 7)
    first = pool.spend(nf_alice)
    double = pool.spend(nf_alice)
    other = pool.spend(nf_bob)
    return {
        "first_spend_ok": first,
        "double_spend_rejected": not double,
        "different_note_ok": other,
        "nullifiers_distinct": nf_alice != nf_bob,
    }
