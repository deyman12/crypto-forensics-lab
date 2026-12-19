"""Optimistic rollup fraud proofs: bisect to one step.

A sequencer posts a state root; challengers who
disagree play a bisection game over the execution
trace, halving the disputed segment each round until
a single step remains, which the L1 contract executes
to decide. Honest sequencers are never successfully
challenged; the cost is a 7-day withdrawal window
while challenges are possible.
"""
import hashlib


def state_root(balance: int) -> str:
    return hashlib.sha256(
        f"balance:{balance}".encode()).hexdigest()[:16]


def bisect_dispute(honest_trace: list,
                   claimed_trace: list) -> tuple:
    lo, hi = 0, len(honest_trace) - 1
    rounds = 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        rounds += 1
        if honest_trace[mid] == claimed_trace[mid]:
            lo = mid
        else:
            hi = mid
    return lo, hi, rounds


def fraud_demo() -> dict:
    # trace of balances; sequencer inflates from step 700
    honest = [1000 - i for i in range(1024)]
    claimed = [b if i < 700 else b + 500
               for i, b in enumerate(honest)]
    lo, hi, rounds = bisect_dispute(honest, claimed)
    return {
        "trace_length": 1024,
        "disputed_step": hi,
        "bisection_rounds": rounds,
        "one_step_decides": honest[hi] != claimed[hi]
        and honest[lo] == claimed[lo],
    }
