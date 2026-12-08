# Experiment 03 — Randstorm, miniaturised

Run:

```bash
python3 randstorm_mini.py
```

What this shows, on synthetic data only:

- **MWC1616 determinism.** The multiply-with-carry generator behind
  V8's `Math.random()` of the Randstorm era produces the identical
  stream for the identical seed. There is no hidden entropy.
- **Timestamp-as-keyspace.** The lab's "2012 web wallet" seeds the
  generator with its creation second. Replaying every second in a
  ±1000-second window re-derives the exact private key — because the
  search space is *time*, not 2^256.
- **Scale.** The real 2011–2015 window is ~157 million seconds.
  That is a large but completely searchable space, which is why
  Unciphered could demonstrate recovering pre-March-2012
  Blockchain.info wallets, and why their estimate was that only
  3–5% of potentially-affected wallets are *practically* attackable
  (later wallets gained extra entropy sources).

Simplifications, stated honestly: the real Randstorm chain also
includes JSBN `SecureRandom()`'s entropy pool behaviour and its RC4
output stage, plus per-browser and per-site differences. This
experiment models the core failure — a small, time-seeded state —
not any specific production wallet. Background:
`docs/RDK03-BEDAH-LENGKAP.md` Bagian 7.
