"""Passkey wallets: WebAuthn P-256 signing for accounts.

A passkey wallet replaces the seed phrase with a
device-held P-256 keypair: the private key never
leaves the secure enclave, the public key is the
account's signer, and every transaction is a
WebAuthn assertion (challenge, origin, signature).
No seed to lose, no password to phish - but the
account depends on the device and its sync.
"""
import secrets

from platforms.recovery_workbench.crypto.p256 import (
    G, N, point_mul, sign, verify)


def passkey_wallets_demo() -> dict:
    private = secrets.randbelow(N - 1) + 1
    public = point_mul(private, G)
    # registration: device creates the keypair and
    # shares the public key with the wallet contract
    challenge = secrets.token_bytes(32)
    # authentication: sign the challenge (the
    # transaction hash in a real wallet)
    signature = sign(private, challenge)
    valid = verify(public, challenge, signature)
    tampered = verify(public, b"other challenge", signature)
    # second device cannot sign without the key
    other_private = secrets.randbelow(N - 1) + 1
    other_public = point_mul(other_private, G)
    wrong_key = verify(other_public, challenge, signature)
    return {
        "curve": "P-256 (secp256r1)",
        "registration_ok": public is not None,
        "assertion_valid": valid,
        "tampered_challenge_rejected": not tampered,
        "other_device_rejected": not wrong_key,
        "seed_phrase_needed": False,
    }
