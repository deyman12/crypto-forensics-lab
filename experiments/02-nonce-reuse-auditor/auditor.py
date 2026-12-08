#!/usr/bin/env python3
"""Experiment 02 - ECDSA nonce-reuse auditor (SYNTHETIC, LAB-ONLY).

The lab signs messages with its OWN key, deliberately reusing one nonce
for two signatures, exactly like the broken signers of history
(Sony PS3 2010, Android wallets 2013). The auditor then:
  1. detects the repeated R value from the signatures alone,
  2. recovers the lab's private key with textbook algebra,
  3. verifies the recovered key by re-deriving the lab's address.

No external signatures, no third-party keys.
Run:  python3 auditor.py
"""
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from secp256k1_lab import ecdsa_sign, p2pkh_address, recover_from_nonce_reuse  # noqa: E402


def z_of(message):
    return int.from_bytes(hashlib.sha256(message).digest(), "big")


def main():
    lab_priv = int.from_bytes(hashlib.sha256(b"crypto-forensics-lab demo key").digest(), "big")
    lab_addr = p2pkh_address(lab_priv)
    print(f"Lab wallet (synthetic): {lab_addr}")

    reused_nonce = 987654321  # the fatal mistake, made on purpose
    sigs = []
    for msg in (b"lab payment one", b"lab payment two"):
        r, s = ecdsa_sign(lab_priv, z_of(msg), reused_nonce)
        sigs.append((msg, r, s))
        print(f"  signed {msg!r}: r={hex(r)[:20]}... s={hex(s)[:20]}...")

    print("\n=== Auditor: group signatures by R ===")
    (m1, r1, s1), (m2, r2, s2) = sigs
    assert r1 == r2, "expected the reused nonce to repeat R"
    print(f"  R repeats across 2 signatures -> nonce reuse detected")

    k, d = recover_from_nonce_reuse(r1, s1, s2, z_of(m1), z_of(m2))
    print(f"  recovered nonce k = {k} (actual: {reused_nonce}, match: {k == reused_nonce})")
    print(f"  recovered key matches lab key: {d == lab_priv}")
    print(f"  re-derived address: {p2pkh_address(d)} (match: {p2pkh_address(d) == lab_addr})")
    print("\nTwo public signatures + one repeated R = the whole private key.")
    print("No search was performed. This is algebra, not brute force.")


if __name__ == "__main__":
    main()
