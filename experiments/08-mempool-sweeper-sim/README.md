# Experiment 08 — Sweeper bots and mempool front-running (model)

Run:

```bash
python3 mempool_sim.py
```

A discrete-event model of the two races from report sections 6.4
and 20 — no real node, no real chain:

- **Race 1, the deposit race.** Funds land on an address whose key
  class is public knowledge. Sweeper bots react in seconds; the
  human owner reacts in tens of minutes. The address is empty
  before the owner even looks. Deciding variable: reaction time.
- **Race 2, the claim race.** Modeled on Puzzle #66 (2024), where
  a finder's public-mempool claim transaction was replaced and
  most of the prize went elsewhere. Here the bot runs the lab's
  real Kangaroo solver (Experiment 04) on a 22-bit model interval
  after the claim broadcast reveals the public key, and wins if
  it solves before the next block and outbids the fee. Deciding
  variable: solver time vs. block interval — which is why real
  solvers submit claims directly to miners, revealing the public
  key only inside a confirmed block.

Stated limits: real fee markets, replace-by-fee policy, and
GPU-scale solver times differ; the model isolates the two
variables the documented incidents actually turned on.
