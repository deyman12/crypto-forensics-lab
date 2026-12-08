# labcore

Shared foundation for the lab's flagship platforms:

- `crypto.py` — secp256k1 primitives re-exported from the
  verified `tools/secp256k1_lab.py`
- `bip.py` — BIP39/BIP32 helpers from Experiment 05
- `rng.py` — the registry of weak-generator families (brainwallet,
  MWC1616 timestamp, LCG32, counter-hash) with their historical
  cases
- `stats.py` — means, deviations, 95% intervals, success rates
- `bench.py` — timing and environment capture
- `populations.py` — deterministic synthetic populations
- `fastpub.py` — Jacobian-coordinate public keys (~4x faster
  than the affine reference) plus Montgomery batch inversion
  for census workloads (measured: no gain in pure Python,
  documented in Flagship 2)
  than the affine reference on full-size scalars; outputs
  asserted identical in the test suite)
- `evidence.py` — run manifests with input hashes

Rule: platforms import from labcore; labcore never imports from
platforms.
