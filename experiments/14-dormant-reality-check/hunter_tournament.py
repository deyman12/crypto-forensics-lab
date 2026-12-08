#!/usr/bin/env python3
"""Experiment 14b - Hunter strategy tournament (synthetic population).

A population of lab-created 'dormant' wallets with a known
composition, attacked by four strategies under candidate budgets.
Every wallet is synthetic; the population parameters are chosen
so the *shape* of the result matches the real landscape studied
in this lab (report sections 3-8):

  population (default): 1,530 wallets
    - 1,500 strong (uniform random keys)
    - 15 brainwallets (famous phrases / single words)
    - 10 toy-PRNG wallets (32-bit-style seed, replayable)
    - 5 interval wallets (keys inside a small known range,
      address-only - the puzzle situation at toy scale)

  strategies:
    - random guessing (budget: candidate count)
    - phrase dictionary (BIP39 wordlist + famous phrases)
    - seed replay (sweep the toy PRNG's seed space)
    - interval brute force (walk the known range)

Expected shape, and what the run shows: each strategy recovers
exactly the slice of the population whose entropy collapsed in
its particular way, and nothing else. There is no strategy -
and no budget at this scale - that touches the strong wallets.
That is the whole landscape of 'wallet hunting' in one table.
"""
import hashlib
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "experiments" / "10-brain-drain"))
from brain_drain import FAMOUS, brain_key  # noqa: E402
from secp256k1_lab import N, p2pkh_address  # noqa: E402

WORDS = (ROOT / "data" / "bip39-english.txt").read_text().split()
INTERVAL_LO, INTERVAL_HI = 2 ** 24, 2 ** 24 + 4096


def toy_prng_key(seed):
    """The population's weak generator: an LCG-expanded 32-bit
    seed (the Milk Sad class in miniature, Experiment 01)."""
    state = seed & 0xFFFFFFFF
    out = bytearray()
    while len(out) < 32:
        state = (1103515245 * state + 12345) & 0xFFFFFFFF
        out += state.to_bytes(4, "big")
    return int.from_bytes(bytes(out[:32]), "big") % (N - 1) + 1


def build_population(n_strong=1500, n_brain=15, n_seed=10, n_interval=5):
    pop = {}
    for i in range(n_strong):
        k = int.from_bytes(hashlib.sha256(f"pop-strong-{i}".encode()).digest(),
                           "big") % (N - 1) + 1
        pop[p2pkh_address(k)] = "strong"
    phrases = (FAMOUS + WORDS[:200])[:n_brain]
    for phrase in phrases:
        pop[p2pkh_address(brain_key(phrase))] = "brainwallet"
    for seed in range(100, 100 + n_seed):
        pop[p2pkh_address(toy_prng_key(seed))] = "toy-seed"
    for j in range(n_interval):
        pop[p2pkh_address(INTERVAL_LO + 733 * j + 41)] = "interval"
    return pop


def hunt_random(pop, budget=3000):
    hits = {}
    for i in range(budget):
        k = int.from_bytes(hashlib.sha256(f"guess-{i}".encode()).digest(),
                           "big") % (N - 1) + 1
        addr = p2pkh_address(k)
        if addr in pop:
            hits[addr] = pop[addr]
    return hits


def hunt_phrases(pop):
    hits = {}
    for cand in FAMOUS + WORDS:
        addr = p2pkh_address(brain_key(cand))
        if addr in pop:
            hits[addr] = pop[addr]
    return hits


def hunt_seed_replay(pop, seed_hi=2000):
    hits = {}
    for seed in range(seed_hi):
        addr = p2pkh_address(toy_prng_key(seed))
        if addr in pop:
            hits[addr] = pop[addr]
    return hits


def hunt_interval(pop):
    hits = {}
    for k in range(INTERVAL_LO, INTERVAL_HI):
        addr = p2pkh_address(k)
        if addr in pop:
            hits[addr] = pop[addr]
    return hits


def run_tournament(pop=None, budgets=None):
    pop = pop if pop is not None else build_population()
    budgets = budgets or {}
    results = {}
    for name, fn in (("random guessing", lambda: hunt_random(pop, budgets.get("random", 3000))),
                     ("phrase dictionary", lambda: hunt_phrases(pop)),
                     ("seed replay", lambda: hunt_seed_replay(pop, budgets.get("seeds", 2000))),
                     ("interval walk", lambda: hunt_interval(pop))):
        t0 = time.time()
        hits = fn()
        results[name] = (hits, time.time() - t0)
    return pop, results


def main():
    print("Building synthetic dormant population...")
    pop, results = run_tournament()
    total_by_class = {}
    for cls in pop.values():
        total_by_class[cls] = total_by_class.get(cls, 0) + 1
    print(f"population: {len(pop):,} wallets - " +
          ", ".join(f"{c}: {n}" for c, n in sorted(total_by_class.items())))
    print(f"\n{'strategy':<18} {'found':>5}  breakdown (by wallet class)")
    all_found = set()
    for name, (hits, dt) in results.items():
        by_class = {}
        for cls in hits.values():
            by_class[cls] = by_class.get(cls, 0) + 1
        all_found |= set(hits)
        breakdown = ", ".join(f"{c} {n}" for c, n in sorted(by_class.items())) or "-"
        print(f"{name:<18} {len(hits):>5}  {breakdown}   ({dt:.0f}s)")
    strong_total = total_by_class.get("strong", 0)
    strong_found = sum(1 for a in all_found if pop[a] == "strong")
    print(f"\nstrong wallets recovered by ANY strategy: "
          f"{strong_found} of {strong_total:,}")
    print("Each strategy recovered exactly its own collapsed-entropy")
    print("slice. The strong 98% is not 'harder to find' - it is in a")
    print("different mathematical universe from the weak 2%.")


if __name__ == "__main__":
    main()
