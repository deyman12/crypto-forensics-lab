#!/usr/bin/env python3
"""Experiment 10 - The brain drain, measured by phrase tier.

Report section 7 says brainwallets fall because human phrases
live in tiny, skewed spaces. This experiment prices three tiers
against lab-created brainwallets (key = SHA256(passphrase)):

  Tier 1 - single dictionary word (the 2048-word BIP39 list as
           the dictionary): the lab's word falls in seconds.
  Tier 2 - a famous quotation: present verbatim in every phrase
           list; falls on the first page of candidates.
  Tier 3 - two words from a 200-word common list (40,000 pairs):
           position-dependent, but the whole tier is only
           minutes at lab speed - and GPU attackers test this
           tier in well under a second per million candidates.

A passphrase that is not in any tier - many words of genuine
randomness - is no longer a brainwallet in the classic sense;
it has become a (poorly stored) strong secret. The tiers are
the point: attackers do not guess phrases, they *enumerate
human habits in order*.
"""
import hashlib
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from secp256k1_lab import N, p2pkh_address  # noqa: E402

WORDS = (ROOT / "data" / "bip39-english.txt").read_text().split()

FAMOUS = [
    "to be or not to be", "may the force be with you",
    "the quick brown fox jumps over the lazy dog",
    "in the beginning god created the heavens and the earth",
    "four score and seven years ago", "i have a dream",
    "one small step for man", "let it be", "imagine all the people",
    "we the people", "give me liberty or give me death",
    "the only thing we have to fear is fear itself",
    "ask not what your country can do for you",
    "thats one small step for man one giant leap for mankind",
    "elementary my dear watson", "frankly my dear i dont give a damn",
]


def brain_key(phrase):
    return int.from_bytes(hashlib.sha256(phrase.encode()).digest(), "big") % (N - 1) + 1


def crack(target_addr, candidates, label):
    t0 = time.time()
    for i, cand in enumerate(candidates, 1):
        if p2pkh_address(brain_key(cand)) == target_addr:
            dt = time.time() - t0
            print(f"  {label}: CRACKED after {i:,} candidates in "
                  f"{dt:.1f}s -> {cand!r}")
            return i, dt
    print(f"  {label}: not found")
    return None, time.time() - t0


def main():
    print("=== Tier 1: single dictionary word ===")
    target = p2pkh_address(brain_key("galaxy"))
    crack(target, WORDS, "tier 1")

    print("\n=== Tier 2: famous quotation ===")
    target = p2pkh_address(brain_key("to be or not to be"))
    crack(target, FAMOUS, "tier 2")

    print("\n=== Tier 3: two common words (200 x 200 = 40,000 pairs) ===")
    common = WORDS[::10][:200]  # deterministic 200-word common list
    target = p2pkh_address(brain_key(f"{common[10]} {common[37]}"))
    pairs = (f"{a} {b}" for a in common for b in common)
    crack(target, pairs, "tier 3")

    print("\nAttacker economics: these tiers are tested OFFLINE against")
    print("a precomputed list of every brainwallet address that ever")
    print("held funds, at GPU rates (billions of SHA-256/second for the")
    print("hash, with fast curve math in optimized code). Lab speed here")
    print("is pure Python and still clears all three tiers in about a")
    print("minute. Research a decade ago (Brainflayer, DEF CON 23)")
    print("found nearly every funded brainwallet already drained.")


if __name__ == "__main__":
    main()
