#!/usr/bin/env python3
"""Experiment 03b - Entropy audit of the MWC1616 model.

Two measurements that together explain Randstorm:

1. Statistical uniformity: across many seeds, are the outputs
   evenly distributed? (Chi-square over the top byte of the first
   output for 65,536 consecutive seeds.) Expectation: YES, roughly
   uniform. MWC1616 was a decent *statistical* generator.

2. Effective state: given only the top 16 bits of one output, how
   many seeds in a 1,000,000-seed window are consistent with it?
   Expectation: about 1,000,000 / 65,536 ~ 15 candidates. A second
   observed output then pins the seed uniquely. Statistical
   quality does not equal unpredictability when the whole system
   has only ~32 bits of state.

Synthetic model only; see randstorm_mini.py for the replay attack.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from randstorm_mini import MWC1616  # noqa: E402


def chi_square_top_byte(n_seeds=65536):
    counts = [0] * 256
    for seed in range(n_seeds):
        counts[MWC1616(seed).next_u32() >> 24] += 1
    expected = n_seeds / 256
    chi2 = sum((c - expected) ** 2 / expected for c in counts)
    return chi2, min(counts), max(counts), expected


def seed_candidates(observed_top16, window=1_000_000):
    hits = []
    for seed in range(window):
        if MWC1616(seed).next_u32() >> 16 == observed_top16:
            hits.append(seed)
    return hits


def main():
    chi2, lo, hi, exp = chi_square_top_byte()
    print("=== Statistical uniformity (top byte, 65,536 seeds) ===")
    print(f"  expected per value: {exp:.0f}; observed min {lo}, max {hi}")
    print(f"  chi-square = {chi2:.1f} (df=255; ~293 is the p=0.05 line)")
    print("  verdict: outputs look statistically uniform - in fact")
    print("  suspiciously perfect (chi-square ~0): across consecutive")
    print("  seeds the top byte is close to a permutation, a structural")
    print("  artifact of the generator, not evidence of real entropy.")

    print("\n=== Effective state: seed recovery from partial output ===")
    secret_seed = 777_777
    gen = MWC1616(secret_seed)
    out1 = gen.next_u32()
    out2 = gen.next_u32()
    cands = seed_candidates(out1 >> 16)
    print(f"  observed top 16 bits of output #1: {out1 >> 16:#06x}")
    print(f"  candidate seeds in a 1,000,000 window: {len(cands)} "
          f"(theory ~{1_000_000 // 65536 + 1})")
    narrowed = [s for s in cands
                if MWC1616(s).next_u32() == out1]
    print(f"  after matching all 32 bits of output #1: {narrowed}")
    def stream(seed, n=2):
        g = MWC1616(seed)
        return [g.next_u32() for _ in range(n)]
    final = [s for s in narrowed if stream(s) == [out1, out2]]
    print(f"  secret seed {secret_seed} recovered uniquely: {final == [secret_seed]}")
    print("\nLesson: a generator can pass every frequency test and still")
    print("be fully predictable, because predictability is about STATE")
    print("SIZE and SEEDING, not about how random the output looks.")


if __name__ == "__main__":
    main()
