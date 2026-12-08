#!/usr/bin/env python3
"""Experiment 01 - Weak wallet simulator (SYNTHETIC, OFFLINE, LAB-ONLY).

The lab CREATES its own weak wallets two ways, publishes only their
addresses into a local 'target list', then shows an attacker who knows
nothing except that list re-deriving the same keys:

1. Brainwallet:  private key = SHA256(passphrase), passphrase from a tiny
   lab dictionary of famous phrases.
2. 32-bit seed: a Mersenne-Twister-style toy generator seeded with a
   small integer, standing in for the Milk Sad class of bug.

No network. No real funds. Every key here was invented by this script.
Run:  python3 simulator.py
"""
import hashlib
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from secp256k1_lab import p2pkh_address, wif  # noqa: E402

LAB_PASSPHRASES = [
    "correct horse battery staple",   # famous xkcd example phrase
    "to be or not to be",              # famous quote
    "password1234",                    # leaked-password classic
    "satoshi nakamoto",                # obvious thematic guess
]


def brainwallet_key(passphrase):
    return int.from_bytes(hashlib.sha256(passphrase.encode()).digest(), "big")


def weak_seed_key(seed32):
    """Toy stand-in for a 32-bit-seeded PRNG wallet (Milk Sad class)."""
    rng = random.Random(seed32)
    return rng.getrandbits(256) % (2 ** 256 - 2) + 1


def main():
    print("=== Lab creates its own weak wallets ===")
    targets = {}  # address -> (kind, secret description)

    for phrase in LAB_PASSPHRASES:
        key = brainwallet_key(phrase)
        addr = p2pkh_address(key, compressed=False)
        targets[addr] = ("brainwallet", phrase)
        print(f"  brainwallet  {addr}  <- passphrase in lab dictionary")

    lab_seed = 1234  # the lab's own 'bx seed at time T' stand-in (kept tiny: pure-Python curve math is slow)
    key = weak_seed_key(lab_seed)
    addr = p2pkh_address(key)
    targets[addr] = ("weak-seed-32", str(lab_seed))
    print(f"  weak-seed    {addr}  <- 32-bit seed {lab_seed}")

    print("\n=== Attacker pass: only the address list is known ===")
    found = 0
    # Attack 1: run the dictionary
    for phrase in LAB_PASSPHRASES:
        addr = p2pkh_address(brainwallet_key(phrase), compressed=False)
        if addr in targets:
            found += 1
            print(f"  FOUND {addr}  brainwallet passphrase = {phrase!r}")
    # Attack 2: sweep the small seed space around the lab's seed window
    for seed in range(1_000, 2_000):
        addr = p2pkh_address(weak_seed_key(seed))
        if addr in targets and targets[addr][0] == "weak-seed-32":
            found += 1
            print(f"  FOUND {addr}  weak seed = {seed} "
                  f"(searched only 1,000 of 2^32 seeds and still hit the window)")
            break

    print(f"\nRecovered {found} of {len(targets)} lab wallets.")
    print("A normal wallet (uniform 256-bit key) appears in NEITHER search:")
    print("its passphrase is not in any dictionary and its seed is not small.")
    print("That asymmetry - not luck - is the whole story of 'wallet hunting'.")


if __name__ == "__main__":
    main()
