"""Adaptive budget allocation from the Bayes posterior.

The fixed discovery plan spends equal-ish budgets in a fixed
order. Given evidence, the posterior (bayes.py) says where the
victim most likely lives; this module converts the posterior
into a plan - families ordered by posterior, budgets
proportional to it - and the run demonstrates the difference
on a victim the fixed plan cannot reach: an MWC timestamp
victim 900 seconds into the window, beyond the fixed plan's
300-candidate MWC budget but well inside the adaptive one.
"""
from platforms.entropy_observatory.discovery.bayes import FAMILIES as BAYES_FAMILIES
from platforms.entropy_observatory.discovery.bayes import posterior
from platforms.entropy_observatory.discovery.discovery import discover

REGISTRY = ("brainwallet", "counter-hash", "mwc1616-timestamp", "lcg32")


def adaptive_plan(evidence: dict, total_budget: int = 2400,
                  min_budget: int = 60) -> list:
    ranked = posterior(evidence)
    probs = {name: p for name, p in ranked if name in REGISTRY}
    total_p = sum(probs.values()) or 1.0
    plan = []
    for name, p in ranked:
        if name not in REGISTRY:
            continue
        budget = max(min_budget, int(total_budget * p / total_p))
        plan.append((name, budget))
    return plan


def compare(evidence, victim_pubs, fixed_plan) -> dict:
    plan = adaptive_plan(evidence)
    fixed_log = discover(victim_pubs, fixed_plan)
    adapt_log = discover(victim_pubs, plan)
    return {
        "adaptive_plan": plan,
        "fixed_found": fixed_log[-1]["matched"],
        "fixed_candidates": fixed_log[-1]["cumulative"],
        "adaptive_found": adapt_log[-1]["matched"],
        "adaptive_candidates": adapt_log[-1]["cumulative"],
    }
