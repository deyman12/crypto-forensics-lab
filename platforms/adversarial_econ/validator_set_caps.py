"""Validator set caps: bounding the validator count.

A million validators strain gossip, aggregation and
finality. Capping the set (for example at 1,048,576
validators, or by raising the minimum stake) bounds
load but creates an entry queue and concentrates
stake. This model compares queue delay and
concentration under uncapped growth versus a cap
with churn limits.
"""
import math


def validator_set_caps_demo() -> dict:
    # churn limit: 8 validators per epoch can enter
    churn_per_epoch = 8
    epochs_per_day = 225
    daily_entries = churn_per_epoch * epochs_per_day
    # demand: 50,000 new validators want in
    demand = 50_000
    queue_days = demand / daily_entries
    # cap at 1,048,576 validators (2^20): once hit,
    # entries wait for exits
    cap = 1_048_576
    current = 1_000_000
    headroom = cap - current
    # raising minimum stake from 32 to 2048 ETH
    # consolidates: same stake, fewer validators
    total_staked = 32_000_000
    validators_at_32 = total_staked // 32
    validators_at_2048 = total_staked // 2048
    return {
        "churn_limit_per_epoch": churn_per_epoch,
        "daily_entries": daily_entries,
        "queue_days_for_50000_new_validators":
            round(queue_days, 1),
        "cap_validators": cap,
        "headroom_validators": headroom,
        "validators_at_32_eth": validators_at_32,
        "validators_at_2048_eth": validators_at_2048,
        "consolidation_factor": validators_at_32 //
            validators_at_2048,
    }
