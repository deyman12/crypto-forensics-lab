"""Restaking economics: shared security and slashing cascades.

Restaking lets the same stake secure many AVSs
(actively validated services), multiplying yield -
and multiplying correlated slashing risk. A single
AVS failure can slash stake that also secures others,
and if the same operators run many AVSs, one bug can
cascade. This model quantifies leverage (total AVS
security claimed vs underlying stake), cascade depth,
and the yield premium needed to compensate.
"""
import random


def restaking_demo() -> dict:
    rng = random.Random(20261212)
    operators = 20
    stake_per_operator = 1000.0
    avs_count = 6
    # each operator restakes into a random subset of AVSs
    assignments = {}
    for operator in range(operators):
        assignments[operator] = set(rng.sample(
            range(avs_count), rng.randint(2, 5)))
    total_stake = operators * stake_per_operator
    claimed_security = sum(
        len([o for o in range(operators)
             if avs in assignments[o]]) * stake_per_operator
        for avs in range(avs_count))
    leverage = claimed_security / total_stake
    # cascade: AVS 0 fails, slashing 20% of its operators'
    # stake; those operators also secure other AVSs,
    # whose security drops
    failed_avs = 0
    slashed_operators = [o for o in range(operators)
                         if failed_avs in assignments[o]]
    slash_fraction = 0.20
    security_after = []
    for avs in range(avs_count):
        remaining = sum(
            stake_per_operator *
            (1 - slash_fraction if o in slashed_operators
             else 1)
            for o in range(operators)
            if avs in assignments[o])
        security_after.append(remaining)
    security_before = [sum(stake_per_operator
                           for o in range(operators)
                           if avs in assignments[o])
                       for avs in range(avs_count)]
    worst_other_avs = min(
        security_after[avs] / security_before[avs]
        for avs in range(avs_count) if avs != failed_avs)
    # yield: base 3% + 0.8% per AVS secured, minus
    # expected slashing loss (1% annual failure * 20%)
    avg_avs = sum(len(v) for v in assignments.values()) / \
        operators
    gross_yield = 0.03 + 0.008 * avg_avs
    expected_loss = 0.01 * slash_fraction * avg_avs
    return {
        "operators": operators,
        "avs_count": avs_count,
        "leverage_ratio": round(leverage, 2),
        "slashed_operators": len(slashed_operators),
        "worst_other_avs_security_retained":
            round(worst_other_avs, 2),
        "avg_avs_per_operator": round(avg_avs, 1),
        "gross_yield_pct": round(gross_yield * 100, 2),
        "net_yield_pct": round(
            (gross_yield - expected_loss) * 100, 2),
    }
