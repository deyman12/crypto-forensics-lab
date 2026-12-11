"""Tor onion service v3 addresses.

A v3 onion address is self-authenticating: 56 base32
characters encoding the service's ed25519 public key, a
two-byte checksum, and a version byte. No directory
lookup is trusted to bind name to key - the name IS the
key, so a client verifies it is talking to the right
service by the address itself. The checksum catches
typos before a connection is attempted.
"""
import base64
import hashlib

from platforms.signature_forensics.ed25519 import public_key


def onion_address(pubkey: bytes) -> str:
    if len(pubkey) != 32:
        raise ValueError("ed25519 public key is 32 bytes")
    version = b"\x03"
    checksum = hashlib.sha3_256(
        b".onion checksum" + pubkey + version).digest()[:2]
    encoded = base64.b32encode(
        pubkey + checksum + version).decode().lower()
    return encoded + ".onion"


def parse_onion(address: str):
    name = address.removesuffix(".onion")
    if len(name) != 56:
        return None
    try:
        raw = base64.b32decode(name.upper())
    except Exception:
        return None
    if len(raw) != 35 or raw[34] != 3:
        return None
    pubkey, checksum = raw[:32], raw[32:34]
    expected = hashlib.sha3_256(
        b".onion checksum" + pubkey + b"\x03").digest()[:2]
    if checksum != expected:
        return None
    return pubkey


def onion_demo() -> dict:
    seed = hashlib.sha256(b"onion service demo").digest()
    pubkey = public_key(seed)
    address = onion_address(pubkey)
    parsed = parse_onion(address)
    # typo in one character breaks the checksum or key
    typo = ("a" if address[10] != "a" else "b")
    corrupted = address[:10] + typo + address[11:]
    return {
        "address": address,
        "length": len(address),
        "round_trip": parsed == pubkey,
        "typo_detected_or_key_changed":
            parse_onion(corrupted) != pubkey,
        "self_authenticating": True,
    }
