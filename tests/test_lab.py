"""Lab verification tests.

Run:  python3 -m pytest tests/ -q   (or: python3 tests/test_lab.py)
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "experiments" / "01-weak-wallet-simulator"))
sys.path.insert(0, str(ROOT / "experiments" / "02-nonce-reuse-auditor"))

from secp256k1_lab import (  # noqa: E402
    ecdsa_sign, p2pkh_address, recover_from_nonce_reuse, wif,
)


def test_private_key_1_documented_address():
    # Publicly documented vector: private key 1, uncompressed pubkey.
    assert p2pkh_address(1, compressed=False) == "1EHNa6Q4Jz2uvNExL497mE43ikXhwF6kZm"
    assert p2pkh_address(1, compressed=True) == "1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH"


def test_wif_vector():
    # Documented WIF for private key 1 (uncompressed).
    assert wif(1, compressed=False) == "5HpHagT65TZzG1PH3CSu63k8DbpvD8s5ip4nEB3kEsreAnchuDf"


def test_brainwallet_roundtrip():
    from simulator import brainwallet_key
    key = brainwallet_key("correct horse battery staple")
    assert p2pkh_address(key, compressed=False)  # derives without error
    assert brainwallet_key("correct horse battery staple") == key  # deterministic


def test_nonce_reuse_recovery():
    priv = int.from_bytes(hashlib.sha256(b"test key").digest(), "big")
    k = 424242
    z1 = int.from_bytes(hashlib.sha256(b"a").digest(), "big")
    z2 = int.from_bytes(hashlib.sha256(b"b").digest(), "big")
    r, s1 = ecdsa_sign(priv, z1, k)
    r2, s2 = ecdsa_sign(priv, z2, k)
    assert r == r2
    kk, dd = recover_from_nonce_reuse(r, s1, s2, z1, z2)
    assert kk == k and dd == priv


if __name__ == "__main__":
    test_private_key_1_documented_address()
    test_wif_vector()
    test_brainwallet_roundtrip()
    test_nonce_reuse_recovery()
    print("all lab tests passed")
