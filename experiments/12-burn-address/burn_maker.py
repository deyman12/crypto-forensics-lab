#!/usr/bin/env python3
"""Experiment 12 - Building a burn address, and why it burns.

Report section 13.2: a burn address is a valid-format address
with no known private key. Construction is the reverse of the
usual direction:

  1. Choose the 20-byte hash160 payload directly - here the ASCII
     string 'EaterAddressDontSend', exactly 20 bytes, in homage
     to the famous 1BitcoinEaterAddressDontSendf59kuE.
  2. Base58Check-encode version byte + payload + checksum. The
     checksum makes the string a *valid* address that wallets
     will happily send to.
  3. There is no step 3. Spending from it would require a private
     key whose public key hashes (SHA-256 then RIPEMD-160) to
     exactly those 20 chosen bytes - a preimage search over a
     160-bit target, the same wall as everything else in this lab.

The experiment also verifies the round trip: decode the address,
check the checksum, recover the ASCII payload - and confirms the
payload was chosen, not derived from any key.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from secp256k1_lab import b58check  # noqa: E402
import hashlib  # noqa: E402

B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def b58check_decode(addr):
    num = 0
    for ch in addr:
        num = num * 58 + B58.index(ch)
    raw = num.to_bytes((num.bit_length() + 7) // 8, "big")
    raw = b"\x00" * (len(addr) - len(addr.lstrip("1"))) + raw
    payload, checksum = raw[:-4], raw[-4:]
    assert hashlib.sha256(hashlib.sha256(payload).digest()).digest()[:4] == checksum
    return payload


def main():
    pattern = b"EaterAddressDontSend"
    assert len(pattern) == 20
    address = b58check(b"\x00" + pattern)
    print(f"chosen hash160 payload (ASCII): {pattern}")
    print(f"constructed burn address:       {address}")
    decoded = b58check_decode(address)
    print(f"decode round trip: version={decoded[0]:#04x}, "
          f"payload matches: {decoded[1:] == pattern}")
    print("\nWhy the funds are burned:")
    print("- The address is valid: any wallet will accept it as a")
    print("  destination, and the checksum verifies.")
    print("- No private key is known for it, by construction: the")
    print("  payload was *chosen as text*, not computed from a key.")
    print("- Spending requires finding a key whose hash160 equals")
    print("  those exact 20 bytes: a 2^160 preimage search - the")
    print("  same infeasibility as guessing a private key.")
    print("- Explorers flag famous burn addresses; directory sites")
    print("  that count their balances as 'found' are displaying")
    print("  money that can never move again.")


if __name__ == "__main__":
    main()
