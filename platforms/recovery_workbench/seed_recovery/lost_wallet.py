"""Own-wallet recovery search: the seed is right, the
wallet shows empty.

The most common real recovery case is not a damaged
seed - it is a correct seed restored into the wrong
place: a different derivation purpose (BIP44 vs 84 vs
86 vs 49), a different account, a forgotten passphrase,
the wrong seed system (Electrum salt vs BIP39 salt), or
coins sitting in a BIP85 child of the master. Each
combination is a different wallet, and the balance is
in exactly one of them.

This module searches the combination space in
likelihood order against a target address the owner
knows (an old receive address from records, an exchange
withdrawal history): seed system x passphrase candidates
x purpose x account x change x index, then BIP85
children. Every candidate is derived and compared; the
search reports where the coins actually live. It only
ever works with the owner's own seed and address.
"""
import hashlib
import hmac as hmac_mod

from labcore.bip import ckd_priv, seed_from_mnemonic
from labcore.crypto import (N, b58check, hash160, p2pkh_address,
                            point_mul, pubkey_bytes)

from platforms.recovery_workbench.seed_recovery.electrum import electrum_seed
from platforms.recovery_workbench.segwit import segwit_address

HARDENED = 0x80000000
PURPOSES = (84, 44, 86, 49)


def _master(seed: bytes):
    digest = hmac_mod.new(b"Bitcoin seed", seed,
                          hashlib.sha512).digest()
    return int.from_bytes(digest[:32], "big"), digest[32:]


def _address(key: int, purpose: int) -> str:
    if purpose == 44:
        return p2pkh_address(key)
    pub = pubkey_bytes(key, compressed=True)
    if purpose == 84:
        return segwit_address(hash160(pub), 0)
    if purpose == 49:
        redeem = b"\x00\x14" + hash160(pub)
        return b58check(b"\x05" + hash160(redeem))
    if purpose == 86:
        x, y = point_mul(key)
        internal = key if y % 2 == 0 else N - key
        # BIP341 tweak with no script tree
        tag = hashlib.sha256(b"TapTweak").digest()
        tweak = int.from_bytes(hashlib.sha256(
            tag + tag + x.to_bytes(32, "big")).digest(),
            "big") % N
        out_x = point_mul((internal + tweak) % N)[0]
        from platforms.recovery_workbench.segwit import _convertbits, bech32_encode
        return bech32_encode(
            "bc", [1] + _convertbits(out_x.to_bytes(32, "big"),
                                     8, 5), "bech32m")
    raise ValueError(purpose)


_PREFIX_CACHE = {}


def _derive(seed, purpose, account, change, index):
    # share the hardened prefix across the whole scan grid;
    # only the last two CKD steps are per-address
    cache_key = (seed, purpose, account)
    if cache_key not in _PREFIX_CACHE:
        k, c = _master(seed)
        for idx in (purpose + HARDENED, HARDENED,
                    account + HARDENED):
            k, c = ckd_priv(k, c, idx)
        _PREFIX_CACHE[cache_key] = (k, c)
    k, c = _PREFIX_CACHE[cache_key]
    k, c = ckd_priv(k, c, change)
    k, c = ckd_priv(k, c, index)
    return k


def address_at(seed, purpose, account, change, index):
    return _address(_derive(seed, purpose, account, change,
                            index), purpose)


def _xprv_of(seed: bytes) -> str:
    k, c = _master(seed)
    payload = bytes.fromhex("0488ade4") + b"\x00" * 9 + c \
        + b"\x00" + k.to_bytes(32, "big")
    return b58check(payload)


def search_lost_wallet(mnemonic: str, target: str,
                       passphrases=(), max_index: int = 10,
                       bip85_children: int = 4) -> dict:
    """Search seed systems, passphrases, purposes,
    accounts and BIP85 children for `target`."""
    words = mnemonic.split()
    tried = 0

    def scan(seed, label, purposes, accounts, indices):
        nonlocal tried
        for purpose in purposes:
            for account in accounts:
                for change in (0, 1):
                    for index in indices:
                        tried += 1
                        if address_at(seed, purpose, account,
                                      change, index) == target:
                            return (f"{label} BIP{purpose} "
                                    f"m/{purpose}'/0'/{account}'"
                                    f"/{change}/{index}")
        return None

    # 1. BIP39, no passphrase - the default restore
    found = scan(seed_from_mnemonic(words), "BIP39",
                 PURPOSES, (0, 1), range(max_index))
    if found:
        return {"found_at": found, "derivations": tried}
    # 2. Electrum salt - same words, different wallet
    found = scan(electrum_seed(mnemonic), "Electrum",
                 PURPOSES, (0, 1), range(max_index))
    if found:
        return {"found_at": found, "derivations": tried}
    # 3. BIP39 with passphrase candidates
    for pw in passphrases:
        found = scan(seed_from_mnemonic(words, pw),
                     f"BIP39+passphrase({pw!r})",
                     (84, 44), (0,), range(5))
        if found:
            return {"found_at": found, "derivations": tried}
    # 4. BIP85 children of the master
    from platforms.recovery_workbench.seed_recovery.bip85 import bip85_mnemonic
    xprv = _xprv_of(seed_from_mnemonic(words))
    for child_index in range(bip85_children):
        for num_words in (24, 12):
            child = bip85_mnemonic(xprv, num_words, child_index)
            found = scan(seed_from_mnemonic(child.split()),
                         f"BIP85 child {child_index} "
                         f"({num_words} words)",
                         (84, 44), (0,), range(5))
            if found:
                return {"found_at": found, "derivations": tried}
    return {"found_at": None, "derivations": tried}


def lost_wallet_demo() -> dict:
    mnemonic = ("abandon abandon abandon abandon abandon "
                "abandon abandon abandon abandon abandon "
                "abandon about")
    words = mnemonic.split()
    # three places coins hide from a naive restore
    target_electrum = address_at(electrum_seed(mnemonic),
                                 84, 1, 0, 7)
    target_passphrase = address_at(
        seed_from_mnemonic(words, "orange"), 44, 0, 0, 3)
    from platforms.recovery_workbench.seed_recovery.bip85 import bip85_mnemonic
    child = bip85_mnemonic(_xprv_of(seed_from_mnemonic(words)),
                           24, 2)
    target_child = address_at(seed_from_mnemonic(child.split()),
                              84, 0, 0, 0)
    naive = address_at(seed_from_mnemonic(words), 84, 0, 0, 0)
    results = {}
    for name, target in (("electrum", target_electrum),
                         ("passphrase", target_passphrase),
                         ("bip85_child", target_child)):
        results[name] = search_lost_wallet(
            mnemonic, target, passphrases=("orange", "hunter2"))
        results[name]["naive_restore_finds"] = naive == target
    return results
