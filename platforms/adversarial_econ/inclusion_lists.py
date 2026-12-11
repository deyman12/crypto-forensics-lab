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
