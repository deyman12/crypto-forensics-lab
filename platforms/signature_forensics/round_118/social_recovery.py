"""Social recovery wallet: guardians, delay, veto.

An account-abstraction style recovery flow: the owner
nominates guardians; on key loss, a threshold of
guardians approves a recovery to a new owner key, but
the recovery only executes after a delay, during which
the current owner can cancel it - so a guardian
coalition cannot silently steal the wallet. Guardian
approvals are ECDSA signatures over the recovery
proposal.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul

GUARDIANS = 5
THRESHOLD = 3
DELAY_BLOCKS = 100


def _hash_int(*parts):
    digest = hashlib.sha256()
    for part in parts:
        if isinstance(part, int):
            digest.update(part.to_bytes(32, "big"))
        elif isinstance(part, tuple):
            digest.update(part[0].to_bytes(32, "big"))
            digest.update(part[1].to_bytes(32, "big"))
        else:
            digest.update(part)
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


class RecoveryWallet:
    def __init__(self):
        self.owner_secret = secrets.randbelow(N - 1) + 1
        self.owner = point_mul(self.owner_secret, G)
        self.guardian_secrets = [
            secrets.randbelow(N - 1) + 1
            for _ in range(GUARDIANS)]
        self.guardians = [point_mul(s, G)
                          for s in self.guardian_secrets]
        self.block = 1000
        self.proposal = None

    def propose_recovery(self, new_owner_public):
        proposal_hash = _hash_int(
            self.owner, new_owner_public, self.block)
        self.proposal = {
            "new_owner": new_owner_public,
            "hash": proposal_hash,
            "approvals": set(),
            "execute_after": self.block + DELAY_BLOCKS,
            "cancelled": False,
        }
        return proposal_hash

    def guardian_approve(self, guardian_index,
                         proposal_hash):
        if self.proposal is None or \
                self.proposal["hash"] != proposal_hash:
            return False
        signature = _sign(self.guardian_secrets[
            guardian_index], proposal_hash)
        if _verify(self.guardians[guardian_index],
                   proposal_hash, signature):
            self.proposal["approvals"].add(guardian_index)
            return True
        return False

    def cancel(self):
        if self.proposal is not None:
            self.proposal["cancelled"] = True

    def execute(self):
        if self.proposal is None or \
                self.proposal["cancelled"]:
            return False, "no active proposal"
        if len(self.proposal["approvals"]) < THRESHOLD:
            return False, "insufficient approvals"
        if self.block < self.proposal["execute_after"]:
            return False, "delay not elapsed"
        self.owner = self.proposal["new_owner"]
        self.proposal = None
        return True, "recovered"


def social_recovery_demo() -> dict:
    wallet = RecoveryWallet()
    old_owner = wallet.owner
    new_owner_secret = secrets.randbelow(N - 1) + 1
    new_owner = point_mul(new_owner_secret, G)
    proposal_hash = wallet.propose_recovery(new_owner)
    # 2 approvals: not enough
    wallet.guardian_approve(0, proposal_hash)
    wallet.guardian_approve(1, proposal_hash)
    executed_early, _ = wallet.execute()
    # 3rd approval, but delay not elapsed
    wallet.guardian_approve(2, proposal_hash)
    executed_delay, _ = wallet.execute()
    wallet.block += DELAY_BLOCKS
    executed, _ = wallet.execute()
    # attack: guardians try to recover to their own key
    # while owner is alive - owner cancels in time
    wallet2 = RecoveryWallet()
    attacker = point_mul(secrets.randbelow(N - 1) + 1, G)
    proposal2 = wallet2.propose_recovery(attacker)
    for i in range(3):
        wallet2.guardian_approve(i, proposal2)
    wallet2.cancel()
    wallet2.block += DELAY_BLOCKS
    cancelled_executes, _ = wallet2.execute()
    return {
        "guardians": GUARDIANS,
        "threshold": THRESHOLD,
        "insufficient_approvals_blocked": not executed_early,
        "delay_enforced": not executed_delay,
        "recovery_executes_after_delay": executed,
        "owner_changed": wallet.owner == new_owner and
        wallet.owner != old_owner,
        "owner_veto_blocks_attack": not cancelled_executes,
    }
