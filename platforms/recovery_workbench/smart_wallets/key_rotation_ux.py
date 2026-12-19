"""Key rotation UX: rotating the signing key without losing the account.

Keys should rotate after a suspected leak, on a
schedule, or when a device is replaced - but the
account address and history must survive. Rotation
registers a new public key with a grace period where
both keys work, then revokes the old one. The UX
risk is a failed rotation that locks the user out,
so the flow is staged: propose, confirm from the
new device, grace period, revoke.
"""
import hashlib


def _addr(public: bytes) -> str:
    return "0x" + hashlib.sha256(public).hexdigest()[:40]


class RotatingAccount:
    def __init__(self, initial_public):
        self.address = _addr(initial_public)
        self.current = initial_public
        self.old = None
        self.pending = None
        self.grace_remaining = 0

    def propose_rotation(self, new_public):
        self.pending = new_public
        return True

    def confirm_rotation(self, new_public):
        if self.pending != new_public:
            return False
        self.old = self.current
        self.current = new_public
        self.pending = None
        self.grace_remaining = 7  # days
        return True

    def sign_with(self, public, day):
        if public == self.current:
            return True
        if public == self.old and day <= self.grace_remaining:
            return True
        return False

    def revoke_old(self, day):
        if day > self.grace_remaining:
            self.old = None
            return True
        return False


def key_rotation_ux_demo() -> dict:
    account = RotatingAccount(b"key-v1")
    address_before = account.address
    account.propose_rotation(b"key-v2")
    confirmed = account.confirm_rotation(b"key-v2")
    old_works_during_grace = account.sign_with(b"key-v1", 3)
    new_works = account.sign_with(b"key-v2", 3)
    revoked = account.revoke_old(8)
    old_works_after = account.sign_with(b"key-v1", 9)
    wrong_confirm = account.confirm_rotation(b"key-v3")
    return {
        "address_preserved": account.address == address_before,
        "rotation_confirmed": confirmed,
        "old_key_works_during_grace": old_works_during_grace,
        "new_key_works": new_works,
        "old_key_revoked_after_grace": revoked,
        "old_key_rejected_after_revoke": not old_works_after,
        "unproposed_rotation_rejected": not wrong_confirm,
        "grace_period_days": 7,
    }
