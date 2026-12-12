"""Inclusion lists: proposers constrain builder censorship.

Under PBS, builders choose block contents and can
censor. Inclusion lists let the proposer mandate that
certain transactions appear in the next block unless
the builder proves them invalid or block-full.
Censorship then requires proposer and builder
collusion across slots.
"""


def validate_block(block_txs: list, inclusion_list: list,
                   capacity: int) -> bool:
    missing = [tx for tx in inclusion_list
               if tx not in block_txs]
    if not missing:
        return True
    # excused only if block is genuinely full
    return len(block_txs) >= capacity


def inclusion_demo() -> dict:
    il = ["tx-a", "tx-b", "tx-c"]
    compliant = validate_block(
        ["tx-a", "tx-b", "tx-c", "tx-d"], il, 100)
    censoring = validate_block(
        ["tx-a", "tx-d"], il, 100)
    full_block = validate_block(
        ["tx-a"] + [f"filler-{i}" for i in range(99)],
        il, 100)
    return {
        "compliant_block_valid": compliant,
        "censoring_block_invalid": not censoring,
        "full_block_excused": full_block,
    }


def inclusion_delay_demo() -> dict:
    """Delay simulation: targeted transaction under a
    40% censoring builder share, with and without
    inclusion lists."""
    import random
    rng = random.Random(20261212)
    slots = 1000
    censoring_share = 0.4
    delays_no_il = []
    for _ in range(slots):
        delay = 0
        while rng.random() < censoring_share:
            delay += 1
        delays_no_il.append(delay)
    delays_il = [0 if rng.random() >= censoring_share
                 else 1 for _ in range(slots)]
    return {
        "slots": slots,
        "censoring_builder_share": censoring_share,
        "avg_delay_slots_no_inclusion_list":
            round(sum(delays_no_il) / slots, 2),
        "max_delay_slots_no_inclusion_list":
            max(delays_no_il),
        "avg_delay_slots_with_inclusion_list":
            round(sum(delays_il) / slots, 2),
        "max_delay_slots_with_inclusion_list":
            max(delays_il),
        "censorship_resistance": "one-slot bound",
    }
