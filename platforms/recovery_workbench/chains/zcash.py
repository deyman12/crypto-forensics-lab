"""Zcash: transparent addresses and the Sapling
viewing-key hierarchy.

Zcash keeps Bitcoin's transparent layer almost intact -
same secp256k1 keys, same hash160 - but prefixes
addresses with two bytes instead of one, so transparent
addresses start t1 (P2PKH, prefix 0x1CB8) and t3
(P2SH, 0x1CBD) and can never be confused with Bitcoin's.
The shielded side is a key hierarchy designed for
selective disclosure: a spending key derives separate
spend-authorizing, nullifier-deriving, and
outgoing-viewing components; from those, an incoming
viewing key can detect and decrypt received notes but
cannot spend, and a full viewing key adds outgoing
visibility - still without spend authority. Sharing a
viewing key with an auditor reveals history without
risking funds, the opposite trade from sharing a seed.

The transparent encoding is exact. The Sapling
hierarchy below is a structural model with SHA-256
domain separation standing in for the Jubjub-curve
derivations, labeled as such.
"""
import hashlib

from labcore.crypto import b58check, hash160, \
    pubkey_bytes

T1_PREFIX = bytes([0x1C, 0xB8])
T3_PREFIX = bytes([0x1C, 0xBD])


def transparent_address(secret: int) -> str:
    payload = T1_PREFIX + hash160(pubkey_bytes(secret))
    return b58check(payload)


def transparent_p2sh(redeem_script: bytes) -> str:
    payload = T3_PREFIX + hash160(redeem_script)
    return b58check(payload)


def _derive(label: bytes, material: bytes) -> bytes:
    return hashlib.sha256(label + material).digest()


def sapling_hierarchy(spending_key: bytes) -> dict:
    ask = _derive(b"ask", spending_key)
    nsk = _derive(b"nsk", spending_key)
    ovk = _derive(b"ovk", spending_key)[:32]
    ak = _derive(b"ak", ask)
    nk = _derive(b"nk", nsk)
    ivk = _derive(b"ivk", ak + nk)
    return {
        "ask": ask, "nsk": nsk, "ovk": ovk,
        "ak": ak, "nk": nk, "ivk": ivk,
        "full_viewing_key": ak + nk + ovk,
        "incoming_viewing_key": ivk,
    }


def zcash_demo() -> dict:
    t1 = transparent_address(1)
    t3 = transparent_p2sh(b"\x51")
    keys = sapling_hierarchy(b"\x42" * 32)
    # viewing keys contain no spending component
    fvk = keys["full_viewing_key"]
    return {
        "t1_address_key1": t1,
        "t1_prefix_ok": t1.startswith("t1"),
        "t3_prefix_ok": t3.startswith("t3"),
        "ivk_len": len(keys["incoming_viewing_key"]),
        "fvk_len": len(fvk),
        "fvk_excludes_ask": keys["ask"] not in fvk,
        "hierarchy_deterministic":
            sapling_hierarchy(b"\x42" * 32)["ivk"]
            == keys["ivk"],
    }
