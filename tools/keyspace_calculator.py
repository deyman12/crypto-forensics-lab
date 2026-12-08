#!/usr/bin/env python3
"""Keyspace scale calculator (Experiment 00).

Answers, with arithmetic only:
- how long a given key range takes at a given checking speed
- the chance that random guesses hit any funded address
- how a collapsed-entropy space (32 / 48 bits) compares with the full space

Usage:
  python3 tools/keyspace_calculator.py
  python3 tools/keyspace_calculator.py --bits 71 --speed 150000000000
"""
import argparse
import math

FULL_BITS = 256
FUNDED_ADDRESSES = 58_000_000  # approx. non-zero addresses, public analyses 2026
SECONDS_PER_YEAR = 365.25 * 24 * 3600


def years_to_exhaust(bits, keys_per_second):
    return (2 ** bits) / keys_per_second / SECONDS_PER_YEAR


def hit_probability(guesses):
    p_one = FUNDED_ADDRESSES / (2 ** 160)
    return 1 - (1 - p_one) ** guesses if guesses < 10**18 else guesses * p_one


def fmt_years(y):
    if y * SECONDS_PER_YEAR < 1:
        return f"{y * SECONDS_PER_YEAR * 1000:,.1f} milliseconds"
    if y < 1:
        return f"{y * SECONDS_PER_YEAR:,.1f} seconds"
    if y < 1e6:
        return f"{y:,.1f} years"
    return f"{y:.3e} years"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bits", type=int, default=None,
                    help="range size in bits (default: print the standard comparison)")
    ap.add_argument("--speed", type=float, default=2000,
                    help="keys per second (default 2000, a typical browser tool speed)")
    args = ap.parse_args()

    if args.bits:
        y = years_to_exhaust(args.bits, args.speed)
        print(f"Range 2^{args.bits} at {args.speed:,.0f} keys/s: {fmt_years(y)} to exhaust")
        return

    print("=== The full Bitcoin keyspace ===")
    print(f"Valid private keys: ~2^256 = {2**256:.3e}")
    print(f"At a typical browser-based tool demo speed (2,000 keys/s): "
          f"{fmt_years(years_to_exhaust(256, 2000))}")
    print(f"At a large puzzle pool speed (150 billion keys/s): "
          f"{fmt_years(years_to_exhaust(256, 150_000_000_000))}")
    print()
    print("=== Chance a random guess hits a funded address ===")
    for guesses in (10**6, 10**12, 10**18):
        print(f"  {guesses:.0e} guesses -> p(hit) ~= {hit_probability(guesses):.3e}")
    print()
    print("=== Why collapsed entropy is a different universe ===")
    for bits, label in ((32, "Milk Sad / bx seed (32-bit Mersenne Twister seed)"),
                        (48, "Randstorm worst-case analyses (~48 effective bits)"),
                        (66, "Bitcoin Puzzle #66 range"),
                        (70, "Bitcoin Puzzle #71 range"),
                        (256, "A normal wallet")):
        print(f"  2^{bits:<3} {label}: "
              f"{fmt_years(years_to_exhaust(bits, 150_000_000_000))} at 150 Bkeys/s")
    print()
    print("Lesson: every real-world 'find' came from a collapsed space, "
          "never from the full 2^256.")


if __name__ == "__main__":
    main()
