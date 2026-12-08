#!/usr/bin/env python3
"""Experiment 08 - Sweeper bots and mempool front-running (MODEL).

A discrete-event model of the two races described in report
sections 6.4 and 20. No real node, no real chain: a simulated
ledger, a simulated mempool, and timestamps. The point is the
*structure* of the races and which variable decides them.

Race 1 - the deposit race. A weak address (its key is computable
by anyone who knows the weakness class) receives funds. Sweeper
bots that already track the address react in seconds. The owner,
a human, reacts in tens of minutes. Result is not close.

Race 2 - the claim race (the Puzzle #66 pattern). A finder
broadcasts a claim transaction for a puzzle-style address. The
broadcast reveals the public key; the interval is public. A bot
runs an interval solver (here: the lab's real Kangaroo from
Experiment 04, on a 22-bit model interval) and, if it finishes
before the next block, rebroadcasts the same prize to itself at
a higher fee. Miners take the higher fee. The deciding variable
is solver time vs. block interval - which is why real solvers
submit claims directly to miners instead of the public mempool.
"""
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import kangaroo_interval, make_lab_puzzle  # noqa: E402
from secp256k1_lab import p2pkh_address  # noqa: E402

BLOCK_INTERVAL_S = 600  # Bitcoin's target: 10 minutes


def race_1():
    print("=== Race 1: deposit to a known weak address ===")
    events = [
        (0, "deposit of 1.0 BTC confirmed to weak address W"),
        (2, "sweeper bot A (knows W's key class) broadcasts sweep, fee 100 sat/vB"),
        (9, "sweeper bot B broadcasts competing sweep, fee 120 sat/vB"),
        (600, "block: bot B's sweep confirms (highest fee)"),
        (1800, "owner notices the deposit and opens their wallet"),
    ]
    for t, what in events:
        print(f"  t+{t:>5}s  {what}")
    print("  outcome: W is empty 30 minutes before the owner even looks.")
    print("  deciding variable: reaction time - seconds vs. human time.\n")


def race_2():
    print("=== Race 2: front-running a puzzle claim ===")
    secret, pub, lo, hi = make_lab_puzzle(22)
    print(f"  finder broadcasts claim at t+0s, fee 10 sat/vB; "
          f"next block at t+{BLOCK_INTERVAL_S}s")
    print(f"  the claim reveals the public key of a key in a 22-bit "
          f"model interval; bot starts its Kangaroo...")
    t0 = time.time()
    found, _ = kangaroo_interval(pub, lo, hi)
    solve_s = time.time() - t0
    print(f"  bot solved the interval in {solve_s:.2f}s "
          f"(found == secret: {found == secret}) and rebroadcasts "
          f"the prize to itself at fee 200 sat/vB")
    winner = "bot" if solve_s < BLOCK_INTERVAL_S else "finder"
    print(f"  block at t+{BLOCK_INTERVAL_S}s confirms the highest-fee "
          f"claim: the {winner} wins.")
    print("  deciding variable: solver time vs. block interval. At real")
    print("  puzzle scale the same race ran in 2024 (#66): the finder's")
    print("  public-mempool claim was replaced and most of the prize")
    print("  went elsewhere. Defense: submit the claim directly to a")
    print("  miner/pool, so the public key is revealed only inside a")
    print("  confirmed block, when replacement is impossible.\n")


def main():
    race_1()
    race_2()
    print("Model limits: real mempools differ in fee markets, RBF rules")
    print("and miner policy; real solver times are GPU-scale. The two")
    print("deciding variables - reaction time and solve-vs-block time -")
    print("are the ones the documented incidents turned on.")


if __name__ == "__main__":
    main()
