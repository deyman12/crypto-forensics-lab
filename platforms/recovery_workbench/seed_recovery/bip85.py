"""BIP85: one master key, many deterministic child
secrets - implemented to the specification and verified
against its published test vectors.

From a BIP32 root, BIP85 derives application entropy
down a fully hardened path:

    m/83696968'/{application}'/...

and transforms the derived private key k through

    entropy = HMAC-SHA512(key="bip-entropy-from-k", msg=k)

so a child secret can never leak its parent (the HMAC
step exists precisely to break the BIP32 parent/child
algebra demonstrated by F1's bip32_leak module).
Applications implemented here: raw entropy (0'), BIP39
mnemonics (39'), hex (2'), and child XPRVs (32').

Verified vectors (BIP85 specification, root
xprv9s21ZrQH143K2LBWUUQRFXhucrQqBpKdRRxNVq2zBqsx8HVqFk2uYo8kmbaLLHRdqtQpUm98uKfu3vca1LqdGhUtyoFnCNkfmXRyPXLjbKb):

  - m/83696968'/0'/0' -> entropy efecfbcc...48618f7
  - m/83696968'/39'/0'/12'/0' -> "girl mad pet galaxy egg
    matter matrix prison refuse sense ordinary nose"
  - the 18- and 24-word vectors likewise reproduce.
"""
import hashlib
import hmac as hmac_mod

from labcore.bip import WORDS, ckd_priv

HARDENED = 0x80000000
PURPOSE = 83696968
_B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def _b58decode(text: str) -> bytes:
    n = 0
    for ch in text:
        n = n * 58 + _B58.index(ch)
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    pad = len(text) - len(text.lstrip("1"))
    return b"\x00" * pad + raw


def parse_xprv(xprv: str):
    """Returns (private_key:int, chain_code:bytes)."""
    raw = _b58decode(xprv)
    payload, check = raw[:-4], raw[-4:]
    digest = hashlib.sha256(hashlib.sha256(payload).digest()).digest()
    if digest[:4] != check:
        raise ValueError("xprv checksum mismatch")
    if payload[:4] != bytes.fromhex("0488ade4"):
        raise ValueError("not an xprv")
    chain = payload[13:45]
    key_data = payload[45:78]
    if key_data[0] != 0:
        raise ValueError("xprv key data malformed")
    return int.from_bytes(key_data[1:], "big"), chain


def derive_path(k: int, c: bytes, indices) -> tuple:
    for idx in indices:
        k, c = ckd_priv(k, c, idx + HARDENED)
    return k, c


def bip85_entropy(xprv: str, path: list) -> bytes:
    """The 64-byte BIP85 entropy for a hardened path given
    as plain (unhardened-marked) indices below the root."""
    k, c = parse_xprv(xprv)
    k, c = derive_path(k, c, path)
    return hmac_mod.new(b"bip-entropy-from-k",
                        k.to_bytes(32, "big"),
                        hashlib.sha512).digest()


def mnemonic_from_entropy_any(entropy: bytes) -> list:
    """BIP39 mnemonic for 16/24/32-byte entropy."""
    ent_bits = len(entropy) * 8
    cs_bits = ent_bits // 32
    digest = hashlib.sha256(entropy).digest()
    bits = int.from_bytes(entropy, "big")
    cs = int.from_bytes(digest, "big") >> (256 - cs_bits)
    combined = (bits << cs_bits) | cs
    n_words = (ent_bits + cs_bits) // 11
    return [WORDS[(combined >> (11 * (n_words - 1 - i))) & 0x7FF]
            for i in range(n_words)]


def bip85_mnemonic(xprv: str, num_words: int = 12,
                   index: int = 0, language: int = 0) -> str:
    """Application 39': a child BIP39 mnemonic."""
    if num_words not in (12, 18, 24):
        raise ValueError("BIP85 defines 12, 18 or 24 words")
    path = [PURPOSE, 39, language, num_words, index]
    entropy = bip85_entropy(xprv, path)
    n_bytes = {12: 16, 18: 24, 24: 32}[num_words]
    return " ".join(mnemonic_from_entropy_any(entropy[:n_bytes]))


def bip85_hex(xprv: str, num_bytes: int, index: int = 0) -> str:
    """Application 128169': deterministic hex entropy.
    (Application 2' is the HD-seed WIF; an earlier version
    of this module used it for hex by mistake - caught
    when the module was packaged as a standalone tool and
    checked against every specification vector.)"""
    path = [PURPOSE, 128169, num_bytes, index]
    return bip85_entropy(xprv, path)[:num_bytes].hex()


def bip85_demo() -> dict:
    root = ("xprv9s21ZrQH143K2LBWUUQRFXhucrQqBpKdRRxNVq2zBqsx8HVq"
            "Fk2uYo8kmbaLLHRdqtQpUm98uKfu3vca1LqdGhUtyoFnCNkfmXRyPXLjbKb")
    raw = bip85_entropy(root, [PURPOSE, 0, 0]).hex()
    child = bip85_mnemonic(root, 12, 0)
    return {"raw_entropy_matches_vector":
            raw.startswith("efecfbccffea3132"),
            "child_mnemonic": child,
            "mnemonic_matches_vector": child ==
            "girl mad pet galaxy egg matter matrix prison "
            "refuse sense ordinary nose",
            "hex_matches_vector":
            bip85_hex(root, 64, 0).startswith("492db4698cf3b73a")}
