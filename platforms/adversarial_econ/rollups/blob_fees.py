"""EIP-4844 blob fees: separate DA fee market.

Blobs carry rollup data in a dedicated fee market:
excess blob gas accumulates when usage exceeds the
target (3 blobs/block) and price follows an
exponential curve, decoupling DA cost from execution
gas. Rollups got ~100x cheaper data posting.
"""
import math

TARGET_BLOBS = 3
MAX_BLOBS = 6
UPDATE_FRACTION = 3338477  # EIP-4844 constant (gas units)


def blob_price(excess_gas: int) -> float:
    # simplified: price = exp(excess / fraction)
    return math.exp(excess_gas / UPDATE_FRACTION)


def simulate(blocks_usage: list) -> list:
    excess = 0
    prices = []
    for used in blocks_usage:
        prices.append(blob_price(excess))
        excess = max(0, excess + (used - TARGET_BLOBS)
                     * 131072)
    return prices


def blob_demo() -> dict:
    # sustained max usage drives price up; idle decays
    hot = simulate([MAX_BLOBS] * 50)
    cool = simulate([0] * 50)
    return {
        "price_start": round(hot[0], 3),
        "price_after_50_full_blocks": round(hot[-1], 2),
        "price_idle": round(cool[-1], 3),
        "congestion_raises_price": hot[-1] > hot[0] * 2,
    }
