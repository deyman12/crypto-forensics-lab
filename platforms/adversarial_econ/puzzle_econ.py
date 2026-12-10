"""Puzzle economics: the lottery arithmetic of Puzzle 71.

Snapshot (btcpuzzle.info, December 2026): 83 of 160
puzzles solved, 903.02 BTC still locked in the unsolved
ones. Puzzle 71 - key in [2^70, 2^71), public key
unknown, so no Kangaroo shortcut - holds 7.10 BTC. The
pool scans it in ranges of 2^45 keys (33,554,432 ranges),
has covered about 1.07%, and averages roughly
185 Bkeys/s, which the pool itself extrapolates to
~292 years for full coverage. Cloud GPUs rent at about
$0.74 per range (4x RTX 5080, 18.09 Bkeys/s, $1.362/h).

The economics are brutal and worth stating plainly:
full coverage costs ranges x cost-per-range ~ $24.8M,
and the expected spend to the find (half the space) is
~$12.4M, against a ~$360k reward at the snapshot price
(~$50,760/BTC). Every
range is a lottery ticket with negative expected value
of about 98.5%. Participants are buying entertainment,
optionality on a much higher BTC price, or both - the
model below makes the trade explicit and computes the
break-even points (price, speed, or cost per key) at
which scanning turns rational.

Contrast Puzzle 140 (public key exposed): Kangaroo
search needs ~2^70 group operations in expectation -
the same exponent as scanning Puzzle 71's 2^70 keys,
but each operation is a point addition instead of a
full key derivation + hash, and the reward is 14 BTC.
The exposed-pubkey puzzles are the only ones where the
work is even arguably priced sanely, which is why the
pool splits between them.
"""

SNAPSHOT = {
    "date": "2026-12",
    "solved": 83,
    "total": 160,
    "unsolved_btc": 903.02,
    "puzzle71_reward_btc": 7.10,
    "puzzle71_progress": 0.01073,
    "puzzle71_pool_bkeys_s": 185.29,
    "range_keys": 2 ** 45,
    "ranges_total": 33_554_432,
    "cloud_cost_per_range_usd": 0.74,
    "btc_price_usd": 50_760,
}


def expected_scan_cost_usd(ranges_total, cost_per_range):
    """Expected spend to find the key scanning random
    ranges: half the space in expectation if scanning
    without replacement and stopping at the find... no -
    the pool scans disjoint ranges and the key is
    uniformly placed, so expected ranges to scan is
    (total+1)/2. The full-coverage cost is total x
    cost. Both are reported; EV uses the expectation."""
    return (ranges_total + 1) / 2 * cost_per_range


def ev_per_range(reward_usd, ranges_total, cost_per_range):
    return reward_usd / ranges_total - cost_per_range


def breakeven_btc_price(reward_btc, ranges_total,
                        cost_per_range):
    """Price at which one range's EV is zero."""
    return ranges_total * cost_per_range / reward_btc


def years_to_cover(bits, keys_per_second, fraction=1.0):
    return fraction * 2 ** bits / keys_per_second \
        / (365.25 * 24 * 3600)


def puzzle_econ_demo() -> dict:
    s = SNAPSHOT
    reward_usd = s["puzzle71_reward_btc"] * s["btc_price_usd"]
    return {
        "snapshot": s["date"],
        "puzzle71_reward_usd": round(reward_usd),
        "expected_scan_cost_usd": round(expected_scan_cost_usd(
            s["ranges_total"], s["cloud_cost_per_range_usd"])),
        "full_coverage_cost_usd": round(
            s["ranges_total"] * s["cloud_cost_per_range_usd"]),
        "ev_per_range_usd": round(ev_per_range(
            reward_usd, s["ranges_total"],
            s["cloud_cost_per_range_usd"]), 4),
        "breakeven_btc_price_usd": round(breakeven_btc_price(
            s["puzzle71_reward_btc"], s["ranges_total"],
            s["cloud_cost_per_range_usd"])),
        "pool_years_full_coverage": round(years_to_cover(
            70, s["puzzle71_pool_bkeys_s"] * 1e9), 1),
        "pool_years_expected_find": round(years_to_cover(
            70, s["puzzle71_pool_bkeys_s"] * 1e9,
            fraction=0.5 - s["puzzle71_progress"]), 1),
    }
