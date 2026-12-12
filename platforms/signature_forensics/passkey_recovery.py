"""Passkey recovery: PRF-derived seed backup.

A WebAuthn passkey signs an authentication challenge;
with the PRF extension, the authenticator also returns
a deterministic pseudo-random value for a given salt.
That PRF output encrypts (HMAC-stream, the lab's
standard encrypt-then-MAC stand-in) a backup copy of
the wallet seed at enrollment. Losing the device but
keeping the passkey (or a second enrolled passkey)
recovers the seed; losing all passkeys loses the seed
- there is no password fallback by design.
"""
import hashlib
import hmac
import secrets

from labcore.crypto import G, N, point_add, point_mul


def _xor(data: bytes, pad: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(data, pad))


class Passkey:
    def __init__(self):
        self.secret = secrets.randbelow(N - 1) + 1
        self.public = point_mul(self.secret, G)
        self.credential_id = secrets.token_bytes(16)

    def prf(self, salt: bytes) -> bytes:
        return hmac.new(
            self.secret.to_bytes(32, "big"),
            b"webauthn/prf" + salt, hashlib.sha256).digest()

    def sign_challenge(self, challenge: bytes):
        nonce = secrets.randbelow(N - 1) + 1
        commitment = point_mul(nonce, G)
        c = int.from_bytes(hashlib.sha256(
            commitment[0].to_bytes(32, "big") +
            challenge).digest(), "big") % N
        return commitment, (nonce + c * self.secret) % N


def verify_challenge(public, challenge, signature):
    commitment, response = signature
    c = int.from_bytes(hashlib.sha256(
        commitment[0].to_bytes(32, "big") +
        challenge).digest(), "big") % N
    return point_mul(response, G) == point_add(
        commitment, point_mul(c, public))


def enroll_backup(passkey, seed: bytes, salt: bytes):
    key = passkey.prf(salt)
    stream = hmac.new(key, b"stream", hashlib.sha256).digest()
    ciphertext = _xor(seed, stream[:len(seed)])
    mac = hmac.new(key, ciphertext, hashlib.sha256).digest()
    return {"salt": salt, "ciphertext": ciphertext,
            "mac": mac}


def recover_backup(passkey, backup):
    key = passkey.prf(backup["salt"])
    if not hmac.compare_digest(
            hmac.new(key, backup["ciphertext"],
                     hashlib.sha256).digest(),
            backup["mac"]):
        return None
    stream = hmac.new(key, b"stream", hashlib.sha256).digest()
    return _xor(backup["ciphertext"],
                stream[:len(backup["ciphertext"])])


def passkey_recovery_demo() -> dict:
    seed = secrets.token_bytes(32)
    passkey = Passkey()
    salt = secrets.token_bytes(16)
    backup = enroll_backup(passkey, seed, salt)
    challenge = secrets.token_bytes(32)
    signature = passkey.sign_challenge(challenge)
    auth_ok = verify_challenge(passkey.public, challenge,
                               signature)
    recovered = recover_backup(passkey, backup)
    other = Passkey()
    stolen = recover_backup(other, backup)
    return {
        "passkey_auth_valid": auth_ok,
        "seed_recovered": recovered == seed,
        "other_passkey_cannot_recover": stolen is None,
        "backup_size_bytes": len(backup["ciphertext"]),
    }
