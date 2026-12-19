"""Monero: dual keys, stealth addresses, subaddresses.

Every ecosystem so far published a reusable address.
Monero's address is never paid directly: it carries two
public keys, a spend key B and a view key A, and each
payment goes to a one-time stealth address derived from
them. The sender picks a random r, publishes R = rG, and
pays P = Hs(rA)G + B. Only the view-key holder can
recognize the payment (Hs(aR)G + B == P), and only the
spend-key holder can spend it (x = Hs(aR) + b, xG == P).
A view key can therefore be shared for auditing without
spending power - a separation no earlier round had.

Addresses use block Base58 (8-byte chunks encoded
independently), not Bitcoin's whole-string Base58.
Subaddresses derive per-counterparty (D, C) key pairs
from the same account keys.

Honesty note: hash-to-point here is a try-and-increment
teaching model; production Monero uses a specific
Elligator-style map. The algebra and key separation are
the real construction.
"""
from platforms.recovery_workbench.multichain import _ED_P, _ed_add, _ed_mul, keccak256

L = 2 ** 252 + 27742317777372353535851937790883648493
_B58 = ("123456789ABCDEFGHJKLMNPQRSTUVWXYZ"
        "abcdefghijkmnopqrstuvwxyz")
_ENCODED_SIZES = {0: 0, 1: 2, 2: 3, 3: 5, 4: 6, 5: 7,
                  6: 9, 7: 10, 8: 11}
_DECODED_SIZES = {v: k for k, v in _ENCODED_SIZES.items()}


def encode_point(point) -> bytes:
    x, y = point
    return (y | ((x & 1) << 255)).to_bytes(32, "little")


def decode_point(data: bytes):
    from platforms.signature_forensics.ed25519 import (
        _decode_point)
    return _decode_point(data)


def hash_to_scalar(data: bytes) -> int:
    """Hs: Keccak-256 reduced mod l."""
    return int.from_bytes(keccak256(data), "little") % L


def hash_to_point(data: bytes):
    """Hp (teaching model): try-and-increment on
    Keccak-256, multiplied by the cofactor 8 into the
    prime-order subgroup."""
    counter = 0
    while True:
        digest = keccak256(data + bytes([counter]))
        try:
            point = decode_point(digest)
        except ValueError:
            counter += 1
            continue
        result = _ed_mul(8, point)
        if result != (0, 1):
            return result
        counter += 1


def block_base58_encode(raw: bytes) -> str:
    out = []
    for off in range(0, len(raw), 8):
        chunk = raw[off:off + 8]
        num = int.from_bytes(chunk, "big")
        chars = []
        while num:
            num, rem = divmod(num, 58)
            chars.append(_B58[rem])
        encoded = "".join(reversed(chars))
        out.append(encoded.rjust(_ENCODED_SIZES[len(chunk)],
                                 "1"))
    return "".join(out)


def block_base58_decode(text: str) -> bytes:
    out = bytearray()
    pos = 0
    while pos < len(text):
        take = min(11, len(text) - pos)
        chunk = text[pos:pos + take]
        if take not in _DECODED_SIZES:
            raise ValueError("invalid block base58 length")
        num = 0
        for ch in chunk:
            num = num * 58 + _B58.index(ch)
        out.extend(num.to_bytes(_DECODED_SIZES[take], "big"))
        pos += take
    return bytes(out)


def account_keys(spend_secret: int):
    """(b, B, a, A): view secret a = Hs(b)."""
    b = spend_secret % L
    a = hash_to_scalar(b.to_bytes(32, "little"))
    return b, _ed_mul(b), a, _ed_mul(a)


def monero_address(spend_pub, view_pub, prefix: int = 0x12) -> str:
    payload = bytes([prefix]) + encode_point(spend_pub) \
        + encode_point(view_pub)
    checksum = keccak256(payload)[:4]
    return block_base58_encode(payload + checksum)


def parse_monero_address(address: str):
    raw = block_base58_decode(address)
    payload, checksum = raw[:-4], raw[-4:]
    if keccak256(payload)[:4] != checksum:
        raise ValueError("address checksum mismatch")
    return payload[0], decode_point(payload[1:33]), \
        decode_point(payload[33:65])


def stealth_payment(spend_pub, view_pub, r: int):
    """Sender side: returns (R, P) - publish R, pay P."""
    big_r = _ed_mul(r)
    shared = _ed_mul(r, view_pub)
    p_point = _ed_add(
        _ed_mul(hash_to_scalar(encode_point(shared))),
        spend_pub)
    return big_r, p_point


def scan_payment(view_secret: int, spend_pub, big_r, p_point):
    """Receiver/auditor side with only the view secret:
    recognizes the payment without spending power."""
    shared = _ed_mul(view_secret, big_r)
    candidate = _ed_add(
        _ed_mul(hash_to_scalar(encode_point(shared))),
        spend_pub)
    return candidate == p_point


def one_time_secret(view_secret: int, spend_secret: int,
                    big_r) -> int:
    shared = _ed_mul(view_secret, big_r)
    return (hash_to_scalar(encode_point(shared))
            + spend_secret) % L


def subaddress_keys(view_secret: int, spend_pub,
                    account: int, index: int):
    """Per-counterparty (D, C): m = Hs(a || account ||
    index), D = B + mG, C = aD. Index (0, 0) is the
    primary address."""
    if account == 0 and index == 0:
        return spend_pub, _ed_mul(view_secret)
    m = hash_to_scalar(
        b"SubAddr" + view_secret.to_bytes(32, "little")
        + account.to_bytes(4, "little")
        + index.to_bytes(4, "little"))
    d_point = _ed_add(spend_pub, _ed_mul(m))
    c_point = _ed_mul(view_secret, d_point)
    return d_point, c_point


def monero_demo() -> dict:
    b, big_b, a, big_a = account_keys(0xC0FFEE)
    address = monero_address(big_b, big_a)
    prefix, parsed_b, parsed_a = parse_monero_address(address)
    big_r, p_point = stealth_payment(big_b, big_a, 424242)
    recognized = scan_payment(a, big_b, big_r, p_point)
    x = one_time_secret(a, b, big_r)
    spendable = _ed_mul(x) == p_point
    # a stranger's view key recognizes nothing
    _, _, a2, _ = account_keys(0xBADD00D)
    stranger = scan_payment(a2, big_b, big_r, p_point)
    # second payment to same address: unlinkable one-time keys
    _, p2 = stealth_payment(big_b, big_a, 777)
    d_point, c_point = subaddress_keys(a, big_b, 0, 1)
    sub_addr = monero_address(d_point, c_point, prefix=0x2A)
    return {
        "address": address,
        "address_length": len(address),
        "address_roundtrip": parsed_b == big_b
        and parsed_a == big_a and prefix == 0x12,
        "view_key_recognizes": recognized,
        "one_time_secret_spends": spendable,
        "stranger_recognizes": stranger,
        "payments_unlinkable": p_point != p2,
        "subaddress": sub_addr,
        "subaddress_differs": sub_addr != address,
    }
