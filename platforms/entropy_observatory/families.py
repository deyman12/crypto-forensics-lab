"""Candidate spaces for each registered generator family.

A candidate space is a finite, budgeted iterator of parameters -
the observatory never searches unbounded spaces.
"""
import sys

from labcore import ROOT
from labcore.rng import FAMILIES

sys.path.insert(0, str(ROOT / "experiments" / "10-brain-drain"))
from brain_drain import FAMOUS  # noqa: E402
from labcore.bip import WORDS  # noqa: E402

BASE_TS = 1325376000


def candidate_space(name: str, budget: int):
    if name == "brainwallet":
        pool = (FAMOUS + WORDS[:1000])[:budget]
        return iter(pool)
    if name == "mwc1616-timestamp":
        return iter(range(BASE_TS, BASE_TS + budget))
    if name == "lcg32":
        return iter(range(budget))
    if name == "counter-hash":
        return iter(range(budget))
    raise ValueError(f"unknown family {name}")


def generate(name: str, parameter) -> int:
    return FAMILIES[name]["generate"](parameter)
