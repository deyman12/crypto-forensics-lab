#!/usr/bin/env python3
"""Experiment 05b - Two missing BIP39 words: the timing curve.

Experiment 05 recovered one missing word in seconds. This script
measures, stage by stage, what changes with TWO missing words in
the lab's own mnemonic:

  Stage A - enumeration + checksum filter over all 2048^2 pairs.
            (Measured in full: it is fast, ~11 s on the lab
            machine, because a checksum check is one SHA-256.)
  Stage B - BIP32 derivation per survivor. Each survivor needs a
            PBKDF2-HMAC-SHA512 seed (2048 rounds) plus five BIP32
            steps with elliptic-curve multiplications. Timed on a
            sample of survivors, then extrapolated honestly.

The gap between the stages is the lesson: with two words missing,
the checksum leaves ~2^18 survivors, and pure-Python derivation
needs hours. That is exactly the point where real recovery work
moves to optimized/GPU tools (BTCRecover) - and where adding a
third missing word (~2^29 survivors) ends practicality even
there. All data is the lab's own synthetic wallet.

Run with --full to actually complete Stage B (hours in Python).
"""
import hashlib
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from recover_mnemonic import (WORDS, first_bip44_address,  # noqa: E402
                              mnemonic_from_entropy, mnemonic_valid)

POS_A, POS_B = 2, 7  # the two blanked positions (0-based)


def main():
    full = "--full" in sys.argv
    lab_entropy = hashlib.sha256(b"crypto-forensics-lab mnemonic demo").digest()[:16]
    words = mnemonic_from_entropy(lab_entropy)
    target = first_bip44_address(words)
    damaged = words.copy()
    damaged[POS_A] = damaged[POS_B] = "?????"
    print(f"Damaged backup: {' '.join(damaged)}")
    print(f"Target (lab wallet first BIP44 address): {target}")

    print("\n=== Stage A: enumerate 2048^2 pairs, checksum filter ===")
    t0 = time.time()
    survivors = []
    trial = damaged.copy()
    for a in WORDS:
        trial[POS_A] = a
        for b in WORDS:
            trial[POS_B] = b
            if mnemonic_valid(trial):
                survivors.append((a, b))
    dt_a = time.time() - t0
    print(f"  4,194,304 pairs checked in {dt_a:.1f}s "
          f"({4194304 / dt_a:,.0f}/s); survivors: {len(survivors):,} "
          f"(theory ~2^18 = 262,144)")

    print("\n=== Stage B: BIP32 derivation per survivor ===")
    sample_n = len(survivors) if full else 200
    found = None
    t0 = time.time()
    for i, (a, b) in enumerate(survivors[:sample_n], 1):
        trial = damaged.copy()
        trial[POS_A], trial[POS_B] = a, b
        if first_bip44_address(trial) == target:
            found = (a, b, i)
            break
    dt_b = time.time() - t0
    per = dt_b / max(1, i)
    print(f"  derived {i} survivors in {dt_b:.1f}s ({per * 1000:.0f} ms each)")
    if found:
        print(f"  RECOVERED: missing words are {found[0]!r} and {found[1]!r} "
              f"(survivor #{found[2]})")
    else:
        est_h = len(survivors) * per / 3600
        print(f"  no match in the sample; full Stage B estimate at this "
              f"rate: ~{est_h:.1f} hours (expected position of the true "
              f"pair is the middle of the survivor list)")
        print("  -> This is the GPU boundary: BTCRecover parallelizes")
        print("     Stage B across thousands of cores; pure Python cannot.")

    print("\n=== The curve, measured ===")
    print("  1 word missing : 2,048 pairs -> ~128 survivors -> seconds total")
    print(f"  2 words missing: 4,194,304 pairs -> {len(survivors):,} survivors "
          f"-> Stage A {dt_a:.0f}s + Stage B hours (Python) / minutes (GPU)")
    print("  3 words missing: ~8.6 billion pairs -> ~2^29 survivors ->")
    print("     impractical even for GPU recovery in most cases")


if __name__ == "__main__":
    main()
