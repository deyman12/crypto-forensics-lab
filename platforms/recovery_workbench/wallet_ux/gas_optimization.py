"""Gas optimization: timing and EIP-1559, not magic.

Gas optimization is timing plus mechanics: wait
for a low base fee, use EIP-1559 with a sane
max fee and priority fee, and avoid peak hours.
The savings are real but bounded - the spread
between peak and off-peak can exceed 80% on the
same transaction - and the cost of waiting is a
delayed confirmation. Cancelling a stuck
transaction costs gas too, so the cheapest
transaction is the one sent once, at the right
time.
"""
import random


def gas_optimization_demo() -> dict:
    rng = random.Random(20261213)
    # hourly base fees over 24 hours (gwei)
    base_fees = [round(rng.uniform(10, 80), 1)
                 for _ in range(24)]
    peak = max(base_fees)
    off_peak = min(base_fees)
    # a 21000-gas transfer
    gas_used = 21000
    peak_cost_gwei = gas_used * peak / 1e9
    off_peak_cost_gwei = gas_used * off_peak / 1e9
    savings = round((1 - off_peak_cost_gwei /
                     peak_cost_gwei) * 100, 1)
    # EIP-1559: priority fee 2 gwei typical
    priority_fee = 2
    return {
        "hours": 24,
        "peak_base_fee_gwei": peak,
        "off_peak_base_fee_gwei": off_peak,
        "peak_cost_eth": round(peak_cost_gwei, 6),
        "off_peak_cost_eth": round(off_peak_cost_gwei, 6),
        "savings_percent": savings,
        "priority_fee_gwei": priority_fee,
    }
