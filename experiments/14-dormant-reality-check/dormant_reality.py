#!/usr/bin/env python3
"""Experiment 14 - The dormant-wallet hunting reality check.

Question: 'old wallets are just sitting there - why not hunt
them?' This experiment answers with measurement, in three parts,
on synthetic data only:

Part 1 - Random hunting. A target set of synthetic funded
addresses, then thousands of uniform random keys. Expected hits:
zero, because the real probability per guess is ~58 million
funded addresses / 2^160 ~ 4 x 10^-41.

Part 2 - A synthetic dormant population. 2,000 lab wallets:
99.5% strong (uniform keys), 0.5% weak by construction (classic
brainwallets from famous phrases). A hunter armed with the
weakness classes from this lab (phrase tiers, small seed spaces)
finds *only the weak ones*, quickly - and finds nothing else in
the entire population no matter how long the weak-class lists
run. Hunting works exactly where entropy collapsed, and
nowhere else.

Part 3 - The economics. Extrapolation with real parameters:
at a large pool's 150 billion keys/second, the expected wait
for one random hit on any funded address is ~5 x 10^21 years; the
weak subset of real dormant wallets is the most contested
space in Bitcoin (Experiment 08: sweeper bots react in
seconds), so a weak wallet that still holds funds in 2026 is
almost always one whose weakness is not yet public knowledge.

Conclusion the numbers support: the only hunting ground where
the owner has *authorized* the hunt is the Bitcoin Puzzle -
the creator deliberately offered the funds as a prize. Every
other dormant wallet belongs to someone, dormant or not.
"""
import hashlib
import secrets
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "experiments" / "10-brain-drain"))
from brain_drain import FAMOUS, brain_key  # noqa: E402
from secp256k1_lab import N, p2pkh_address  # noqa: E402


def part1_random_hunt(guesses=4000):
    print("=== Part 1: random hunting ===")
    targets = set()
    for i in range(2000):
        k = int.from_bytes(hashlib.sha256(f"target-{i}".encode()).digest(),
                           "big") % (N - 1) + 1
        targets.add(p2pkh_address(k))
    hits = 0
    t0 = time.time()
    for _ in range(guesses):
        if p2pkh_address(secrets.randbelow(N - 1) + 1) in targets:
            hits += 1
    dt = time.time() - t0
    print(f"  {guesses:,} uniform random keys vs. 2,000 synthetic funded "
          f"addresses: {hits} hits in {dt:.0f}s")
    print("  real-world per-guess probability: ~4 x 10^-41. Zero is")
    print("  not bad luck; zero is the design.\n")


def part2_population():
    print("=== Part 2: a synthetic dormant population ===")
    weak_phrases = FAMOUS[:10]
    population = {}  # address -> class
    for phrase in weak_phrases:
        population[p2pkh_address(brain_key(phrase))] = "weak (brainwallet)"
    strong = 1990
    for i in range(strong):
        k = int.from_bytes(
            hashlib.sha256(f"dormant-strong-{i}".encode()).digest(),
            "big") % (N - 1) + 1
        population[p2pkh_address(k)] = "strong"
    print(f"  population: {len(population):,} wallets "
          f"({len(weak_phrases)} weak by construction, {strong:,} strong)")
    t0 = time.time()
    found = 0
    for phrase in FAMOUS:
        if p2pkh_address(brain_key(phrase)) in population:
            found += 1
    dt = time.time() - t0
    print(f"  phrase-tier hunt: found {found} of {len(weak_phrases)} weak "
          f"wallets in {dt:.1f}s; strong wallets found: 0")
    print("  the hunt recovered 0.5% of the population - precisely the")
    print("  fraction whose entropy had collapsed - and is blind to")
    print("  the other 99.5% forever.\n")


def part3_economics():
    print("=== Part 3: the economics ===")
    funded = 58_000_000
    space = 2 ** 160
    rate = 150e9  # a large collaborative pool, keys/second
    years = space / funded / rate / (365.25 * 24 * 3600)
    print(f"  funded addresses ~{funded:,}; address space 2^160")
    print(f"  expected wait for ONE random hit at 150 billion keys/s:")
    print(f"  ~{years:.1e} years (universe: 1.38 x 10^10 years)")
    print("  electricity for the attempt is real; the expected prize")
    print("  rounds to zero. Weak-class hunting inverts this only")
    print("  where a weakness is *known* - and known weak addresses")
    print("  are watched by sweeper bots (Experiment 08), so their")
    print("  balances are measured in seconds of lifetime, or in dust")
    print("  people send on purpose.")
    print("\nConclusion: dormant != ownerless, and random != a strategy.")
    print("The authorized hunt that actually exists is the Bitcoin")
    print("Puzzle - funds offered as a prize by their creator.")


if __name__ == "__main__":
    part1_random_hunt()
    part2_population()
    part3_economics()
