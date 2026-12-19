"""Multi-path recovery: the owner does not know where the
funds live.

Real recovery cases rarely come with the derivation path
attached. The owner knows the address (from an old screenshot
or exchange record) and has a damaged phrase - but the funds
might sit at account 1, change 1, or index 2, not at the
canonical m/44'/0'/0'/0/0. This module runs the one-word
recovery against a *set* of target paths: every checksum
survivor is derived along all 12 standard BIP44 paths, and
the search succeeds if any path reproduces the target
address. The cost multiplier is real (12 derivations per
survivor) and is reported, not hidden.
"""
import hashlib

from labcore.bip import mnemonic_from_entropy, mnemonic_valid

from platforms.recovery_workbench.fastderive import _ckd_fast, _seed
from platforms.recovery_workbench.seed_recovery.paths import HARDENED, path_map
from labcore.fastpub import address_of_fast

PATHS = [(a, c, i) for a in (0, 1) for c in (0, 1) for i in (0, 1, 2)]


def _address_at(words, account, change, index):
    import hmac as _hmac
    digest = _hmac.new(b"Bitcoin seed", _seed(tuple(words)),
                       hashlib.sha512).digest()
    k, c = int.from_bytes(digest[:32], "big"), digest[32:]
    for idx in (44 + HARDENED, HARDENED, account + HARDENED,
                change, index):
        k, c = _ckd_fast(k, c, idx)
    return address_of_fast(k)


def recover_multipath(damaged, missing_index, target_address):
    """Returns (word, path, derivations) or (None, None, n)."""
    from labcore.bip import WORDS
    derivations = 0
    for word in WORDS:
        trial = list(damaged)
        trial[missing_index] = word
        if not mnemonic_valid(trial):
            continue
        for (a, c, i) in PATHS:
            derivations += 1
            if _address_at(trial, a, c, i) == target_address:
                return word, f"m/44'/0'/{a}'/{c}/{i}", derivations
    return None, None, derivations


def multipath_demo() -> dict:
    words = mnemonic_from_entropy(
        hashlib.sha256(b"crypto-forensics-lab mnemonic demo").digest()[:16])
    targets = path_map(words)
    target_path = "m/44'/0'/1'/1/2"
    target = targets[target_path]
    damaged = list(words)
    missing = 5
    damaged[missing] = "?????"
    word, path, derivs = recover_multipath(damaged, missing, target)
    return {"recovered_word": word, "correct": word == words[missing],
            "found_at_path": path, "target_path": target_path,
            "derivations": derivs}
