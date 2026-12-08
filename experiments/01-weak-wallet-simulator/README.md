# Experiment 01 — Weak wallet simulator

Run:

```bash
python3 simulator.py
```

The lab creates its own weak wallets, offline, in two historical
classes:

- **Brainwallet** — private key = SHA256(passphrase), with passphrases
  taken from a tiny lab dictionary of famous phrases.
- **32-bit seed** — a toy PRNG wallet seeded with a small integer,
  standing in for the Milk Sad / `bx seed` class (CVE-2023-39910),
  where a Mersenne Twister seeded from 32-bit system time capped the
  real entropy at 2^32 no matter how long the output looked.

An "attacker" who knows only the resulting address list then
re-derives the keys: the dictionary finds the brainwallets, and a
small sweep around the seed window finds the seeded wallet.

No network, no real funds, every key invented by the script.
The point is the asymmetry: a normal 256-bit wallet is in neither
search, and no amount of extra time at these scales changes that.
