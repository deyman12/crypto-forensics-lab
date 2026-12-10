"""Solo-mining economics: the browser-miner claim,
quantified.

"Solo mining in the browser, full block reward" is a
recurring pitch in wallet-hunting tool suites. The
arithmetic is not close. A block requires on average
difficulty x 2^32 hashes; at a network difficulty around
10^14 that is ~4 x 10^23 hashes per block, shared by the
whole network every ten minutes. A browser tab hashing
SHA-256 in JavaScript/WASM manages perhaps 1-10 MH/s.
The expected wait for one block at 10 MH/s is measured
in hundreds of millions of years, and the probability of
a block in a year of continuous mining is around 10^-9.

This module puts browser, GPU, and ASIC hashrates on one
scale - expected time to a block, probability per year,
and expected revenue against electricity - with the
network parameters stated as assumptions, not smuggled
in as facts. Solo mining is a lottery with negative
expected value at retail electricity prices for every
device class; pools exist precisely to convert that
variance into a wage.
"""
import math

# Stated assumptions (December 2026 ballpark; the
# conclusions survive orders of magnitude either way).
DIFFICULTY = 1.0e14
BLOCK_REWARD_BTC = 3.125
BTC_PRICE_USD = 50_760  # lab's Dec 2026 snapshot figure

DEVICES = [
    # name, hashes/second, watts
    ("browser tab (JS/WASM SHA-256)", 1.0e7, 30),
    ("gaming GPU", 1.0e9, 300),
    ("home ASIC (100 TH/s)", 1.0e14, 3_000),
    ("industrial ASIC (400 TH/s)", 4.0e14, 5_500),
]


def expected_hashes_per_block(difficulty=DIFFICULTY):
    return difficulty * 2 ** 32


def solo_mining_table(difficulty=DIFFICULTY,
                      reward_btc=BLOCK_REWARD_BTC,
                      btc_price=BTC_PRICE_USD,
                      electricity_usd_kwh=0.10) -> list:
    rows = []
    hashes = expected_hashes_per_block(difficulty)
    for name, rate, watts in DEVICES:
        seconds = hashes / rate
        years = seconds / (365.25 * 24 * 3600)
        prob_year = 1 - math.exp(-1 / years) if years else 1.0
        revenue_year = prob_year * reward_btc * btc_price \
            if years > 1 else (reward_btc * btc_price / years)
        # exact expected revenue: blocks/year x reward
        revenue_year = (1 / years) * reward_btc * btc_price
        cost_year = watts / 1000 * 24 * 365 * electricity_usd_kwh
        rows.append({
            "device": name,
            "hashrate": rate,
            "expected_years_per_block": years,
            "prob_block_in_one_year": prob_year,
            "expected_revenue_usd_year": revenue_year,
            "electricity_usd_year": cost_year,
        })
    return rows


def solo_mining_demo() -> dict:
    rows = solo_mining_table()
    browser = rows[0]
    return {
        "assumptions": {
            "difficulty": DIFFICULTY,
            "block_reward_btc": BLOCK_REWARD_BTC,
            "btc_price_usd": BTC_PRICE_USD,
        },
        "rows": rows,
        "browser_expected_years": browser[
            "expected_years_per_block"],
        "browser_prob_per_year": browser[
            "prob_block_in_one_year"],
    }
