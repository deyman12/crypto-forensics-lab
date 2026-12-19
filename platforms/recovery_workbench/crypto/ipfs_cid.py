"""IPFS content identifiers and multihash.

Content addressing names data by its hash: a CID wraps
a multihash (hash function code, length, digest) with a
version and codec, so any peer can verify received
bytes match the name they asked for - location stops
mattering, integrity is intrinsic. CIDv0 is the legacy
base58btc sha2-256 form starting Qm; CIDv1 is
multibase-prefixed, usually base32 starting bafy.
"""
import base64
import hashlib


_B58 = ("123456789ABCDEFGHJKLMNPQRSTUVWXYZ"
        "abcdefghijkmnopqrstuvwxyz")


def b58encode(data: bytes) -> str:
    n = int.from_bytes(data, "big")
    out = ""
    while n:
        n, r = divmod(n, 58)
        out = _B58[r] + out
    pad = len(data) - len(data.lstrip(b"\x00"))
    return "1" * pad + out


SHA2_256 = 0x12
DAG_PB = 0x70
RAW = 0x55


def _varint(n: int) -> bytes:
    out = bytearray()
    while True:
        byte = n & 0x7F
        n >>= 7
        if n:
            out.append(byte | 0x80)
        else:
            out.append(byte)
            return bytes(out)


def multihash(data: bytes) -> bytes:
    digest = hashlib.sha256(data).digest()
    return _varint(SHA2_256) + _varint(len(digest)) + digest


def cid_v0(data: bytes) -> str:
    return b58encode(multihash(data))


def cid_v1(data: bytes, codec: int = DAG_PB) -> str:
    raw = _varint(1) + _varint(codec) + multihash(data)
    return "b" + base64.b32encode(raw).decode().lower() \
        .rstrip("=")


def verify_content(cid: str, data: bytes) -> bool:
    return cid in (cid_v0(data), cid_v1(data),
                   cid_v1(data, RAW))


def ipfs_demo() -> dict:
    data = b"hello content addressing"
    v0 = cid_v0(data)
    v1 = cid_v1(data)
    return {
        "cid_v0": v0,
        "cid_v0_starts_qm": v0.startswith("Qm"),
        "cid_v1": v1,
        "cid_v1_starts_bafy": v1.startswith("bafy"),
        "verify_original": verify_content(v1, data),
        "verify_tampered": verify_content(v1, data + b"!"),
        "same_content_same_name":
            cid_v1(data) == cid_v1(bytes(data)),
    }
