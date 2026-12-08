#!/usr/bin/env python3
"""Experiment 11 - Vanity address cost, measured.

Report section 13.1: each additional forced Base58 character
multiplies the average search cost by ~58. This experiment
measures the first two pattern lengths against a deterministic
key stream (SHA-256 of a counter, so the run is reproducible)
and extrapolates the rest honestly:

  pattern 'B'  after the leading '1': expect ~58 tries
  pattern 'Bi': expect ~58^2 = 3,364 tries

It also records the lab's keys/second, so the extrapolation to
longer patterns uses a measured rate, not a guessed one. The
safe way to make vanity addresses is exactly this - generate
full-entropy keys and *filter* - contrasted with generators
that seed small (the Profanity failure, report section 8.4).
"""
import hashlib
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from secp256k1_lab import N, p2pkh_address  # noqa: E402


def key_stream():
    i = 0
    while True:
        yield int.from_bytes(
            hashlib.sha256(f"vanity-lab-{i}".encode()).digest(), "big") % (N - 1) + 1
        i += 1


def search(pattern):
    target = "1" + pattern
    t0 = time.time()
    tries = 0
    for key in key_stream():
        tries += 1
        if p2pkh_address(key).startswith(target):
            dt = time.time() - t0
            return tries, dt, p2pkh_address(key)
    raise AssertionError


def main():
    rate = None
    for pattern, theory in (("B", 58), ("Bi", 58 ** 2)):
        tries, dt, addr = search(pattern)
        rate = tries / dt
        print(f"pattern {pattern!r}: found {addr} after {tries:,} tries "
              f"in {dt:.1f}s (theory ~{theory:,}; lab rate {rate:,.0f} keys/s)")
    print("\nExtrapolation at the measured lab rate "
          f"({rate:,.0f} keys/s, pure Python):")
    for length in (3, 4, 5, 6, 8):
        avg = 58 ** length
        seconds = avg / rate
        print(f"  {length} pattern chars: ~{avg:,} tries "
              f"-> ~{seconds:,.0f}s at lab rate; GPU tools do this "
              f"millions of times faster, but the x58-per-character "
              f"law is identical for everyone.")


if __name__ == "__main__":
    main()
