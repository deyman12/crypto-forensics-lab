"""Multi-format recovery: BIP44 + BIP84 (SegWit) + BIP86
(Taproot).

Round 20's multi-path search covered legacy BIP44 only. A
modern owner's funds are at least as likely to sit at a
SegWit or Taproot address. This module extends the search
across formats: every checksum survivor is checked against
BIP84 and BIP86 paths as well as the 12 BIP44 paths. The
derivation cost per survivor roughly doubles (the SegWit and
Taproot derivations here use the reference implementation),
which the demo reports honestly — format breadth is bought
with time.
"""
import hashlib

from labcore.bip import WORDS, mnemonic_from_entropy, mnemonic_valid

from .multipath import _address_at
from .segwit import bip84_address, bip86_address

SEGWIT_PATHS = [(a, 0, i) for a in (0, 1) for i in (0, 1, 2)]
LEGACY_PATHS = [(a, c, i) for a in (0, 1) for c in (0, 1)
                for i in (0, 1, 2)]


def recover_multiformat(damaged, missing_index, target_address):
    """Returns (word, path_description, derivations)."""
    derivations = 0
    for word in WORDS:
        trial = list(damaged)
        trial[missing_index] = word
        if not mnemonic_valid(trial):
            continue
        for (a, c, i) in SEGWIT_PATHS:
            derivations += 1
            if bip84_address(trial, a, c, i) == target_address:
                return word, f"BIP84 m/84'/0'/{a}'/{c}/{i}", derivations
            derivations += 1
            if bip86_address(trial, a, c, i) == target_address:
                return word, f"BIP86 m/86'/0'/{a}'/{c}/{i}", derivations
        for (a, c, i) in LEGACY_PATHS:
            derivations += 1
            if _address_at(trial, a, c, i) == target_address:
                return word, f"BIP44 m/44'/0'/{a}'/{c}/{i}", derivations
    return None, None, derivations


def multiformat_demo() -> dict:
    words = mnemonic_from_entropy(
        hashlib.sha256(b"crypto-forensics-lab mnemonic demo").digest()[:16])
    target = bip84_address(words, 0, 0, 1)
    damaged = list(words)
    missing = 5
    damaged[missing] = "?????"
    word, path, derivs = recover_multiformat(damaged, missing, target)
    return {"recovered_word": word, "correct": word == words[missing],
            "found_at": path, "derivations": derivs}
