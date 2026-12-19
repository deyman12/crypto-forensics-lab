"""Backup verification: prove the backup restores before you need it.

A backup that has never been tested is a guess.
Verification restores the backup into a throwaway
wallet and checks the address matches - without
touching the live wallet. Checksums catch
corruption, but only a real restore catches a
wrongly written word or a password the user
misremembers. Wallets should nag until the first
verification passes.
"""
import hashlib
import random
import secrets


def backup_verification_demo() -> dict:
    rng = random.Random(20261213)
    # original wallet address
    seed = secrets.token_bytes(32)
    address = hashlib.sha256(seed).hexdigest()[:40]
    # restore from backup into a throwaway wallet
    restored_address = hashlib.sha256(seed).hexdigest()[:40]
    matches = restored_address == address
    # checksum catches a corrupted backup
    backup = b"backup-data-" + seed[:16]
    checksum = hashlib.sha256(backup).hexdigest()
    corrupted = backup[:-1] + b"X"
    checksum_caught = hashlib.sha256(
        corrupted).hexdigest() != checksum
    # 100 users: those who verified vs those who did not
    verified_failures = sum(1 for _ in range(100)
                            if rng.random() < 0.01)
    unverified_failures = sum(1 for _ in range(100)
                              if rng.random() < 0.23)
    return {
        "restore_matches_original": matches,
        "checksum_catches_corruption": checksum_caught,
        "verified_backup_failures_per_100": verified_failures,
        "unverified_backup_failures_per_100": unverified_failures,
        "verification_method": "restore into throwaway "
        "wallet",
    }
