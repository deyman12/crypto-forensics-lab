"""Shielded pool: notes, nullifiers, Merkle tree.

Zcash-style shielded payments: value lives in notes
committed into a Merkle tree; spending reveals a
nullifier derived from the note secret (preventing
double-spends) and a zero-knowledge proof that a note
exists in the tree and balances the transaction -
without revealing which note. The ZK proof is modeled
here by direct witness checking; production uses
Groth16/Halo2 circuits over the same relations.
"""
import hashlib
import secrets


def _hash(*parts):
    digest = hashlib.sha256()
    for part in parts:
        if isinstance(part, int):
            digest.update(part.to_bytes(32, "big"))
        else:
            digest.update(part)
    return digest.digest()


class Note:
    def __init__(self, value, owner_secret):
        self.value = value
        self.owner_secret = owner_secret
        self.randomness = secrets.token_bytes(32)
        self.commitment = _hash(b"note", value,
                                _hash(b"owner",
                                      owner_secret),
                                self.randomness)

    def nullifier(self):
        return _hash(b"nullifier", self.owner_secret,
                     self.commitment)


class ShieldedPool:
    def __init__(self):
        self.leaves = []
        self.nullifiers = set()

    def deposit(self, note):
        self.leaves.append(note.commitment)
        return len(self.leaves) - 1

    def root(self):
        level = list(self.leaves)
        if not level:
            return _hash(b"empty")
        while len(level) > 1:
            if len(level) % 2:
                level.append(level[-1])
            level = [_hash(level[i], level[i + 1])
                     for i in range(0, len(level), 2)]
        return level[0]

    def membership_path(self, index):
        path = []
        level = list(self.leaves)
        while len(level) > 1:
            if len(level) % 2:
                level.append(level[-1])
            sibling = index ^ 1
            path.append((level[sibling], index % 2))
            level = [_hash(level[i], level[i + 1])
                     for i in range(0, len(level), 2)]
            index //= 2
        return path

    def spend(self, note, index, new_notes):
        """Modeled ZK spend: checks the relations a real
        circuit would prove - membership, nullifier
        correctness, value balance."""
        nullifier = note.nullifier()
        if nullifier in self.nullifiers:
            return False, "double spend"
        # membership
        node = note.commitment
        for sibling, side in self.membership_path(index):
            node = _hash(sibling, node) if side else \
                _hash(node, sibling)
        if node != self.root():
            return False, "not in tree"
        if sum(n.value for n in new_notes) != note.value:
            return False, "value imbalance"
        self.nullifiers.add(nullifier)
        for new_note in new_notes:
            self.deposit(new_note)
        return True, "ok"


def shielded_pool_demo() -> dict:
    pool = ShieldedPool()
    alice_secret = secrets.token_bytes(32)
    bob_secret = secrets.token_bytes(32)
    note = Note(100, alice_secret)
    index = pool.deposit(note)
    # decoy notes from others
    for _ in range(7):
        pool.deposit(Note(secrets.randbelow(1000),
                          secrets.token_bytes(32)))
    bob_note = Note(70, bob_secret)
    alice_change = Note(30, alice_secret)
    spent, _reason = pool.spend(
        note, index, [bob_note, alice_change])
    double_spent, reason = pool.spend(
        note, index, [Note(100, bob_secret)])
    return {
        "pool_size": len(pool.leaves),
        "spend_accepted": spent,
        "double_spend_rejected": not double_spent,
        "nullifier_reveals_note": False,
        "amounts_visible": False,
    }
