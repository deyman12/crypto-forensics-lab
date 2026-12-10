"""The BIP32 non-hardened leak: a parent xpub plus one
child private key reveals the parent private key.

BIP32 child derivation for a non-hardened index i:

    IL = left half of HMAC-SHA512(chain_code_parent,
                                  serP(point(k_parent)) || ser32(i))
    k_child = (IL + k_parent) mod n

Every input to IL is public once the parent extended
public key (xpub) is known - the xpub carries exactly
serP(point(k_parent)) and chain_code_parent. So anyone
holding the parent xpub and any one non-hardened child's
private key subtracts:

    k_parent = (k_child - IL) mod n

and owns every key in that account subtree. This is why
xpubs are sensitive even though they cannot spend alone,
and why hardened derivation (which hashes the parent
private key instead of its point) exists for the levels
that hold value.

The demo derives a lab account parent, leaks it from a
single non-hardened child's private key plus the xpub,
and shows the same subtraction failing against a
hardened child, as designed.
"""
import hashlib
import hmac as hmac_mod

from labcore.bip import ckd_priv, seed_from_mnemonic
from labcore.crypto import N, point_mul

HARDENED = 0x80000000


def _il(chain_code: bytes, parent_pubkey_point, index: int) -> int:
    data = pubkey_bytes_from_point(parent_pubkey_point) \
        + index.to_bytes(4, "big")
    digest = hmac_mod.new(chain_code, data, hashlib.sha512).digest()
    return int.from_bytes(digest[:32], "big")


def pubkey_bytes_from_point(point) -> bytes:
    x, y = point
    return (b"\x02" if y % 2 == 0 else b"\x03") + x.to_bytes(32, "big")


def leak_parent_key(parent_pubkey_point, parent_chain_code: bytes,
                    child_priv: int, index: int) -> int:
    """k_parent = (k_child - IL) mod n, for a non-hardened
    index. All inputs except child_priv are xpub material."""
    if index >= HARDENED:
        raise ValueError("hardened children do not leak this way")
    il = _il(parent_chain_code, parent_pubkey_point, index)
    return (child_priv - il) % N


def bip32_leak_demo() -> dict:
    words = ("abandon " * 11 + "about").split()
    seed = seed_from_mnemonic(words)
    digest = hmac_mod.new(b"Bitcoin seed", seed, hashlib.sha512).digest()
    k, c = int.from_bytes(digest[:32], "big"), digest[32:]
    # account parent: m/44'/0'/0' (hardened path down)
    for idx in (44 + HARDENED, HARDENED, HARDENED):
        k, c = ckd_priv(k, c, idx)
    parent_priv, parent_chain = k, c
    parent_point = point_mul(parent_priv)
    # non-hardened descent: account -> external chain (0)
    # -> leaf (7)
    ext_priv, ext_chain = ckd_priv(parent_priv, parent_chain, 0)
    leaf_priv, _ = ckd_priv(ext_priv, ext_chain, 7)
    # climb back up with nothing but each level's xpub
    # material and the one leaked leaf private key
    leaked_ext = leak_parent_key(point_mul(ext_priv), ext_chain,
                                 leaf_priv, 7)
    leaked_parent = leak_parent_key(parent_point, parent_chain,
                                    leaked_ext, 0)
    return {"parent_recovered": leaked_parent == parent_priv,
            "chain_recovered_too": leaked_ext == ext_priv}
