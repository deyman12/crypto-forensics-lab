"""Cloud backups: convenience with a provider in the loop.

Cloud backups store an encrypted wallet backup in
iCloud or Google Drive: the user recovers with
their cloud account and a password. It is the
backup most users actually finish - but the cloud
provider becomes part of the trust model: a
compromised cloud account plus a weak password
exposes the backup, and a provider policy change
can lock the user out of their own recovery.
"""
import hashlib
import hmac
import secrets


def cloud_backups_demo() -> dict:
    # backup encrypted under a key derived from the
    # user's password; the cloud stores ciphertext only
    password = b"correct-horse-battery-staple"
    salt = secrets.token_bytes(16)
    key = hashlib.pbkdf2_hmac("sha256", password, salt,
                              100000, 32)
    plaintext = b"wallet-seed-backup-data"
    # stream cipher stand-in: HMAC-based keystream
    keystream = hmac.new(key, b"backup-stream",
                         hashlib.sha256).digest()
    ciphertext = bytes(p ^ k for p, k in zip(
        plaintext, keystream * 2))
    # recovery: same password derives the same key
    key2 = hashlib.pbkdf2_hmac("sha256", password, salt,
                               100000, 32)
    keystream2 = hmac.new(key2, b"backup-stream",
                          hashlib.sha256).digest()
    recovered = bytes(c ^ k for c, k in zip(
        ciphertext, keystream2 * 2))
    # wrong password fails
    wrong_key = hashlib.pbkdf2_hmac(
        "sha256", b"wrong-password", salt, 100000, 32)
    wrong_stream = hmac.new(wrong_key, b"backup-stream",
                            hashlib.sha256).digest()
    wrong = bytes(c ^ k for c, k in zip(
        ciphertext, wrong_stream * 2))
    return {
        "provider": "iCloud / Google Drive",
        "ciphertext_only_in_cloud": True,
        "kdf": "PBKDF2-HMAC-SHA256 100k iterations",
        "recovery_with_correct_password": recovered == plaintext,
        "recovery_with_wrong_password": wrong == plaintext,
        "provider_can_read_backup": False,
        "provider_can_lock_account": True,
    }
