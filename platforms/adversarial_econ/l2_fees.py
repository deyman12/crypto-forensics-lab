"""L2 fees: congestion pricing and volatility.

L2 fees have two parts: L1 data cost (blobs, passed
through) and L2 execution cost (a local EIP-1559
market). When the L2 congests, execution fees spike
while data costs stay flat; when blobs are expensive,
even an empty L2 is costly. This model simulates a
day of L2 fees under varying congestion and blob
prices.
"""
import random


def l2_fees_demo() -> dict:
    rng = random.Random(20261213)
    hours = 24
    fees = []
    for hour in range(hours):
        # congestion peaks during US/EU overlap
        congestion = 0.3 + 0.7 * (1 if 13 <= hour <= 21
                                  else 0.2)
        congestion += rng.uniform(-0.1, 0.1)
        execution_fee = 0.001 * (1 + congestion * 10)
        blob_fee = rng.uniform(0.00001, 0.0001)
        fees.append(execution_fee + blob_fee)
    avg_fee = sum(fees) / hours
    peak_fee = max(fees)
    # L1 comparison: $2-20 per tx at 20 gwei
    l1_fee = 2.0
    return {
        "hours": hours,
        "avg_l2_fee_usd": round(avg_fee, 4),
        "peak_l2_fee_usd": round(peak_fee, 4),
        "fee_volatility_ratio": round(peak_fee / avg_fee, 1),
        "l1_fee_usd": l1_fee,
        "l2_cheaper_than_l1_ratio": round(l1_fee / avg_fee, 1),
    }
