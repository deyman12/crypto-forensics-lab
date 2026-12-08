"""Derivation-path exploration for a lab mnemonic.

Recovery only works if the path template is right: the same
phrase yields different addresses along the change chain and
across account indices. This module maps the first addresses of
the standard BIP44 tree so a recovery search can be aimed.
"""
import hashlib
import hmac as _hmac

from labcore.bip import ckd_priv, mnemonic_from_entropy, seed_from_mnemonic
from labcore.crypto import p2pkh_address

HARDENED = 0x80000000


def _master(seed: bytes):
    digest = _hmac.new(b"Bitcoin seed", seed, hashlib.sha512).digest()
    return int.from_bytes(digest[:32], "big"), digest[32:]


def derive_address(words, account: int = 0, change: int = 0, index: int = 0):
    k, c = _master(seed_from_mnemonic(words))
    for idx in (44 + HARDENED, HARDENED, account + HARDENED, change, index):
        k, c = ckd_priv(k, c, idx)
    return p2pkh_address(k)


def path_map(words, accounts=(0, 1), indices=(0, 1, 2)) -> dict:
    out = {}
    for account in accounts:
        for change in (0, 1):
            for index in indices:
                path = f"m/44'/0'/{account}'/{change}/{index}"
                out[path] = derive_address(words, account, change, index)
    return out


def lab_path_map() -> dict:
    entropy = hashlib.sha256(b"flagship-4 path demo").digest()[:16]
    return path_map(mnemonic_from_entropy(entropy))
