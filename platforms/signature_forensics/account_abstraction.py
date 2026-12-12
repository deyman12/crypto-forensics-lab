"""Account abstraction (ERC-4337): UserOperations.

Smart accounts replace EOAs: a UserOperation carries
sender, nonce, call data, gas limits and a paymaster
option; the EntryPoint validates the signature and
nonce, checks the paymaster sponsorship policy, then
executes. Replay is impossible (nonce), a sponsored
operation needs no native balance, and validation and
execution are separate phases - the bundler simulates
first.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul

ENTRYPOINT = "0xentrypoint"


def _hash_op(sender, nonce, target, value, data):
    digest = hashlib.sha256(
        b"userop" + sender.encode() +
        nonce.to_bytes(8, "big") +
        target.encode() + value.to_bytes(32, "big") + data)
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


class SmartAccount:
    def __init__(self, owner_secret=None):
        self.owner_secret = owner_secret or \
            secrets.randbelow(N - 1) + 1
        self.owner = point_mul(self.owner_secret, G)
        self.nonce = 0
        self.balance = 1000
        self.address = hashlib.sha256(
            self.owner[0].to_bytes(32, "big")).hexdigest()[:40]

    def sign_op(self, target, value, data,
                paymaster=None):
        message_hash = _hash_op(self.address, self.nonce,
                                target, value, data)
        signature = _sign(self.owner_secret, message_hash)
        return {"sender": self.address, "nonce": self.nonce,
                "target": target, "value": value,
                "data": data, "signature": signature,
                "paymaster": paymaster}


class EntryPoint:
    def __init__(self):
        self.used_nonces = {}
        self.paymaster_policy = {"sponsor-everything":
                                 True}

    def validate(self, account, operation):
        if self.used_nonces.get(
                operation["sender"], -1) >= operation["nonce"]:
            return False, "nonce replay"
        message_hash = _hash_op(
            operation["sender"], operation["nonce"],
            operation["target"], operation["value"],
            operation["data"])
        if not _verify(account.owner, message_hash,
                       operation["signature"]):
            return False, "bad signature"
        if operation["paymaster"] is not None and \
                operation["paymaster"] not in \
                self.paymaster_policy:
            return False, "paymaster not sponsored"
        if operation["paymaster"] is None and \
                account.balance < operation["value"]:
            return False, "insufficient balance"
        return True, "valid"

    def execute(self, account, operation):
        valid, reason = self.validate(account, operation)
        if not valid:
            return False, reason
        self.used_nonces[operation["sender"]] = \
            operation["nonce"]
        account.nonce += 1
        if operation["paymaster"] is None:
            account.balance -= operation["value"]
        return True, "executed"


def account_abstraction_demo() -> dict:
    account = SmartAccount()
    entrypoint = EntryPoint()
    operation = account.sign_op("0xtarget", 100, b"call()")
    executed, _ = entrypoint.execute(account, operation)
    replayed, _ = entrypoint.execute(account, operation)
    sponsored = account.sign_op("0xtarget", 50, b"call()",
                                paymaster="sponsor-everything")
    sponsored_executed, _ = entrypoint.execute(
        account, sponsored)
    return {
        "userop_executed": executed,
        "replay_rejected": not replayed,
        "paymaster_sponsored_executes": sponsored_executed,
        "balance_after_sponsored":
            account.balance == 900,
        "nonce_advanced": account.nonce == 2,
    }
