"""Bridge security: quorum, rate limits, circuit breaker.

A lock-and-mint bridge is only as strong as its
validation: a 2/3 validator quorum signs each mint,
a per-hour rate limit bounds the damage of any single
exploit, and a pause (circuit breaker) halts minting
when anomaly detection fires. The 2022 bridge hacks
(Ronin: 5 of 9 keys; Wormhole: signature verification
bypass) are the failure modes these controls address.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul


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


VALIDATORS = 9
QUORUM = 6
RATE_LIMIT_PER_HOUR = 1000


class Bridge:
    def __init__(self):
        self.validator_secrets = [
            secrets.randbelow(N - 1) + 1
            for _ in range(VALIDATORS)]
        self.validators = [point_mul(s, G)
                           for s in self.validator_secrets]
        self.locked = 0
        self.minted = 0
        self.minted_this_hour = 0
        self.paused = False
        self.mint_history = []

    def lock(self, amount):
        self.locked += amount

    def mint(self, amount, signer_indices):
        if self.paused:
            return False, "bridge paused"
        if self.minted_this_hour + amount > \
                RATE_LIMIT_PER_HOUR:
            return False, "rate limit exceeded"
        if len(set(signer_indices)) < QUORUM:
            return False, "insufficient quorum"
        message_hash = _hash_int(b"bridge/mint", amount,
                                 self.minted)
        for index in signer_indices:
            signature = _sign(
                self.validator_secrets[index],
                message_hash)
            if not _verify(self.validators[index],
                           message_hash, signature):
                return False, "bad validator signature"
        self.minted += amount
        self.minted_this_hour += amount
        self.mint_history.append(amount)
        return True, "minted"

    def pause(self):
        self.paused = True

    def anomaly_check(self):
        # mint volume 3x the recent average triggers pause
        if len(self.mint_history) >= 3 and \
                self.mint_history[-1] > 3 * sum(
                    self.mint_history[:-1]) / max(
                        1, len(self.mint_history) - 1):
            self.pause()
            return True
        return False


def bridge_security_demo() -> dict:
    bridge = Bridge()
    bridge.lock(5000)
    ok, _ = bridge.mint(100, list(range(6)))
    under_quorum, _ = bridge.mint(100, list(range(5)))
    rate_limited, _ = bridge.mint(2000, list(range(6)))
    # Ronin-style: 5 compromised keys cannot mint
    compromised, _ = bridge.mint(100, list(range(5)))
    # anomaly: large mint triggers circuit breaker
    bridge.mint_history = [10, 10, 10]
    bridge.mint(900, list(range(6)))
    tripped = bridge.anomaly_check()
    paused_mint, _ = bridge.mint(10, list(range(6)))
    return {
        "validators": VALIDATORS,
        "quorum": QUORUM,
        "honest_mint_ok": ok,
        "under_quorum_blocked": not under_quorum,
        "rate_limit_enforced": not rate_limited,
        "five_compromised_keys_blocked": not compromised,
        "circuit_breaker_tripped": tripped,
        "paused_bridge_blocks_mints": not paused_mint,
    }
