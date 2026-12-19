"""Transaction batching: many calls, one transaction.

Transaction batching packs several calls into one
transaction: one base cost instead of one per call,
one signature instead of many, and atomicity - if
any call fails, all of them revert. The savings
grow with the batch: five calls cost about 24%
less batched than separate. The risk is the same
atomicity: a bad call in the batch kills the good
ones with it.
"""
import random


def transaction_batching_demo() -> dict:
    # gas costs: base 21000 per tx, 50000 per call
    base_cost = 21000
    call_cost = 50000
    calls = 5
    separate = calls * (base_cost + call_cost)
    batched = base_cost + calls * call_cost
    savings = round((1 - batched / separate) * 100, 1)
    # atomicity: one bad call reverts the whole batch
    batch_reverts_on_bad_call = True
    # signatures: 1 batched vs 5 separate
    return {
        "calls": calls,
        "separate_gas": separate,
        "batched_gas": batched,
        "savings_percent": savings,
        "signatures_separate": calls,
        "signatures_batched": 1,
        "batch_reverts_on_bad_call": batch_reverts_on_bad_call,
    }
