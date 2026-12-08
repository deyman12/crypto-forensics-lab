# Experiment 05 — Recovering your own wallet (one missing word)

Run:

```bash
python3 recover_mnemonic.py
python3 two_word_timing.py        # add --full to finish Stage B (hours)
```

`two_word_timing.py` measures the two-missing-words curve on the
same lab wallet, stage by stage (measured on the lab machine):

- Stage A — enumerate all 2048² pairs and filter by checksum:
  4,194,304 pairs in ~11 seconds (~397,000/second), leaving
  261,955 survivors (theory ~2^18 = 262,144).
- Stage B — BIP32 derivation per survivor: ~40 ms each in pure
  Python, so a full Stage B is ~2.9 hours. This is the GPU
  boundary: it is exactly the stage BTCRecover parallelizes.
- Three missing words would leave ~2^29 survivors after the
  checksum — impractical even for GPU recovery in most cases.

The legitimate heart of BTCRecover-style tools, on the lab's own
wallet:

- The lab creates a real BIP39 mnemonic from lab entropy and derives
  its first BIP44 address (`m/44'/0'/0'/0/0`) with a from-scratch
  BIP32 implementation.
- The backup is then "damaged": word #8 is blanked.
- Recovery enumerates all 2048 official wordlist words in the blank,
  filters by the BIP39 checksum (only ~128 of 2048 survive for a
  12-word phrase), and derives each survivor's first address until
  it matches the known address.

Key numbers this makes concrete:

- 1 word missing: 2,048 raw candidates, ~128 after checksum — trivial.
- 2 words missing: 2048² ≈ 4.2 million raw candidates — GPU territory,
  still feasible for your own wallet.
- Phrase unknown ("mnemonic lottery"): 2^128 — the same wall as
  guessing a private key. This is why hunter tools that generate
  random mnemonics find nothing, while recovery tools that start
  from *your* almost-complete backup genuinely work.

Wordlist: `data/bip39-english.txt`, the official BIP39 English list
from the BIP39 specification repository.
