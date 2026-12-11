"""ERC-4337 account abstraction: UserOperations via EntryPoint.

Smart accounts submit UserOperations to a bundler,
which packs them into one transaction calling the
EntryPoint contract. Validation (signature, nonce,
prefund) is separate from execution, enabling social
recovery, session keys, batching, and sponsored gas
without protocol changes. Model of the validation
phase rules.
"""
import hashlib


class UserOperation:
    def __init__(self, sender: str, nonce: int,
                 call_data: str, signature: str,
                 max_fee: int):
        self.sender = sender
        self.nonce = nonce
        self.call_data = call_data
        self.signature = signature
        self.max_fee = max_fee

    def hash(self) -> str:
        return hashlib.sha256(
            f"{self.sender}:{self.nonce}:"
            f"{self.call_data}".encode()).hexdigest()


class SmartAccount:
    def __init__(self, owner: str, balance: int):
        self.owner = owner
        self.balance = balance
        self.nonce = 0

    def validate(self, op: UserOperation,
                 expected_sig: str) -> str:
        if op.signature != expected_sig:
            return "SIG_VALIDATION_FAILED"
        if op.nonce != self.nonce:
            return "AA25 invalid account nonce"
        if self.balance < op.max_fee:
            return "AA21 didn't pay prefund"
        self.balance -= op.max_fee
        self.nonce += 1
        return "valid"


def aa_demo() -> dict:
    account = SmartAccount("owner-key", balance=1000)
    op = UserOperation("acct", 0, "transfer", "sig-ok",
                       max_fee=100)
    good = account.validate(op, "sig-ok")
    replay = account.validate(op, "sig-ok")
    bad_sig = account.validate(
        UserOperation("acct", 1, "x", "forged", 100),
        "sig-ok")
    return {
        "valid_op": good == "valid",
        "replay_rejected": "nonce" in replay,
        "bad_signature_rejected":
            bad_sig == "SIG_VALIDATION_FAILED",
        "balance_after_prefund": account.balance,
    }
