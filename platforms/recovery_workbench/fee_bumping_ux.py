"""Fee bumping UX: RBF and CPFP when a transaction stalls.

A stuck transaction is a UX failure, not a lost
payment. Replace-by-fee (BIP 125) lets the sender
rebroadcast the same inputs at a higher fee, while
child-pays-for-parent lets the receiver attach a
high-fee child that pays for both. The wallet
should show the bump cost up front and warn when
the bump would cost more than the payment is worth.
"""
import random


def fee_bumping_ux_demo() -> dict:
    rng = random.Random(20261213)
    # fee market: sat/vB, median 12, spike to 80
    base_fee_rate = 12
    spike_fee_rate = 80
    tx_size_vb = 140
    original_fee = base_fee_rate * tx_size_vb
    # RBF: rebroadcast at the spike rate
    rbf_fee = spike_fee_rate * tx_size_vb
    rbf_extra = rbf_fee - original_fee
    # CPFP: child of 100 vB at a rate that lifts the
    # package average to the spike rate
    child_size_vb = 100
    package_fee_needed = spike_fee_rate * (
        tx_size_vb + child_size_vb)
    cpfp_child_fee = package_fee_needed - original_fee
    cpfp_extra = cpfp_child_fee
    # confirmation time model: fee rate vs mempool
    def eta_minutes(rate):
        if rate >= 80:
            return 10
        if rate >= 30:
            return 30
        if rate >= 12:
            return 60
        return 240
    return {
        "tx_size_vb": tx_size_vb,
        "original_fee_sat": original_fee,
        "original_eta_minutes": eta_minutes(base_fee_rate),
        "rbf_fee_sat": rbf_fee,
        "rbf_extra_sat": rbf_extra,
        "rbf_eta_minutes": eta_minutes(spike_fee_rate),
        "cpfp_child_fee_sat": cpfp_child_fee,
        "cpfp_extra_sat": cpfp_extra,
        "cpfp_eta_minutes": eta_minutes(spike_fee_rate),
        "rbf_cheaper_than_cpfp": rbf_extra < cpfp_extra,
    }
