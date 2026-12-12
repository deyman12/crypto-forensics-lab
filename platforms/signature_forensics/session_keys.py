"""Session keys: scoped, expiring, revocable authority.

A session key lets an app transact for a user within
strict bounds: allowed contract targets, allowed
function selectors, a per-session spending cap, and an
expiry. The owner signs the session policy once; every
use is validated against it, and revocation is
instant. Compromise of a session key costs at most
the cap, never the wallet.
"""
import hashlib
import secrets
import time

from labcore.crypto import G, N, point_add, point_mul


def _hash_policy(policy):
    digest = hashlib.sha256(b"session-key")
    digest.update(policy["session_public"][0].to_bytes(
        32, "big"))
    digest.update(b",".join(t.encode()
                            for t in policy["targets"]))
    digest.update(policy["selector"].encode())
    digest.update(policy["cap"].to_bytes(8, "big"))
    digest.update(policy["expiry"].to_bytes(8, "big"))
    return int.from_bytes(digest.digest(), "big") % N


def _sign(secret, message_hash):
    nonce = secrets.randbelow(N - 1) + 1
    commitment = point_mul(nonce, G)
    challenge = int.from_bytes(hashlib.sha256(
        commitment[0].to_bytes(32, "big") +
        message_hash.to_bytes(32, "big")).digest(),
        "big") % N
    return commitment, (nonce + challenge * secret) % N


def _verify(public, message_hash, signature):
    commitment, response = signature
    challenge = int.from_bytes(hashlib.sha256(
        commitment[0].to_bytes(32, "big") +
        message_hash.to_bytes(32, "big")).digest(),
        "big") % N
    return point_mul(response, G) == point_add(
        commitment, point_mul(challenge, public))


class SessionKey:
    def __init__(self, owner_secret, targets, selector,
                 cap, ttl_seconds=3600):
        self.secret = secrets.randbelow(N - 1) + 1
        self.public = point_mul(self.secret, G)
        self.policy = {
            "session_public": self.public,
            "targets": targets,
            "selector": selector,
            "cap": cap,
            "expiry": int(time.time()) + ttl_seconds,
        }
        self.policy["owner_signature"] = _sign(
            owner_secret, _hash_policy(self.policy))
        self.spent = 0
        self.revoked = False

    def use(self, owner_public, target, selector, amount,
            now=None):
        now = now or int(time.time())
        if self.revoked:
            return False, "revoked"
        if now > self.policy["expiry"]:
            return False, "expired"
        if not _verify(owner_public,
                       _hash_policy(self.policy),
                       self.policy["owner_signature"]):
            return False, "bad owner signature"
        if target not in self.policy["targets"]:
            return False, "target not allowed"
        if selector != self.policy["selector"]:
            return False, "selector not allowed"
        if self.spent + amount > self.policy["cap"]:
            return False, "cap exceeded"
        self.spent += amount
        return True, "ok"

    def revoke(self):
        self.revoked = True


def session_keys_demo() -> dict:
    owner_secret = secrets.randbelow(N - 1) + 1
    owner_public = point_mul(owner_secret, G)
    session = SessionKey(owner_secret,
                         targets=["0xgame", "0xmarket"],
                         selector="play()", cap=100)
    ok, _ = session.use(owner_public, "0xgame", "play()",
                        40)
    over_cap, _ = session.use(owner_public, "0xgame",
                              "play()", 70)
    wrong_target, _ = session.use(
        owner_public, "0xevil", "play()", 10)
    wrong_selector, _ = session.use(
        owner_public, "0xgame", "drain()", 10)
    expired, _ = session.use(
        owner_public, "0xgame", "play()", 10,
        now=int(time.time()) + 7200)
    session.revoke()
    revoked, _ = session.use(owner_public, "0xgame",
                             "play()", 10)
    return {
        "in_scope_use_ok": ok,
        "cap_enforced": not over_cap,
        "target_enforced": not wrong_target,
        "selector_enforced": not wrong_selector,
        "expiry_enforced": not expired,
        "revocation_enforced": not revoked,
        "spent_within_cap": session.spent == 40,
    }
