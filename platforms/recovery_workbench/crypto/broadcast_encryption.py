"""Broadcast encryption with revocation.

Encrypt once for a group, exclude the revoked: users
sit at leaves of a binary tree, each holding keys for
the nodes on their path to the root. To broadcast to
everyone except a revoked set, cover the allowed users
with the minimal set of subtrees and encrypt the
session key under each subtree root's key. Revoked
users hold none of the covering keys. The complete
subtree method behind content-protection systems.
"""
import hashlib

from platforms.recovery_workbench.chacha_poly import aead_decrypt, aead_encrypt


class BroadcastTree:
    def __init__(self, user_count: int, seed: bytes):
        self.user_count = user_count
        self.seed = seed
        self.depth = user_count.bit_length()
        self.size = 2 ** self.depth

    def node_key(self, node: int) -> bytes:
        return hashlib.sha256(
            self.seed + node.to_bytes(4, "big")).digest()

    def user_keys(self, user: int) -> list:
        node = self.size + user
        keys = []
        while node >= 1:
            keys.append(node)
            node //= 2
        return keys

    def cover(self, revoked: set) -> list:
        """Minimal subtree roots covering allowed users."""
        result = []

        def visit(node, lo, hi):
            if hi - lo == 1:
                if lo not in revoked and lo < self.user_count:
                    result.append(node)
                return
            mid = (lo + hi) // 2
            left_revoked = all(
                u in revoked or u >= self.user_count
                for u in range(lo, mid))
            right_revoked = all(
                u in revoked or u >= self.user_count
                for u in range(mid, hi))
            if not left_revoked and not right_revoked:
                # both sides have allowed users; if neither
                # side has revoked, cover whole subtree
                any_revoked = any(
                    u in revoked for u in range(lo, hi))
                if not any_revoked:
                    result.append(node)
                    return
            if not left_revoked:
                visit(node * 2, lo, mid)
            if not right_revoked:
                visit(node * 2 + 1, mid, hi)

        visit(1, 0, self.size)
        return result

    def broadcast(self, revoked: set, message: bytes):
        session_key = hashlib.sha256(
            b"session" + message).digest()
        header = {}
        for node in self.cover(revoked):
            header[node] = aead_encrypt(
                self.node_key(node), b"\x00" * 12,
                session_key)
        body = aead_encrypt(session_key, b"\x01" * 12,
                            message)
        return header, body

    def decrypt(self, user: int, header: dict, body):
        for node in self.user_keys(user):
            if node in header:
                ciphertext, tag = header[node]
                session_key = aead_decrypt(
                    self.node_key(node), b"\x00" * 12,
                    ciphertext, tag)
                if session_key is not None:
                    return aead_decrypt(
                        session_key, b"\x01" * 12,
                        body[0], body[1])
        return None


def broadcast_demo() -> dict:
    tree = BroadcastTree(8, hashlib.sha256(b"be seed").digest())
    revoked = {2, 5}
    header, body = tree.broadcast(revoked, b"group secret")
    allowed = [u for u in range(8) if u not in revoked]
    allowed_ok = all(
        tree.decrypt(u, header, body) == b"group secret"
        for u in allowed)
    revoked_blocked = all(
        tree.decrypt(u, header, body) is None
        for u in revoked)
    return {
        "users": 8,
        "revoked": sorted(revoked),
        "cover_size": len(header),
        "allowed_decrypt": allowed_ok,
        "revoked_blocked": revoked_blocked,
    }
