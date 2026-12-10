"""Fee-market mechanics: RBF replacement and CPFP.

A stuck transaction has two rescue paths, and they obey
different rules. Replace-by-fee (BIP125) lets the sender
rebroadcast a conflicting transaction if it pays a
higher absolute fee, a higher feerate, and at least the
incremental relay fee for its own bandwidth - the rules
that stop replacement from becoming free mempool churn.
Child-pays-for-parent needs no sender cooperation: the
receiver spends the unconfirmed output with a high fee,
and miners evaluate the package feerate - combined fees
over combined size - so the child drags the parent into
the block. The economics differ: RBF reprices one
transaction, CPFP subsidizes someone else's, and the
required child fee grows with the parent's size.
"""


def rbf_acceptable(original_fee: int, original_vsize: int,
                   replacement_fee: int,
                   replacement_vsize: int,
                   incremental_rate: float = 1.0) -> dict:
    """BIP125 core rules, simplified to one conflicting
    transaction (no descendant accounting)."""
    checks = {
        "higher_absolute_fee": replacement_fee > original_fee,
        "higher_feerate":
            replacement_fee / replacement_vsize
            > original_fee / original_vsize,
        "pays_incremental_bandwidth":
            replacement_fee - original_fee
            >= incremental_rate * replacement_vsize,
    }
    checks["acceptable"] = all(checks.values())
    return checks


def cpfp_child_fee(parent_fee: int, parent_vsize: int,
                   child_vsize: int,
                   target_package_rate: float) -> int:
    """Child fee needed for the package to reach the
    target feerate; never negative."""
    needed = target_package_rate * (parent_vsize
                                    + child_vsize)
    return max(0, int(needed) - parent_fee)


def package_rate(parent_fee: int, parent_vsize: int,
                 child_fee: int, child_vsize: int) -> float:
    return (parent_fee + child_fee) / (parent_vsize
                                       + child_vsize)


def fee_market_demo() -> dict:
    # stuck parent: 250 vB at 2 sat/vB
    parent_fee, parent_vsize = 500, 250
    # RBF: replacement same size at 10 sat/vB
    rbf = rbf_acceptable(parent_fee, parent_vsize, 2500, 250)
    # a replacement that raises feerate but not enough
    # absolute fee to cover its own bandwidth
    cheap = rbf_acceptable(parent_fee, parent_vsize, 600, 250)
    # CPFP: 150 vB child pulling package to 10 sat/vB
    child_fee = cpfp_child_fee(parent_fee, parent_vsize,
                               150, 10.0)
    rate = package_rate(parent_fee, parent_vsize,
                        child_fee, 150)
    # bigger parent, same target: child pays more
    big_child_fee = cpfp_child_fee(1000, 1000, 150, 10.0)
    return {
        "rbf_acceptable": rbf["acceptable"],
        "cheap_replacement_rejected":
            not cheap["acceptable"]
            and not cheap["pays_incremental_bandwidth"],
        "cpfp_child_fee": child_fee,
        "cpfp_package_rate": rate,
        "bigger_parent_costs_child_more":
            big_child_fee > child_fee,
        "rbf_total_fee": 2500,
        "cpfp_total_fees": parent_fee + child_fee,
    }
