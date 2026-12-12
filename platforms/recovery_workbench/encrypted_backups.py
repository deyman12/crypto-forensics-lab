"""Encrypted backups: the password is the backup's security.

An encrypted backup is only as strong as its
password and its key derivation: PBKDF2 with too
few iterations falls to a GPU, a short password
falls to a dictionary, and a password reused from
a breach falls immediately. This module measures
guessing cost across password strengths and KDF
settings, and shows why a passphrase the user can
remember is usually the weakest link.
"""
import hashlib
import random


def _guess_cost(password_bits, kdf_seconds_per_guess):
    # 10 GPUs, each 1e9 guesses/sec at 0 cost is wrong
    # for a slow KDF: guesses per second = 1 / kdf time
    guesses_per_second = 1 / kdf_seconds_per_guess
    expected_guesses = 2 ** (password_bits - 1)
    seconds = expected_guesses / guesses_per_second
    return seconds / 31557600  # years


def encrypted_backups_demo() -> dict:
    cases = [
        ("weak_6char", 30, 0.001),
        ("medium_passphrase", 50, 0.1),
        ("strong_passphrase", 80, 0.5),
    ]
    results = {}
    for name, bits, kdf_time in cases:
        years = _guess_cost(bits, kdf_time)
        results[name] = round(years, 1)
    return {
        "kdf": "PBKDF2 / scrypt / Argon2id",
        "guess_cost_years": results,
        "weak_password_crackable": results["weak_6char"] < 1,
        "strong_password_crackable": results["strong_passphrase"] < 1,
        "password_reuse_risk": "breached passwords fall "
        "immediately",
    }
