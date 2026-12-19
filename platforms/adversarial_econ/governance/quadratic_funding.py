"""Quadratic funding: breadth of support beats depth.

Matching for a project is (sum of sqrt(contributions))^2
minus contributions, so 100 donors of 1 outweigh one
donor of 100. The mechanism is optimal for public
goods under truthful identity - and famously sybil-
sensitive, which is why identity systems (Round 90)
pair with it.
"""
import math


def matching(contributions: list) -> float:
    root_sum = sum(math.sqrt(c) for c in contributions)
    return root_sum**2 - sum(contributions)


def qf_demo() -> dict:
    broad = matching([1.0] * 100)
    whale = matching([100.0])
    sybil = matching([1.0] * 100)  # one actor, 100 ids
    honest_split = matching([50.0, 50.0])
    return {
        "broad_100x1_matching": round(broad, 1),
        "whale_1x100_matching": round(whale, 1),
        "breadth_wins": broad > whale,
        "sybil_gain_vs_honest": round(
            sybil - honest_split, 1),
    }
