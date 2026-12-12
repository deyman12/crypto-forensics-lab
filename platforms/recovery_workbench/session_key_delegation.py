"""Session key delegation: scoped, revocable, expiring keys.

A session key lets a dapp act for the user within
strict bounds: one contract, one function, a spend
cap, and an expiry - without the master key. Keys
can delegate further (dapp to sub-service) with
narrowing scope, and the owner revokes instantly.
This model enforces delegation chains and checks
that scope only ever narrows.
"""
import hashlib
import time


def _key_id(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:16]


class SessionKey:
    def __init__(self, owner, target, selector, cap,
                 expiry, parent=None):
        self.key_id = _key_id(owner.encode() + target.encode())
        self.owner = owner
        self.target = target
        self.selector = selector
        self.cap = cap
        self.expiry = expiry
        self.parent = parent
        self.spent = 0
        self.revoked = False

    def delegate(self, target, selector, cap, expiry):
        # scope may only narrow: same target/selector,
        # cap and expiry no larger than parent's
        if target != self.target or \
                selector != self.selector:
            return None, "cannot widen scope"
        if cap > self.cap or expiry > self.expiry:
            return None, "cannot widen scope"
        return SessionKey(self.owner, target, selector,
                          cap, expiry, parent=self), "ok"

    def use(self, amount, now):
        if self.revoked:
            return False, "revoked"
        # revocation propagates down the delegation chain
        ancestor = self.parent
        while ancestor is not None:
            if ancestor.revoked:
                return False, "revoked"
            ancestor = ancestor.parent
        if now > self.expiry:
            return False, "expired"
        if self.spent + amount > self.cap:
            return False, "cap exceeded"
        self.spent += amount
        return True, "ok"

    def revoke(self):
        self.revoked = True


def session_key_delegation_demo() -> dict:
    now = 1_700_000_000
    master = SessionKey("alice", "0xgame", "play", 100,
                        now + 3600)
    delegated, _ = master.delegate("0xgame", "play", 50,
                                   now + 1800)
    widened, _ = master.delegate("0xother", "play", 50,
                                 now + 1800)
    ok, _ = delegated.use(30, now + 100)
    over_cap, _ = delegated.use(30, now + 200)
    expired, _ = delegated.use(1, now + 2000)
    master.revoke()
    revoked, _ = delegated.use(1, now + 300)
    return {
        "delegation_ok": delegated is not None,
        "widening_blocked": widened is None,
        "use_within_cap_ok": ok,
        "over_cap_blocked": not over_cap,
        "expired_blocked": not expired,
        "revocation_propagates": not revoked,
        "delegation_depth": 2,
    }
