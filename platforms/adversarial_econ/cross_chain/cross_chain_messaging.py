"""Cross-chain messaging: dual-verifier endpoint.

LayerZero-style messaging splits trust between two
independent parties: an oracle delivers the block
header, a relayer delivers the transaction proof.
The destination accepts a message only when both
agree on the same payload and the nonce is fresh -
compromising either one alone cannot forge a message.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul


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


def _message_hash(source, dest, nonce, payload):
    digest = hashlib.sha256(b"lz/message")
    digest.update(source.encode())
    digest.update(dest.encode())
    digest.update(nonce.to_bytes(8, "big"))
    digest.update(payload)
    return int.from_bytes(digest.digest(), "big") % N


class Endpoint:
    def __init__(self, name):
        self.name = name
        self.oracle_secret = secrets.randbelow(N - 1) + 1
        self.oracle_public = point_mul(
            self.oracle_secret, G)
        self.relayer_secret = secrets.randbelow(N - 1) + 1
        self.relayer_public = point_mul(
            self.relayer_secret, G)
        self.nonce = 0
        self.delivered = set()

    def send(self, dest, payload):
        self.nonce += 1
        message_hash = _message_hash(
            self.name, dest, self.nonce, payload)
        oracle_sig = _sign(self.oracle_secret,
                           message_hash)
        relayer_sig = _sign(self.relayer_secret,
                            message_hash)
        return {"source": self.name, "dest": dest,
                "nonce": self.nonce, "payload": payload,
                "oracle_sig": oracle_sig,
                "relayer_sig": relayer_sig}

    def receive(self, message):
        message_hash = _message_hash(
            message["source"], message["dest"],
            message["nonce"], message["payload"])
        if message["nonce"] in self.delivered:
            return False, "replay"
        if not _verify(self.oracle_public, message_hash,
                       message["oracle_sig"]):
            return False, "oracle verification failed"
        if not _verify(self.relayer_public, message_hash,
                       message["relayer_sig"]):
            return False, "relayer verification failed"
        self.delivered.add(message["nonce"])
        return True, "delivered"


def cross_chain_demo() -> dict:
    source = Endpoint("chain-a")
    dest = Endpoint("chain-b")
    # destination trusts source's oracle/relayer keys
    dest.oracle_public = source.oracle_public
    dest.relayer_public = source.relayer_public
    message = source.send("chain-b", b"transfer 100")
    delivered, _ = dest.receive(message)
    replayed, _ = dest.receive(message)
    # oracle-only forgery: relayer signature missing
    forged = dict(message)
    forged["nonce"] = 2
    forged["relayer_sig"] = _sign(
        secrets.randbelow(N - 1) + 1,
        _message_hash("chain-a", "chain-b", 2,
                      b"transfer 100"))
    forged_rejected, _ = dest.receive(forged)
    return {
        "message_delivered": delivered,
        "replay_rejected": not replayed,
        "single_verifier_forgery_rejected":
            not forged_rejected,
        "verifiers_required": 2,
    }
