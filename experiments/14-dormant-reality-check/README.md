# Experiment 14 — The dormant-wallet hunting reality check

Run:

```bash
python3 dormant_reality.py
python3 hunter_tournament.py
```

`hunter_tournament.py` extends the question into a tournament:
a synthetic dormant population of 1,530 wallets (1,500 strong,
15 brainwallets, 10 toy-PRNG-seed wallets, 5 interval wallets)
is attacked by four strategies. Measured result:

- random guessing (3,000 candidates): **0 found**
- phrase dictionary: **15 found — all of them brainwallets**
- seed replay (2,000 seeds): **10 found — all of them toy-seed**
- interval walk: **5 found — all of them interval wallets**
- strong wallets recovered by any strategy: **0 of 1,500**

Each strategy recovered exactly the slice whose entropy
collapsed in its particular way. That one table is the entire
landscape of wallet hunting.

Why "just hunt old wallets" fails, measured on synthetic data:

- **Part 1 — random hunting:** thousands of uniform random keys
  against a synthetic funded-address set score zero hits, as the
  real probability per guess (~58M funded / 2^160 ≈ 4×10^-41)
  says they must.
- **Part 2 — a synthetic dormant population:** 2,000 lab wallets,
  0.5% weak by construction (famous-phrase brainwallets), 99.5%
  strong. A phrase-tier hunt recovers all of the weak ones in
  seconds and exactly **zero** of the strong ones. Hunting works
  precisely where entropy collapsed, and nowhere else.
- **Part 3 — economics:** at a large pool's 150 billion
  keys/second, the expected wait for one random hit on any
  funded address is ~5×10^21 years. And the known-weak subset is
  the most contested space in Bitcoin — sweeper bots empty such
  addresses in seconds (Experiment 08), so what remains is dust,
  spectacle deposits, and weaknesses nobody knows yet.

Dormant does not mean ownerless, and it does not mean weak. The
one hunting ground where the owner authorized the hunt is the
Bitcoin Puzzle, whose creator offered the funds as a prize —
see report section 6, and the pool's Puzzle #38 test pool for a
sanctioned way to run the real workflow end to end.
