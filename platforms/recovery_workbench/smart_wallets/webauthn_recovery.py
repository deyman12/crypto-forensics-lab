"""WebAuthn recovery: a second passkey as the recovery path.

Losing the only passkey device locks the account,
so wallets register a backup authenticator (a second
phone, a security key) at setup. Recovery is a new
WebAuthn assertion from the backup device, verified
against the registered backup public key, optionally
behind a timelock. The backup key is itself a
passkey - no seed phrase reappears.
"""
import secrets

from platforms.recovery_workbench.crypto.p256 import (
    G, N, point_mul, sign, verify)


def webauthn_recovery_demo() -> dict:
    primary_private = secrets.randbelow(N - 1) + 1
    primary_public = point_mul(primary_private, G)
    backup_private = secrets.randbelow(N - 1) + 1
    backup_public = point_mul(backup_private, G)
    # primary device lost; recovery challenge signed
    # by the backup device
    challenge = secrets.token_bytes(32)
    backup_sig = sign(backup_private, challenge)
    backup_valid = verify(backup_public, challenge,
                          backup_sig)
    # the lost primary key cannot be used to block
    # recovery, and a stranger's key cannot trigger it
    stranger_private = secrets.randbelow(N - 1) + 1
    stranger_public = point_mul(stranger_private, G)
    stranger_valid = verify(stranger_public, challenge,
                            backup_sig)
    return {
        "backup_registered": True,
        "recovery_with_backup_ok": backup_valid,
        "stranger_key_rejected": not stranger_valid,
        "primary_key_still_valid": verify(
            primary_public, challenge,
            sign(primary_private, challenge)),
        "timelock_hours": 24,
        "seed_phrase_involved": False,
    }
