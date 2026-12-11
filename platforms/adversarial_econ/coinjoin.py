"""CoinJoin anonymity sets and PayJoin.

A CoinJoin merges many users' inputs into one
transaction with equal-valued outputs, so an outside
observer cannot tell which input funded which output:
with n equal outputs, each output's owner is hidden in
an anonymity set of n, and guessing is right 1/n of the
time. The protection collapses when amounts differ -
unequal outputs fingerprint their owners by subset-sum
- and when users consolidate afterwards. PayJoin takes
the opposite approach: a two-party transaction where
the receiver also contributes an input, breaking the
common-input-ownership heuristic that chain analysis
relies on, while looking like an ordinary payment.
"""
import math
from itertools import combinations


def anonymity_bits(participants: int) -> float:
    return math.log2(participants)


def guess_probability(participants: int) -> float:
    return 1.0 / participants


def subset_sum_matches(inputs: list, output: int) -> int:
    """How many input subsets could fund this output -
    the fingerprint unequal amounts create."""
    count = 0
    for size in range(1, len(inputs) + 1):
        for combo in combinations(inputs, size):
            if sum(combo) >= output:
                count += 1
    return count


def common_input_heuristic_holds(input_owners: list) -> bool:
    """Chain analysis assumes all inputs share one owner;
    a PayJoin transaction falsifies that by construction."""
    return len(set(input_owners)) == 1


def coinjoin_demo() -> dict:
    # 50 participants, equal 0.1 BTC outputs
    equal = [10000000] * 50
    # unequal outputs: amounts identify owners
    unequal_inputs = [30000, 50000, 120000, 200000]
    # an output of exactly 200000 could only come from
    # subsets summing to at least that; exact-match
    # subsets are the strong fingerprint
    exact = sum(
        1 for size in range(1, 5)
        for combo in combinations(unequal_inputs, size)
        if sum(combo) == 200000)
    return {
        "participants": 50,
        "anonymity_bits": round(anonymity_bits(50), 2),
        "guess_probability": guess_probability(50),
        "equal_outputs_indistinguishable": len(set(equal)) == 1,
        "exact_subset_matches_unequal": exact,
        "payjoin_breaks_common_input_heuristic":
            not common_input_heuristic_holds(
                ["sender", "receiver"]),
    }
