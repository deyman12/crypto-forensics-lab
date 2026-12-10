"""XRP Ledger: classic addresses and family seeds.

XRP reuses the hash160 account identity but encodes it
in its own Base58 alphabet - the same characters in a
different order, chosen so addresses start with r - with
a 0x00 version byte and the usual double-SHA256
checksum. Secrets travel as family seeds: version 0x21
plus 16 bytes of entropy, encoded the same way and
starting with s. From one seed, both secp256k1 and
ed25519 accounts derive (ed25519 public keys carry a
0xED prefix byte in XRP encoding), so the same seed
controls different addresses under different algorithms
- a recovery trap when the algorithm choice is not
recorded alongside the seed.
"""
import hashlib

from labcore.crypto import hash160, pubkey_bytes

RIPPLE_ALPHABET = (
    "rpshnaf39wBUDNEGHJKLM4PQRST7VWXYZ2bcdeCg65jkm8oFqi1tuvAxyz")


def ripple_b58check_encode(payload: bytes) -> str:
    checksum = hashlib.sha256(
        hashlib.sha256(payload).digest()).digest()[:4]
    raw = payload + checksum
    num = int.from_bytes(raw, "big")
    out = ""
    while num:
        num, rem = divmod(num, 58)
        out = RIPPLE_ALPHABET[rem] + out
    pad = len(raw) - len(raw.lstrip(b"\x00"))
    return RIPPLE_ALPHABET[0] * pad + out


def ripple_b58check_decode(text: str) -> bytes:
    num = 0
    for char in text:
        num = num * 58 + RIPPLE_ALPHABET.index(char)
    raw = num.to_bytes((num.bit_length() + 7) // 8, "big")
    pad = len(text) - len(text.lstrip(RIPPLE_ALPHABET[0]))
    raw = b"\x00" * pad + raw
    payload, checksum = raw[:-4], raw[-4:]
    expected = hashlib.sha256(
        hashlib.sha256(payload).digest()).digest()[:4]
    if checksum != expected:
        raise ValueError("bad checksum")
    return payload


def classic_address(secret: int) -> str:
    return ripple_b58check_encode(
        b"\x00" + hash160(pubkey_bytes(secret)))


def family_seed_encode(entropy16: bytes) -> str:
    if len(entropy16) != 16:
        raise ValueError("family seed entropy is 16 bytes")
    return ripple_b58check_encode(b"\x21" + entropy16)


def family_seed_decode(seed: str) -> bytes:
    payload = ripple_b58check_decode(seed)
    if payload[0] != 0x21 or len(payload) != 17:
        raise ValueError("not a family seed")
    return payload[1:]


def xrp_demo() -> dict:
    address = classic_address(1)
    decoded = ripple_b58check_decode(address)
    entropy = bytes(range(16))
    seed = family_seed_encode(entropy)
    return {
        "classic_address_key1": address,
        "starts_with_r": address.startswith("r"),
        "address_payload_is_hash160":
            decoded == b"\x00" + bytes.fromhex(
                "751e76e8199196d454941c45d1b3a323f1433bd6"),
        "family_seed": seed,
        "seed_starts_with_s": seed.startswith("s"),
        "seed_roundtrip": family_seed_decode(seed) == entropy,
    }
