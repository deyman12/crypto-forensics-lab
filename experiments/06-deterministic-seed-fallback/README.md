# Experiment 06 — The deterministic seed fallback (Coldcard pattern)

Run:

```bash
python3 yasmarang_model.py
```

A structural model of the failure documented in Coinkite's
postmortem of the COLDCARD seed-generation flaw (research report
section 8.5), built from the public technical analyses of that
incident (the vendor postmortem and the independent code-path
autopsies):

- **The generator is real.** Yasmarang, MicroPython's software
  PRNG by Ilya Levin (public domain), is ported here exactly as
  published in MicroPython's `extmod/modrandom.c`. On the affected
  devices, the symbol the seed code believed was the hardware RNG
  resolved to this generator.
- **Its seeding was non-secret.** Per the published autopsies, the
  MicroPython copy was seeded from the chip unique ID XOR the
  SysTick counter, with the RTC time and subsecond registers as
  the remaining state — a public identifier, a clock, and a
  millisecond timer.
- **The second stream added zero entropy.** The support library's
  own Yasmarang copy started from a hard-coded state
  (`pad = 0x0a8ce26f, n = 69, d = 233`), identical on every
  affected device, and was XORed into the seed bytes. This
  experiment demonstrates the mask is byte-for-byte identical
  across "devices" — anyone can recompute it.
- **The replay.** The lab device creates a genuine BIP39 mnemonic
  through this path; knowing only the chip ID and the clock, a
  search over SysTick values 0–2999 re-derives the same wallet's
  first BIP44 address. The only unknown was a timer.

Vendor estimate for the real incident: ~40 bits of effective
entropy (Mk2/Mk3) against a 128-bit design target. This model is
deliberately simplified (fixed RTC registers, a small timer
window) and is not a reproduction of shipped firmware — the
structure, not the constants, is the lesson: **a seed is only as
strong as its weakest input, and no amount of hashing or masking
downstream can create entropy that was never collected.**
