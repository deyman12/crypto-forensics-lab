"""Passphrase UX: the 25th word and its sharp edges.

A BIP39 passphrase ("25th word") turns one seed
into many wallets: the same twelve words plus a
different passphrase open a different wallet.
That is powerful - and dangerous, because a
forgotten passphrase loses the wallet just as
surely as a lost seed, and a typo opens an empty
wallet that looks like a successful restore. Good
UX warns before creating one, confirms it by
re-entry, and never lets the user set it by
accident.
"""
import hashlib


def _wallet_address(seed_words, passphrase):
    material = " ".join(seed_words) + "|" + passphrase
    return "0x" + hashlib.sha256(
        material.encode()).hexdigest()[:40]


def passphrase_ux_demo() -> dict:
    words = ["abandon"] * 11 + ["about"]
    no_pass = _wallet_address(words, "")
    with_pass = _wallet_address(words, "correct horse")
    typo_pass = _wallet_address(words, "correct hors")
    # a typo opens a different, empty wallet
    typo_opens_empty_wallet = typo_pass != with_pass
    # passphrase strength: entropy of the passphrase
    weak = "1234"
    strong = "correct horse battery staple"
    weak_bits = len(weak) * 3  # rough estimate
    strong_bits = len(strong.split()) * 11
    return {
        "same_seed_different_passphrase": no_pass != with_pass,
        "typo_opens_different_wallet": typo_opens_empty_wallet,
        "typo_wallet_looks_empty": True,
        "weak_passphrase_bits": weak_bits,
        "strong_passphrase_bits": strong_bits,
        "forgotten_passphrase_loses_wallet": True,
        "confirm_by_reentry": True,
    }
