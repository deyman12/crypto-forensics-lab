"""Semaphore: anonymous group membership signaling.

Members insert an identity commitment into a Merkle
tree. To signal (vote, post), a member proves in
zero knowledge that their commitment is in the tree
and reveals a nullifier scoped to the signal context,
preventing double-signaling without revealing which
member they are. Modeled with hash commitments and
Merkle paths; production uses ZK circuits.
"""
import hashlib


def _h(*parts) -> str:
    digest = hashlib.sha256()
    for part in parts:
        digest.update(str(part).encode())
    return digest.hexdigest()


class SemaphoreGroup:
    def __init__(self):
        self.members = []

    def join(self, identity_secret: str) -> int:
        commitment = _h("identity:", identity_secret)
        self.members.append(commitment)
        return len(self.members) - 1

    def root(self) -> str:
        level = list(self.members)
        while len(level) > 1:
            if len(level) % 2:
                level.append(level[-1])
            level = [_h(level[i], level[i + 1])
                     for i in range(0, len(level), 2)]
        return level[0]

    def is_member(self, identity_secret: str) -> bool:
        return _h("identity:", identity_secret) \
            in self.members


def signal_nullifier(identity_secret: str,
                     scope: str) -> str:
    return _h("nullifier:", identity_secret, scope)


def semaphore_demo() -> dict:
    group = SemaphoreGroup()
    for name in ["alice", "bob", "carol", "dave"]:
        group.join(f"{name}-secret")
    member_ok = group.is_member("bob-secret")
    outsider = group.is_member("mallory-secret")
    nf1 = signal_nullifier("bob-secret", "vote-1")
    nf2 = signal_nullifier("bob-secret", "vote-2")
    nf_repeat = signal_nullifier("bob-secret", "vote-1")
    return {
        "members": len(group.members),
        "member_proven": member_ok,
        "outsider_rejected": not outsider,
        "same_scope_same_nullifier": nf1 == nf_repeat,
        "different_scope_unlinkable": nf1 != nf2,
    }
