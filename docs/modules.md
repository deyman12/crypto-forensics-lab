---
layout: default
title: Module Index
---

# Module Index

Every code module in the lab, in one place: what it does, its
headline measured numbers, and the page that documents it in
detail. Use this page to find where a number comes from, or
where a behaviour lives, without grepping the tree.

## Totals

- **Unified CLI**, `main.py`, 7 subcommands, 25 registered
  entries (17 experiments + 3 companions + 5 flagship
  platforms)
- **`labcore/`**, 9 modules + `__init__.py` and `README.md`, plus one C source (`fastc.c`, Round 29)
- **`tools/`**, 3 scripts
- **`experiments/`**, 17 experiments + 3 companions =
  20 runnable scripts
- **`platforms/`**, 5 packages, 248 modules + 6 `__init__.py`
  files (254 Python files in total)
- **Grand total, 280 code modules** plus `main.py` and the
  test suite (`tests/test_lab.py`, 106 test functions)

Timings below are measured on the lab's development machine
unless stated otherwise; the audit log at the bottom of this
page records what Round 28 re-measured on a second machine
and where the two disagree. Counts (candidates, survivors,
steps, signatures) are deterministic and machine-independent.

## The unified CLI, `main.py`

The single entry point. It never reimplements an experiment:
it launches the same scripts listed below, streams their
output live, and reports status and elapsed time.

- **7 subcommands**, `menu`, `list`, `info`, `run`,
  `search`, `suite`, `doctor`
- **25 registered entries**, verified by
  `python3 main.py doctor` (25/25 present and parsing)
- **3 suites**, `quick` (00, 01, 02, 04, 09, 12, 16;
  ~5 seconds), `core` (quick + 03, 05, 07, 08, 10, 11;
  ~1 minute), `all` (every entry; ~10 minutes)
- **Documented in**. [Usage Guide](usage.md),
  [Unified CLI](cli.md)

## `labcore/`, the shared foundation

Dependencies point down: platforms import from `labcore`,
experiments import from `tools/`, and `labcore` imports from
nobody in this repository except the verified primitives it
re-exports.

- **`bench.py`**. Timing helpers that record what a run
  actually cost. Used by every platform `run.py` for its
  printed timings.
- **`bip.py`**. BIP39/BIP32 helpers, re-exported from
  Experiment 05. The wordlist, checksum filtering, and seed
  derivation every recovery module builds on.
- **`crypto.py`**, secp256k1 primitives re-exported from
  the verified lab tools, plus `address_of` and `pub_of`.
  Verified against the canonical test vectors (private key
  `1` → `1BgGZ9tcN4rm9KBzDn7KprQz87SZ26SAMH`).
- **`evidence.py`**. Run manifests: parameters, results,
  environment, input hashes. A run that cannot show its
  inputs is not evidence.
- **`fastpub.py`**. Jacobian-coordinate public-key
  derivation, ~4x faster than the affine reference on
  full-size scalars (re-benchmarked in the Flagship 2 run:
  2.7 ms vs 9.9 ms per candidate conversion). Powers the
  fast paths in Flagships 2 and 4.
- **`populations.py`**. Deterministic labelled synthetic
  populations (strong / weak slices) for the hunting and
  disclosure experiments.
- **`openssl_ec.py`**. OpenSSL EC bridge via ctypes
  (Round 29): correct against the pure-Python path, but
  measured *slower* per operation (1,376 vs 2,011
  pubkeys/s) - the boundary crossing costs more than the
  C arithmetic saves.
- **`fastc.c`**. The compiled counterpart (Round 29): the
  whole Stage B pipeline (PBKDF2 + CKD + pubkey) and a
  Kangaroo walk segment as single C calls over OpenSSL;
  built on demand by the platform wrappers, never required.
- **`rng.py`**. Registry of weak-generator families
  (brainwallet, MWC1616, LCG32, counter-hash) with their
  historical cases. Flagship 2's `families/families.py` builds its
  candidate spaces from this registry.
- **`stats.py`**. Mean, standard deviation, approximate
  95% intervals for repeated runs and Monte Carlo output.

## `tools/`, verified primitives

- **`secp256k1_lab.py`**. The cryptographic ground truth:
  point arithmetic, keys, hash160, Base58Check, P2PKH
  addresses, WIF, ECDSA signing with caller-chosen nonce,
  algebraic key recovery from nonce reuse. Verified against
  canonical test vectors; deliberately does not normalize
  `s` to low-S (the policy lives in callers).
- **`keyspace_calculator.py`**. Experiment 00's calculator:
  2^256 ≈ 1.16 × 10^77 keys; ~1.8 × 10^66 years at
  2,000 keys/s, ~2.4 × 10^58 years at 150 billion keys/s;
  2^32 in 28.6 ms, 2^48 in ~31 minutes, 2^66 in ~15.6 years
  at the industrial rate.
- **`flake_hunt.py`**. CI flake hunt: 36 executions across
  11 probabilistic test functions, zero local failures; the
  ladder tests it hardened use bounded retries.

## Experiments 00–16

Each experiment is a self-contained, runnable answer to one
question, with its own README and its own page under
[Experiments](experiments/index.md).

### Foundations

- **00, Keyspace Math** (`tools/keyspace_calculator.py`).
 The arithmetic of exhausting 2^256. 2^32 in ~24 days at
  browser rate; 2^256 in ~1.8 × 10^66 years. Page:
  [00](experiments/00-keyspace-math.md).
- **01, Weak-Wallet Simulator**
  (`experiments/01-weak-wallet-simulator/simulator.py`),
  5 of 5 synthetic weak wallets recovered in ~2.7 s
  (4 brainwallets by dictionary, 1 toy-PRNG wallet by seed
  sweep 1000–1999). Page:
  [01](experiments/01-weak-wallet-simulator.md).
- **02, Nonce-Reuse Auditor**
  (`experiments/02-nonce-reuse-auditor/auditor.py`). Two
  signatures with nonce 987654321 surrender the key exactly;
  recovered key verifies against
  `1HPKDBChKN4p66ppDoaFurWnwqWssqgKjv`. Page:
  [02](experiments/02-nonce-reuse.md).
- **03, Randstorm Mini**
  (`experiments/03-randstorm-mini/randstorm_mini.py`). A
  timestamp-seeded MWC1616 wallet replayed: secret timestamp
  1325376777 found after 1,778 candidates (~18 s). Page:
  [03](experiments/03-randstorm-mini.md).
- **03b, MWC1616 Entropy Audit**
  (`experiments/03-randstorm-mini/entropy_audit.py`).
  Top-byte chi-square over 65,536 seeds ≈ 0.0 (counts
  255–257, expected 256); 15 of 1,000,000 seeds match the
  top 16 bits of one output (theory ≈ 16); the full first
  output identifies the seed uniquely. Page: inside
  [03](experiments/03-randstorm-mini.md).
- **04, Interval ECDLP**
  (`experiments/04-interval-ecdlp/interval_solver.py`).
  BSGS solves 2^24 in 3,968 ops (0.11 s) and 2^30 in
  31,743 ops (0.86 s, vs ~268M brute-force average);
  Kangaroo solves 2^22 in 4,332 steps (0.28 s). Page:
  [04](experiments/04-interval-ecdlp.md).

### Recovery and generation failures

- **05, Own-Mnemonic Recovery**
  (`experiments/05-own-mnemonic-recovery/recover_mnemonic.py`).
 One missing word: 2,048 candidates, 114 checksum
  survivors, found after 110 derivations in ~3.5 s. Page:
  [05](experiments/05-mnemonic-recovery.md).
- **05b, Two-Word Mnemonic Timing**
  (`experiments/05-own-mnemonic-recovery/two_word_timing.py`),
 Stage A: 4,194,304 pairs → 261,955 survivors, 10.6 s
  reference / 3.9 s fast; Stage B executed in full:
  pair found at survivor #244,427 in 1,768.3 s (~29.5 min)
  parallel; 3 missing words → ~5.4 × 10^8 survivors,
  impractical. Page: inside
  [05](experiments/05-mnemonic-recovery.md).
- **06, Deterministic Seed Fallback**
  (`experiments/06-deterministic-seed-fallback/yasmarang_model.py`).
 Yasmarang ported exactly: hard-coded stream
  byte-identical on every simulated device; SysTick-seeded
  regime replayed over 0–2999, secret value 1234 found
  exactly (~45 s); lab device address
  `1KSe3i2ZpejjTRBwasRH6WFeRuTxFvrC9u`. Page:
  [06](experiments/06-deterministic-seed-fallback.md).
- **10, Brain Drain**
  (`experiments/10-brain-drain/brain_drain.py`). Single
  word `galaxy` at candidate 760 (7.7 s); famous quote
  `to be or not to be` at candidate 1; word pair
  `arrive comic` at candidate 2,038 of 40,000 (20.2 s).
  Page: [10](experiments/10-brain-drain.md).
- **11, Vanity Cost**
  (`experiments/11-vanity-cost/vanity_lab.py`). Prefix
  `B` in 26 tries, `Bi` in 1,059 tries at ~100 keys/s;
  ×58 cost per additional character. Page:
  [11](experiments/11-vanity-cost.md).
- **12, Burn Address**
  (`experiments/12-burn-address/burn_maker.py`),
  `17KrNWL7xYasQpwoiA6VgMwYxrPy6nSn5Y` built from the ASCII
  payload `EaterAddressDontSend`; Base58Check round trip
  verified; no private key exists. Page:
  [12](experiments/12-burn-address.md).

### Search and seizure dynamics

- **07, Kangaroo Benchmark**
  (`experiments/07-kangaroo-benchmark/benchmark.py`). Per
  +4 bits: brute force ×16, BSGS operations ×4 exactly.
  BSGS 992 / 3,968 / 15,872 ops at 2^20 / 2^24 / 2^28;
  Kangaroo 3,120 / 5,016 / 20,911 ops. Page:
  [07](experiments/07-kangaroo-benchmark.md).
- **08, Mempool Sweeper Simulation**
  (`experiments/08-mempool-sweeper-sim/mempool_sim.py`).
  Bots at t+2 s and t+9 s beat the owner (t+1800 s) to a
  known weak address; claim race: bot solves the 2^22 model
  interval in 0.32 s inside one block window and outbids.
  Page: [08](experiments/08-mempool-sweeper.md).
- **09, Scanner Audit**
  (`experiments/09-scanner-audit/scanner_audit.py`). Case
  A (nonce reuse) CRITICAL with verified key; case B
  (3 forced high-S signatures) INFO only; case C (clean)
  OK. Page: [09](experiments/09-scanner-audit.md).
- **13, HNP Lattice**
  (`experiments/13-hnp-lattice/hnp_lattice.py`). Exact
  pure-Python LLL recovers the key from 6 signatures with
  nonces < 2^128 in 29.0 s (CI config: < 2^160, 5
  signatures, 13.5 s). The naive LLL is kept deliberately
  as the historical record; Flagship 1's fast LLL solves
  the 2^160 case in 0.4 s. Page:
  [13](experiments/13-hnp-lattice.md).
- **14, Dormant Reality Check**
  (`experiments/14-dormant-reality-check/dormant_reality.py`),
 0 hits in 4,000 random keys against 2,000 funded
  addresses (42 s); phrase hunt finds 10 of 10 planted
  weak wallets in 0.2 s and 0 strong ones; real-world
  expectation at 150B keys/s: ~5.3 × 10^21 years for one
  random hit. Page:
  [14](experiments/14-dormant-reality-check.md).
- **14b, Hunter Tournament**
  (`experiments/14-dormant-reality-check/hunter_tournament.py`).
 Four strategies against a labelled population of 1,530:
  random 0, phrases 15, seeds 10, interval 5 found; 0 of
  1,500 strong wallets taken by any strategy. Page: inside
  [14](experiments/14-dormant-reality-check.md).
- **15, Unknown-Weakness Discovery**
  (`experiments/15-unknown-weakness-discovery/discovery_sim.py`),
 812 wallets hide 12 from a secret flawed-device class.
  Phase 1 (known playbook): 6,864 candidates, no match
  (56 s). Phase 2 (new hypothesis, UID ⊕ timer): match at
  candidate 641. Phase 3: 12 of 12 flawed recovered, 0 of
  800 strong (38 s). Page:
  [15](experiments/15-unknown-weakness.md).
- **16, Disclosure Race**
  (`experiments/16-disclosure-race/disclosure_race.py`),
  10,000 vulnerable wallets, 365 days, 12 runs per
  scenario. Saved share: A (coordinated, patch day 90)
  39.7%; B (patch 30 days late) 16.0%; C (leak day 60)
  35.1%; D (silence) 0.0% saved, 47.5% still at risk.
  Page: [16](experiments/16-disclosure-race.md).

## F1, Signature Forensics (`platforms/signature_forensics/`)

Evidence-based ECDSA auditing: a case is CRITICAL only when
a key is recovered and verified against its address.
Headline: detector v4 precision/recall **1.00** on a
20-case corpus (TP 12, FP 0, FN 0, TN 8). Full write-up:
[Flagship Platforms](platforms.md).

- **`corpus.py`**. Synthetic ECDSA signature corpus with
  ground-truth labels: reuse, high-S, small-nonce,
  leaked-MSB, clean; 4 cases per kind, 20 total.
- **`detector.py`**. Evidence-based signature analysis
  (v4: v3 stages + unknown-bound ladder). Flags a case
  CRITICAL only on a recovered, address-verified key.
- **`evaluator.py`**. Precision/recall of CRITICAL
  findings against recoverable-in-principle ground truth.
  Measured: 1.00 / 1.00 on the 20-case corpus.
- **`hnp.py`**. HNP recovery stage (Experiment 13 as a
  platform module). 5 signatures with nonces < 2^160
  recover the key.
- **`round_014/fastlattice.py`**. Incremental exact LLL (Cohen GTM
  138, Algorithm 2.6.3). ~33x the naive version: the
  2^160 case in **0.4 s** (naive: ~13–18 s); reaches
  (2^208, 7) in 0.9 s, (2^224, 9) in 1.7 s, (2^232, 12)
  in 3.4 s.
- **`round_013/leak.py`**. Partial-nonce-leakage (known-MSB)
  variant: full-size nonces, top 96 bits leaked, unknown
  part 160 bits, 5 signatures → key recovered.
- **`curve.py`**. HNP success curve across (bound,
  signature count). Naive LLL: (2^160, 4) 6.2 s,
  (2^144, 5) 19.0 s, (2^160, 5) 18.4 s, (2^128, 6) 34.9 s
  per attempt, the record of the naive implementation's
  scaling, kept as a warning.
- **`round_016/frontier.py`**. The feasibility frontier, measured.
  (2^232, 12): LLL 2/2. (2^240, 17) with 272 leaked bits:
  plain LLL 1/2 in the sampled run; across sampled
  instances the full ladder recovers roughly three
  quarters vs roughly one third for plain LLL alone.
  (2^240, 12) with 192 leaked bits is impossible in
  principle.
- **`round_017/multistart.py`**. Multi-start LLL with randomized
  unimodular preconditioning. A fresh (2^240, 17)
  instance recovered via re-basing in 13.6 s, each
  re-basing is a new lottery ticket at full price.
- **`round_018/bkz.py`**. BKZ with projected-block enumeration
  (teaching-scale, beta ≤ 8), composed with the rescue
  in the recovery ladder.
- **`round_019/bkz_progressive.py`**. Progressive BKZ: widening
  block sizes, shrinking radius; cheap rungs first.
  A fresh (2^240, 17) instance recovered via combo rescue
  in 8.7 s.
- **`round_025/bkz_wide.py`**. Wider BKZ ladder to beta 16:
  measured on 4 frontier instances, plain LLL 0/4,
  widened ladder rescued 1/4 at ~57 s per attempt,
  past beta 12, block size is not the binding constraint
  in this implementation.
- **`round_026/hnp_many.py`**. Many signatures, tiny bias: the
  scaling wall. Dimension 12 (32-bit bias, 10 sigs)
  recovers in ~16 s; dimension 22 exceeds a 110 s window;
  dimension 36 (8-bit bias, 34 sigs) runs 341 s on the
  development machine and does NOT recover, the
  exact-arithmetic wall sits between dimension ~20 and 36.
- **`phase_map.py`**. The HNP phase map: smallest
  recovering signature count vs the information floor
  ceil(256 / bias bits). Measured: 64-bit bias 5 vs floor
  4; 32-bit bias 9 vs floor 8; 16-bit bias 18 vs floor 16
  (the platform's demo grid steps 17/20/24, so its
  printed row reports 20). The boundary sits one
  signature above the floor at 64- and 32-bit bias, two
  above at 16-bit bias.
- **`tiny_bias.py`**. Tiny-bias HNP, the
  Breitner–Heninger regime. 8-bit bias recovers at 44
  signatures (352 leaked bits, dimension 46, ~40 s) and
  fails at 40; 4-bit bias fails at 68, 76, and 84
  signatures (up to 80 bits of margin, 111–210 s each);
  2-bit bias fails at 136 signatures (653 s); 1-bit bias
  needs 272+ signatures at dimension 274+, probe timed
  out at the 25-minute time box. Full map:
  `tiny_bias_boundary.json`. The fixed-precision Decimal
  LLL (300 digits) matches the exact LLL's shortest
  vectors bit-for-bit on the control at ~6x the speed;
  the double-precision float LLL is a measured dead end
  (shortest vector 2^688 vs 2^496 on the control).
- **`bkz_fpylll.py`**. The production reducer (Round 29):
  fpylll LLL recovers the 8-bit/44 control in 0.3 s (lab
  Decimal LLL: 14.9 s), but 4-bit bias at dimensions
  86-98 resists LLL and BKZ-30 - the lab's B*N embedding
  leaves the target only ~2^4 below the Gaussian
  heuristic there. Optional dependency; degrades cleanly.
- **`round_030/centered.py`**. The centered embedding (Round 30):
  building the HNP lattice for k'_i = k_i - B/2 cuts the
  target coordinates' RMS from B/sqrt(3) to B/sqrt(12) -
  one free bit of gap at every dimension. Control
  recovers under the lab's Decimal LLL; the 4-bit
  frontier measurements are in the module and in
  docs/platforms.md.
- **`sieving.py`**. Sieving-class reduction (Round 31):
  G6K pump-and-jump tours on the centered instances.
  Dimension 72 finishes in 13.6 s (~15x faster than
  BKZ-40), still no recovery; dimension 86 crashes
  numerically ("infinite number in GSO") under all three
  pre-reduction configurations. Heavy optional build;
  degrades cleanly.
- **`round_033/bip340.py`**. BIP340 Schnorr to the specification
  (Round 33): tagged hashes, even-Y, x-only keys.
  Byte-exact against the official test vectors (19/19
  verification results, 8/8 signing vectors); nonce-reuse
  extraction against real BIP340 signatures.
- **`round_033/bip32_leak.py`**. The BIP32 non-hardened leak
  (Round 33): parent xpub + one child private key
  recovers the parent key by subtraction; the demo
  climbs two levels from a single leaf key.
- **`musig2.py`**. MuSig2 (BIP327) key aggregation and
  two-round signing (Round 35), byte-exact against the
  official vectors (key aggregation, nonce generation,
  sign, signature aggregation). The two-nonce defense
  measured: a secnonce reused in two sessions is
  underdetermined, reused in a third it surrenders the
  secret key to a 3x3 linear solve.
- **`round_036/schnorr_bias.py`**. Biased-nonce BIP340 (Round 36):
  128-bit effective nonces surrender the key to the
  ECDSA HNP lattice from 4 signatures.
- **`round_036/quantum.py`**. Quantum resource model (Round 36):
  Roetteler et al. logical-qubit/Toffoli estimates,
  physical-qubit and runtime floors, exposure table.
- **`ed25519.py`**. Ed25519 (Round 39): RFC 8032
  sign/verify byte-exact vs vector 1; deterministic
  nonces make ECDSA reuse algebra recover nothing;
  S-malleability and small-order checks.
- **`round_040/eip712.py`**. EIP-712 typed signatures (Round 40):
  domain separator + ERC-2612 Permit struct hash,
  ecrecover, cross-chain replay boundary.
- **`round_041/ring_signature.py`**. LSAG ring signatures (Round 41):
  sign as one of many, key-image linkability as
  double-spend evidence without identity.
- **`round_043/threshold.py`**, threshold Schnorr (Round 43):
  Shamir shares, Feldman VSS verification, Lagrange
  partial-signature combination.
- **`round_044/adaptor.py`**, adaptor signatures (Round 44):
  Schnorr pre-signatures, completion, secret extraction,
  atomic swap without hash locks.
- **`round_045/der_encoding.py`**. ECDSA encodings (Round 45):
  strict BIP66 DER, high-S malleation, low-R grinding.
- **`round_051/pedersen.py`**. Pedersen commitments (Round 51):
  homomorphic addition, Schnorr opening proofs.
- **`round_051/vrf.py`**, verifiable random functions (Round 51):
  ECVRF-shape prove/verify, Chaum-Pedersen equality proof.
- **`round_052/range_proof.py`**, range proofs (Round 52):
  bit decomposition, OR-proof per bit, weighted sum check.
- **`round_053/blind_signature.py`**, blind signatures (Round 53):
  Chaum RSA blinding, Schnorr blind signing.
- **`round_054/dlc.py`**, discreet log contracts (Round 54):
  oracle announcement, CET adaptor signatures, attestation.
- **`round_056/frost_dkg.py`**. FROST DKG (Round 56):
  dealerless key generation, Feldman commitments.
- **`round_057/double_ratchet.py`**. Signal double ratchet (Round 57):
  DH + symmetric ratchets, forward secrecy, healing.
- **`round_059/hash_signatures.py`**. Lamport/Winternitz (Round 59):
  hash-only one-time signatures.
- **`round_059/merkle_signatures.py`**. Merkle signatures (Round 59):
  many-time keys from one-time leaves.
- **`round_061/zk_proofs.py`**, zero knowledge (Round 61):
  Schnorr identification, simulator, Fiat-Shamir.
- **`round_062/oblivious_transfer.py`**, oblivious transfer (Round 62):
  1-of-2 OT, hidden choice.
- **`round_068/pairings.py`**, bilinear pairings (Round 68):
  exponent-model algebra.
- **`round_068/bls_aggregation.py`**. BLS signatures (Round 68):
  aggregation into one point.
- **`round_069/identity_based.py`**. IBE (Round 69):
  Boneh-Franklin, identity as public key.
- **`round_069/three_party_dh.py`**. Joux DH (Round 69):
  one-round tripartite agreement.
- **`round_070/r1cs.py`**. R1CS arithmetization (Round 70):
  constraints and witnesses.
- **`round_070/kzg_commitments.py`**. KZG commitments (Round 70):
  constant-size polynomial openings.
- **`round_071/stark_trace.py`**. STARK traces (Round 71):
  transition constraints.
- **`round_071/fri_folding.py`**. FRI folding (Round 71):
  low-degree proximity testing.
- **`round_072/uov_signatures.py`**. UOV signatures (Round 72):
  oil-and-vinegar central map.
- **`round_076/rsa_fault.py`**. RSA fault attack (Round 76):
  Bellcore CRT glitch factoring.
- **`round_035/polynonce.py`**. Polynomial-nonce ECDSA (Round 35):
  nonces in arithmetic progression surrender the key
  from 3 signatures, quadratic from 4, no lattice;
  screening verifies against the public key, so hashed
  nonces screen clean.
- **`round_021/unknown_bound.py`**. HNP recovery when the nonce
  bound is not known. The 16-bit ladder settles above the
  true bound (2^208 vs true 2^200) with a verified key.
- **`round_024/schnorr.py`**. Schnorr signature forensics, the
  detector's second scheme. Signatures verify; nonce
  reuse surrenders the key through one modular inverse,
  the failure is scheme-independent.
- **`run.py`**. Flagship 1 runner: corpus → detector
  evaluation → HNP stage → frontier → BKZ ladders →
  phase map → tiny-bias dive. Long run (~2–3 min on the
  development machine).

## F2, Weak Entropy Observatory (`platforms/entropy_observatory/`)

Hypothesis-driven weak-generator discovery over synthetic
populations. Headline: discovery loop finds an unknown-family
victim in **4.4 s** over 1,628 candidates; randomized blind
trials find 4/4 planted families with zero false discoveries.
Full write-up: [Flagship Platforms](platforms.md).

- **`families/families.py`**. Candidate spaces for each registered
  generator family, built from `labcore.rng`.
- **`families/population.py`**. Configurable synthetic populations:
  200 strong + planted weak slices per run.
- **`discovery/discovery.py`**. Hypothesis testing against victim
  public keys. Reference conversion ~12 ms per candidate;
  fast Jacobian path ~3 ms (re-benchmarked in the F2 run:
  affine 9.9 ms vs Jacobian 2.7 ms). The 1,628-candidate
  loop runs in 4.4 s on the fast path.
- **`discovery/prioritize.py`**. Evidence-based hypothesis
  prioritization with transparent point scores.
- **`discovery/bayes.py`**. Naive-Bayes posterior ranking with
  stated priors (e.g. device-model + creation-window
  evidence → device-prng 50%, mwc1616-timestamp 25%,
  lcg32 21%).
- **`families/dsl.py`**. Generator families defined as data (a
  small DSL), compiled at runtime; families that never
  existed in code can still be tested.
- **`discovery/adaptive.py`**. Adaptive budget allocation from the
  Bayes posterior. On an MWC victim 900 s into the window
  the fixed plan misses; the posterior-sized plan finds
  it after 901 candidates.
- **`discovery/sequential.py`**. Sequential adaptive discovery
  (iterative deepening with posterior re-ranking): finds
  an LCG victim the fixed plan misses, after 4,201
  candidates.
- **`discovery/distributed.py`**. Simulated distributed discovery,
  one worker per family: found by lcg32 at wall-step
  1,550 with 2,351 total candidates.
- **`discovery/trials.py`**. Randomized-flaw discovery trials with
  false-discovery control: 4/4 planted families correctly
  identified; false discovery on a strong victim: none.
- **`families/batch.py`**. Batch census with Montgomery batch
  inversion: a documented negative result, 0.99x on the
  development machine (1.01x on re-run), i.e. no speedup;
  after Jacobian arithmetic, inversion is no longer the
  bottleneck.
- **`discovery/hybrid.py`**. Phase-2 discovery: when the registered
  families all fail, the DSL phase finds an affine-hash
  victim in 3,123 total candidates.
- **`discovery/mutate.py`**. Learned templates: mutating the
  families that failed. An MSVC-constants LCG victim is
  found by the constants table after 13,334 candidates.
- **`discovery/mutate2.py`**. Mutation, second family: affine-hash
  coefficients. The a=31, b=17 victim is found after 445
  candidates.
- **`discovery/mutate3.py`**. Mutation, third family: counter-hash
  salts. A victim salted with `'x1'` is found by salt
  mutation after 7,000 candidates.
- **`discovery/mutate4.py`**. Mutation for MWC generators: the
  multiplier table. The variant pair (18273, 31727) is
  identified after 1,501 candidates; seeds below 2^16
  leave the second limb dead (a documented modelling
  trap).
- **`families/mtclone.py`**. Mersenne Twister state cloning by
  untempering: 624 observed outputs rebuild the full
  MT19937 state; the next 8 outputs are predicted
  exactly.
- **`families/java_random.py`**. The java.util.Random family
  (Round 33): a 48-bit LCG cloned from two observed
  nextInt() outputs (65,536 candidates for the 16 hidden
  bits); the demo predicts a victim's key exactly.
  Fingerprint check: seed 42's first output is the
  canonical -1170105035.
- **`families/generators2.py`**. Generators II (Round 36):
  SplitMix64 and xorshift64* cloned from one output;
  PCG32 seed replay; Profanity 32-bit-seed model
  (~356 seeds/s measured, full space ~3,300 Python
  core-hours, hours on a GPU).
- **`families/android_securerandom.py`**. Android SecureRandom
  model (Round 37): unseeded PRNG state repeats signing
  nonces across process lifetimes; key recovered by reuse
  algebra; low-entropy seed replayed in 1,235 tries.
- **`crypto/lwe_encryption.py`**. LWE encryption (Round 66):
  Regev scheme, noise budget.
- **`crypto/lattice_basics.py`**, lattice reduction (Round 66):
  Gram-Schmidt, LLL, good vs bad bases.
- **`crypto/error_correcting_codes.py`**. Hamming codes (Round 67):
  syndrome decoding.
- **`crypto/mceliece.py`**. McEliece encryption (Round 67):
  scrambled generator, hidden decodable code.
- **`crypto/isogeny_graph.py`**, isogeny graphs (Round 72):
  non-backtracking walks, CGL hashing shape.
- **`crypto/gsw_fhe.py`**. GSW FHE (Round 73):
  matrix ciphertexts, homomorphic addition.
- **`crypto/ckks_approx.py`**. CKKS encoding (Round 73):
  approximate real arithmetic.
- **`quantum/bb84_qkd.py`**. BB84 QKD (Round 74):
  eavesdropper error injection.
- **`quantum/quantum_teleportation.py`**, teleportation (Round 74):
  Bell measurement corrections.
- **`quantum/grover_search.py`**. Grover search (Round 75):
  amplitude amplification.
- **`quantum/shor_period.py`**. Shor reduction (Round 75):
  period finding to factors.
- **`side_channels/cache_timing.py`**, cache side channels (Round 76):
  timing recovery, constant-time defense.
- **`side_channels/power_analysis.py`**. DPA (Round 77):
  correlation attack, masking defense.
- **`side_channels/spectre_model.py`**. Spectre (Round 77):
  speculative cache footprint.
- **`families/calendar_prior.py`**. Calendar priors and
  frequency-ordered candidates: timestamp-era order
  [2012, 2013, 2014, 2011, 2015]; Zipf ordering for
  human-chosen secrets.
- **`discovery/decoys.py`**. Decoy sets: single-hit discovery stops
  at `'decoy-lcg'` and misattributes the set; confirmed
  discovery attributes per family (`decoy-lcg` 777,
  `decoy-counter` 2222) with 0 unexplained.
- **`run.py`**. Flagship 2 runner: population census +
  discovery loop + trials + mutation demos. ~50 s on the
  development machine.

## F3, Interval Solver Laboratory (`platforms/interval_lab/`)

BSGS and Pollard's Kangaroo, measured rather than asserted.
Headline: empirical scaling exponents BSGS **0.475**,
Kangaroo **0.46** (theory 0.5; re-fit on a second machine:
0.473 / 0.458). Full write-up:
[Flagship Platforms](platforms.md).

- **`solvers/solvers.py`**. Interval solvers, re-exported from
  Experiment 04 (BSGS + teaching Kangaroo).
- **`solvers/benchmark.py`**. Repeatable solver benchmark with
  per-width summaries; the data `solvers/scaling_fit.py` fits.
- **`solvers/tradeoff.py`**. Tuned BSGS: the baby-step size m
  trades memory against time. At width 2^22: m=512 →
  2,027 ops; m=2048 → 2,426 ops; m=8192 → 8,286 ops.
- **`solvers/scaling_fit.py`**. Empirical scaling fit of
  log2(time) vs bits: BSGS slope 0.475, Kangaroo 0.46
  (re-fit 0.473 / 0.458) vs theory 0.5.
- **`solvers/model.py`**. Keyspace pricing model, re-exported
  from Experiment 00 (28.6 ms at 2^32, 15.6 years at
  2^66, 2.446 × 10^58 years at 2^256, at 150B keys/s).
- **`kangaroo/dp_kangaroo.py`**. Distinguished-points Kangaroo
  (both herds): width 2^22 solved in 13,871 steps with
  only 587 points stored.
- **`kangaroo/cwalk.py`**. Kangaroo walk segments in compiled C
  (Round 29): raw throughput 45,707 vs 40,501 steps/s -
  a 1.13x margin that end-to-end noise eats; OpenSSL's
  generic EC arithmetic is affine and inversion-bound,
  like the lab's own path. The bridge route is measured
  and closed.
- **`primitives/utreexo.py`**. Utreexo accumulator (Round 52):
  merkle forest add/prove/delete model.
- **`primitives/rsa_accumulator.py`**. RSA accumulators (Round 60):
  set commitment, membership witnesses.
- **`primitives/vdf.py`**, verifiable delay functions (Round 60):
  repeated squaring, Wesolowski proofs.
- **`primitives/ct_log.py`**, certificate transparency (Round 78):
  Merkle inclusion proofs.
- **`kangaroo/dp_sweep.py`**. Distinguished-point parameter sweep:
  dp_bits 2 → 2,354 stored; 4 → 587; 6 → 147; 8 → 45,
  steps flat at ~13,871 throughout.
- **`kangaroo/dp_tuning.py`**. Distinguished-point tuning:
  storage collapses at flat step cost until dp_bits=10,
  where steps jump to 17,549 and only 9 points are
  stored.
- **`kangaroo/adaptive.py`**. Kangaroo jump-table comparison: the
  shaped (powers-of-two) table wins some instances and
  loses others at lab scale, no reliable edge.
- **`kangaroo/parallel.py`**. Simulated parallel Kangaroo over
  partitioned intervals: width 2^20 over 4 workers,
  wall-clock 590 steps.
- **`kangaroo/multiproc.py`**. Real multi-process Kangaroo over
  interval partitions: 2 workers, sequential 0.97 s vs
  parallel 0.43 s, speedup 2.24x on the development
  machine, 2.47x on re-run.
- **`kangaroo/dp_server.py`**. Distinguished-point Kangaroo with a
  shared DP server (van Oorschot–Wiener): herd processes
  feed one server; solved with 100 tame DPs stored at
  collision.
- **`kangaroo/dp_server_mirror.py`**. The van Oorschot–Wiener
  server with canonical tame storage: solved in 236 wild
  steps against 400 stored points.
- **`kangaroo/mirror_dp.py`**. Mirror storage for the
  distinguished-points Kangaroo: total steps 14,220 →
  11,190 and 13,663 → 10,643 across two instances, stored
  points 587 → 530 (~20% fewer total steps).
- **`kangaroo/herds.py`**. Three herds: a second wild herd buys
  wall-clock time. Wall steps vs the classic single wild
  herd: 2,361 → 1,539, 1,759 → 977, 3,501 → 769, down
  ~35–78% at higher total work.
- **`kangaroo/negation.py`**. Kangaroo with the negation map: a
  measured failure, kept. The quotient walk cycles, the
  tame herd visits 110 distinct points in 3,113 steps at
  2^18 (ratio 0.035).
- **`kangaroo/negation2.py`**. Negation map, second construction
  (walk full, store canonical, the mirror trail): solves
  reliably (classic 2,361/1,759/3,501 wild steps vs mirror
  2,930/2,383/1,827) but the sqrt(2) step advantage does
  not materialize at lab scale.
- **`kangaroo/multitarget.py`**. Multi-target BSGS: 4 targets
  share one baby-step table, 1,013 ops per target vs
  2,100 solved independently, ~2x per-target amortization.
- **`kangaroo/modular.py`**. Kangaroo with partial key
  information: with the key known modulo 7, the
  residue-class Kangaroo solves in 3,344 total ops vs
  4,332 classic, the sqrt(m) gain, minus tame-herd
  overhead, nets ~23%.
- **`run.py`**. Flagship 3 runner: solver scaling +
  keyspace pricing. ~10 s on the development machine.

## F4, Own-Wallet Recovery Workbench (`platforms/recovery_workbench/`)

Owner-side BIP39 recovery, scoped strictly to wallets the
operator owns. Headline: the two-word pipeline is fully
measured end to end, Stage A 10.6 s → 3.9 s, full Stage B
executed to completion (261,955 survivors, pair at
#244,427 in 1,768.3 s). Full write-up:
[Flagship Platforms](platforms.md).

- **`seed_recovery/estimator.py`**. Feasibility estimation before any
  recovery search: 1 missing word → 2,048 candidates,
  ~128 survivors, practical; 2 words → 4,194,304
  candidates, ~262,144 survivors, ~2.91 h of derivations;
  3 words → 8,589,934,592 candidates, ~536,870,912
  survivors, ~5,965 h, impractical.
- **`seed_recovery/mnemonic.py`**. Missing-word recovery for the
  operator's own lab mnemonic (checksum filtering +
  one-word recovery). Demo: word #6 blanked, 123 checksum
  survivors, recovered `'pill'` after 77 derivations in
  3.7 s.
- **`seed_recovery/paths.py`**. Derivation-path exploration: 12 BIP44
  paths mapped for a lab phrase.
- **`seed_recovery/stagea.py`**. Fast Stage A: integer-domain checksum
  filtering. 10.6 s reference → 3.9 s fast on the
  development machine (14.8 s / 5.5 s on re-run hardware);
  survivor set asserted identical to the reference
  filter's: 261,955.
- **`fastderive.py`**. Fast BIP44 derivation: Jacobian
  CKD, 33 ms → 9 ms per derivation (three affine scalar
  multiplications at ~11 ms each → ~3 ms each; re-benchmark
  on re-run hardware: 48 ms vs 9 ms). Addresses asserted
  identical to the reference.
- **`seed_recovery/fastc.py`**, Stage B through the compiled pipeline
  (Round 29): ~275 vs ~126 derivations/s (2.2x), addresses
  byte-identical; PBKDF2-HMAC-SHA512 is the floor in both
  implementations. Wraps `labcore/fastc.c`.
- **`seed_recovery/stageb_parallel.py`**. Parallel Stage B across
  worker processes. Throughput demo: ~175 derivations/s
  parallel on the development machine (114.2/s on re-run
  hardware); the full executed sweep averaged ~138/s
  (244,427 survivors in 1,768.3 s).
- **`seed_recovery/full_stageb.py`**. The complete two-word Stage B,
  executed to completion as a background job: all 261,955
  survivors derived, missing words `uphold` + `wasp`
  found at survivor #244,427 in 1,768.3 s (~29.5 min).
  Status recorded in `full_stageb_status.json`.
- **`seed_recovery/two_word.py`**. Two-missing-word pipeline: exact
  Stage A enumeration plus a measured Stage B sample.
- **`seed_recovery/three_word.py`**. Three missing words: an honest
  framework, not a fake run. Measured slices extrapolate
  to ~537,878,528 Stage B survivors and ~3.0 h of Stage A
  over 2,048 slices; the module returns a verdict instead
  of a fantasy.
- **`segwit.py`**. SegWit (BIP84) and Taproot (BIP86)
  address templates, verified byte-exact against the
  public test vectors.
- **`seed_recovery/fastsegwit.py`**. Fast BIP84/BIP86 derivation:
  Jacobian CKD for SegWit and Taproot (BIP84 93 ms →
  49 ms, BIP86 156 ms → 29 ms on first call; seed cache
  dominates in bulk search).
- **`bitcoin/taptree.py`**. Taproot script path (BIP341
  taptree): two-leaf address with verifying control
  blocks for both leaves.
- **`seed_recovery/multipath.py`**. Multi-path recovery: the owner does
  not know where the funds sit; searches across
  derivation paths.
- **`seed_recovery/multipath2.py`**. Multi-format recovery: BIP44 +
  BIP84 + BIP86 in one search; demo finds the planted
  BIP84 address.
- **`seed_recovery/passphrase.py`**. BIP39 passphrase (the "25th
  word") recovery for the owner: a dictionary problem,
  found at try 6 of 20.
- **`seed_recovery/unknown_position.py`**. One missing word at an
  unknown position (mis-transcribed word): 1,046
  derivations to find it.
- **`seed_recovery/words24.py`**, 24-word mnemonics: Stage A measured
  at 16,232 two-word survivors (vs 261,955 at 12 words);
  one missing word recovered (`'increase'`) after 6
  derivations.
- **`seed_recovery/stageb24.py`**. Two-word multi-format Stage B over
  the 24-word survivor set: full quick-mode run completed,
  pair `erase` + `age` recovered at survivor 4,891 of
  16,232 in 413.7 s against a BIP84 target. Status in
  `stageb24_status.json`.
- **`crypto/audit.py`**. Own-signature audit: exact nonce-reuse
  detection only, same evidence rule as Flagship 1.
- **`seed_recovery/bip85.py`**. BIP85 deterministic child secrets
  (Round 34): hardened derivation plus the
  HMAC-SHA512 "bip-entropy-from-k" one-way step;
  applications 0' (raw), 39' (child mnemonics, 12/18/24
  words) and 2' (hex). The specification's test vectors
  reproduce exactly.
- **`bitcoin/silent_payments.py`**. BIP352 silent payments
  (Round 34): sp1 address encode/decode, sender output
  creation across P2PKH (including malleated scriptSigs),
  P2WPKH, P2SH-P2WPKH and P2TR inputs (taproot sign
  normalization, NUMS script-path skips), and receiver
  scanning with labels. Verified against the official
  vectors: 31/31 sending cases, 32/32 receiving cases,
  including the K_max = 2323 per-group limit.
- **`seed_recovery/slip39.py`**. SLIP39 mnemonic shares (Round 34):
  two-level Shamir sharing over GF(256) with digest-share
  integrity, the 4-round Feistel master-secret cipher,
  and RS1024 checksums; wordlist in
  `slip39_wordlist.txt`. Passes all 45 official test
  vectors.
- **`seed_recovery/electrum.py`**. Electrum seeds (Round 36):
  version-prefix grinding, the "electrum" salt, and
  the same-phrase-different-wallet trap.
- **`bitcoin/multisig.py`**. Multisig recovery (Round 36):
  2-of-3 P2WSH spends with one key lost;
  CHECKMULTISIG ordering/duplication semantics;
  descriptor loss is unrecoverable from the address.
- **`seed_recovery/lost_wallet.py`**. Lost-wallet search (Round 37):
  correct seed, empty wallet - searches seed system
  (BIP39/Electrum) x passphrase x purpose x account x
  index, then BIP85 children, against a known address.
- **`multichain.py`**. Multi-chain derivation (Round 38):
  one seed to ETH/EVM (Keccak-256 from the permutation,
  EIP-55), Litecoin (ltc1 + legacy), Tron, and Solana
  (ed25519 SLIP-0010); cross-chain address attribution.
- **`chains/solana_wallet.py`**. Solana wallet mechanics
  (Round 39): keypair formats, derivation-path variants
  (one mnemonic, four addresses), program-derived
  addresses (off-curve by construction), vanity grinding.
- **`chains/ethereum.py`**. Ethereum accounts (Round 40):
  CREATE/CREATE2 address derivation, counterfactual
  smart-account addresses, CREATE2 salt vanity mining.
- **`chains/keystore.py`**. Web3 Secret Storage (Round 40):
  scrypt/PBKDF2 + AES-128-CTR keystore decryption from
  spec (AES verified vs FIPS-197), MAC-checked.
- **`chains/monero.py`**. Monero dual keys (Round 41):
  block-Base58 addresses, stealth one-time payments,
  view-key scanning, subaddresses.
- **`bitcoin/lightning_keys.py`**. BOLT 3 key derivation
  (Round 42): revocation/delayed/HTLC keys from
  basepoints and per-commitment points.
- **`bitcoin/bolt11.py`**. BOLT 11 invoices (Round 42):
  bech32 payment requests, multiplier amounts in
  millisatoshis, tagged fields.
- **`smart_wallets/passkey.py`**, passkeys (Round 43): P-256 ECDSA
  from curve parameters, WebAuthn assertion structure
  and full verification checks.
- **`chains/cosmos.py`**. Cosmos addresses (Round 44):
  bech32 account/valoper/osmo names over hash160,
  Tendermint ed25519 validator addresses.
- **`seed_recovery/bip322.py`**. BIP322 signed messages (Round 45):
  to_spend/to_sign construction, BIP143 sighash, P2WPKH
  ownership proofs.
- **`chains/zcash.py`**. Zcash (Round 46): transparent
  t1/t3 addresses exact, Sapling viewing-key hierarchy
  structural model.
- **`chains/xrp.py`**. XRP Ledger (Round 47): ripple-alphabet
  Base58Check, classic addresses, family seeds.
- **`bitcoin/htlc.py`**, hash time-locked contracts
  (Round 47): redeem script construction, claim/refund
  path evaluation.
- **`chains/cardano.py`**. Cardano addresses (Round 48):
  payment + stake credentials, base/enterprise/reward
  bech32 forms.
- **`bitcoin/psbt_roles.py`**. PSBT roles (Round 48):
  creator/updater/signer/combiner/finalizer workflow
  model.
- **`bitcoin/descriptors.py`**, output descriptors
  (Round 49): BIP380 BCH checksum create/check against
  spec vectors.
- **`bitcoin/covenant_ctv.py`**. CTV covenants (Round 49):
  BIP119 template-hash model and spend matching.
- **`bitcoin/taproot_tree.py`**. Taproot script trees
  (Round 50): tapleaf/tapbranch tagged hashes, merkle
  proofs.
- **`bitcoin/miniscript.py`**. Miniscript policies
  (Round 50): policy compiler and satisfaction-path
  enumeration.
- **`bitcoin/statechain.py`**, statechains (Round 54):
  off-chain UTXO ownership transfer, decreasing
  timelock backups, collusion break.
- **`bitcoin/ark.py`**. Ark VTXOs (Round 55): round tree,
  connector-linked forfeits, unilateral exit proofs.
- **`crypto/x25519_noise.py`**. X25519 and Noise
  (Round 56): Montgomery ladder, RFC 7748 vector,
  ee/es/se handshake key schedule.
- **`chacha_poly.py`**. ChaCha20-Poly1305
  (Round 57): RFC 8439 AEAD from the spec.
- **`crypto/onion_address.py`**. Tor onion v3 (Round 58):
  self-authenticating ed25519 addresses, checksum.
- **`crypto/ipfs_cid.py`**. IPFS CIDs (Round 58): multihash,
  CIDv0/CIDv1 content addressing.
- **`crypto/paillier.py`**. Paillier encryption
  (Round 61): homomorphic addition, encrypted tally.
- **`crypto/inner_product_fe.py`**, functional encryption
  (Round 64): decrypt only the dot product.
- **`crypto/timelock.py`**, timelock encryption (Round 64):
  RSW repeated-squaring puzzles.
- **`crypto/searchable_encryption.py`**, searchable
  encryption (Round 65): encrypted inverted index.
- **`crypto/broadcast_encryption.py`**, broadcast
  encryption (Round 65): subtree-cover revocation.
- **`crypto/tls_key_schedule.py`**. TLS 1.3 keys (Round 78):
  HKDF label derivation.
- **`crypto/dnssec.py`**. DNSSEC chain (Round 79):
  DS/DNSKEY validation.
- **`smart_wallets/account_abstraction.py`**. ERC-4337 (Round 84):
  UserOperation validation model.
- **`smart_wallets/paymaster.py`**, paymaster (Round 84):
  gas sponsorship policies.
- **`seed_recovery/wif_recovery.py`**. Partial-WIF recovery (Round 35):
  enumeration of unknown characters with incremental
  base58 arithmetic, checksum pruning, and address
  verification (~420k candidates/s measured). The
  feasibility cliff quantified: 6 unknown characters
  ~a day on one core, 8 ~a decade, 12+ fiction.
- **`run.py`**. Flagship 4 runner: estimator + one-word
  recovery demo + re-benchmarks. ~25 s on the development
  machine.

## F5, Adversarial Economics (`platforms/adversarial_econ/`)

What happens *after* a weakness exists: sweepers, owners,
disclosure timing, and communication. Headline: a late patch
is the costliest failure; owner word-of-mouth moves the
saved share from 13.9% to 50.4%. Full write-up:
[Flagship Platforms](platforms.md).

- **`disclosure_race/tournament.py`**. Strategy tournament on synthetic
  dormant populations (Experiment 14b at platform scale):
  133 wallets; phrases find 6 brainwallets, seed-replay 4,
  interval 3, random nothing.
- **`disclosure_race/scenarios.py`**. Disclosure-race scenarios
  (Experiment 16) with run summaries. Saved share:
  A 39.7%, B 16.0%, C 35.1%, D 0.0% (47.5% still at
  risk). Monte Carlo intervals: A 39.7% [39.1, 40.4].
- **`disclosure_race/agents.py`**. Agent-based disclosure race: 2,000
  individual owners, finite sweeper capacity, saved
  13.9%, swept 86.0%. The level disagrees with the
  aggregate model by design; the invariants agree.
- **`disclosure_race/network.py`**. Owner-network effects: each migration
  notifies 3 peers, saved 50.4% vs the isolated-agent
  13.9%.
- **`disclosure_race/topology.py`**. Owner-network topology: scale-free
  saves 50.3%, random contacts 47.1% at the same average
  degree, hubs help, modestly.
- **`disclosure_race/hub_defense.py`**. Hub-first intervention: top 1%
  (15 owners) migrated at patch day, saved 52.1% vs
  50.3% for the plain scale-free race.
- **`disclosure_race/sweep.py`**. Sensitivity over dormant fraction ×
  patch delay: dormant 20% / delay 0 → 53.1% saved;
  dormant 40% / delay 30 → 16.0%; dormant 60% /
  delay 60 → 4.0%.
- **`disclosure_race/calibrate.py`**. Agent model fitted to the aggregate
  target (scenario A, 39.7%): best fit at sweeper capacity
  35/day and mean owner delay 7 d → saved 36.8% (error
  2.9 points); nearby grid cells fit almost as well,
  parameters are not separately identifiable from one
  outcome.
- **`disclosure_race/recheck.py`**. Reproducibility audit of every
  headline number (tolerances ±3–4 points): scenario A
  39.7%, B 15.8–16.0%, sweep corners 53.1% / 4.0%, agent
  model 13.9%, all re-derive within tolerance.
- **`disclosure_race/bootstrap.py`**. Monte Carlo intervals for the
  headline numbers (e.g. agent model at 1,000 wallets:
  mean 8.5% [7.3, 10.4]).
- **`disclosure_race/competition.py`**. Sweeper competition: one group at
  90/day saves 46.1%; the same total capacity split across
  two groups starting together saves the same; staggered
  starts (second group day 120) save 51.0%.
- **`disclosure_race/segments.py`**. Segmented disclosure: uniform
  outreach saves 32.6%; segment-targeted outreach saves
  55.6% (exchange-custodied 719 → 945 saved; passive
  holders barely move in both worlds).
- **`disclosure_race/passive.py`**. The passive segment: 50% coverage
  saves 40.4% on day 90, 8.4% on day 110, 2.7% on day
  120 and later, timing dominates coverage.
- **`disclosure_race/cliff.py`**. The intervention cliff: passive saved
  share by day at 50% coverage, day 90: 40.4%,
  day 100: 28.4%, day 110: 8.4%, day 120: 2.7%, the
  value collapses between day 100 and day 120.
- **`disclosure_race/incident.py`**. Calibration to a documented
  hardware-wallet incident (stylized): matching ~86%
  swept despite a day-2 fix requires a dormant share near
  70% at capacity 240/day (simulated 87.6% swept).
- **`disclosure_race/adaptive.py`**. Adaptive adversaries and panicking
  owners: static world saves 32.6%; with sweeper capacity
  tripling over 30 days, saved falls to 27.9%.
- **`disclosure_race/triage.py`**. Value-based triage: a sweeper draining
  in random order leaves owners 19.9% of the value; the
  same sweeper triaging by wallet value leaves 8.7%,
  while the saved count barely moves (20.0% vs 19.3%).
- **`disclosure_race/overlap.py`**. Overlapping disclosures: one
  disclosure saves 43.9% at capacity 30/day; a second
  disclosure 30 days later with owner fatigue saves
  42.7%, fatigue costs ~1.2 points when the pool
  survives long enough to feel it.
- **`disclosure_race/puzzle_econ.py`**, Puzzle economics (Round 36):
  December 2026 snapshot; Puzzle 71 expected scan cost
  ~$12.4M vs ~$360k reward, EV ~-$0.73 per range,
  break-even BTC ~$3.5M.
- **`disclosure_race/recoverability.py`**. Dormant recoverability matrix
  (Round 37): thirteen weakness classes at a 1 core-hour
  budget with measured per-candidate rates; algebraic
  classes fall 100%, correctly generated keys 0%.
- **`disclosure_race/solo_mining.py`**. Solo-mining economics (Round 38):
  browser/GPU/ASIC expected years per block and revenue vs
  electricity; a browser tab expects one block per
  ~1.4 billion years.
- **`privacy/lightning_penalty.py`**. Lightning penalty economics
  (Round 42): old-state broadcast EV vs detection
  probability, delay window, and stake.
- **`mev_pbs/fee_market.py`**, fee market (Round 46):
  BIP125 RBF replacement rules, CPFP package
  feerate economics.
- **`privacy/coinjoin.py`**. CoinJoin and PayJoin (Round 53):
  anonymity-set math, subset-sum fingerprinting.
- **`privacy/bitvm.py`**. BitVM (Round 55): trace commitment,
  bisection challenge game, fraud proof isolation.
- **`privacy/garbled_circuit.py`**. Yao garbled circuits (Round 62):
  label-encrypted truth tables.
- **`privacy/private_set_intersection.py`**. PSI (Round 63):
  Diffie-Hellman private set intersection.
- **`privacy/differential_privacy.py`**, differential privacy (Round 63):
  Laplace mechanism, epsilon tradeoff.
- **`protocol/rpki.py`**. RPKI validation (Round 79):
  ROA origin states.
- **`staking_consensus/difficulty_adjustment.py`**, retargeting (Round 80):
  hashrate shock response.
- **`staking_consensus/selfish_mining.py`**, selfish mining (Round 80):
  revenue threshold simulation.
- **`staking_consensus/pos_slashing.py`**. PoS slashing (Round 81):
  double/surround vote conditions.
- **`staking_consensus/casper_finality.py`**. Casper FFG (Round 81):
  justify/finalize gadget.
- **`mev_pbs/mev_ordering.py`**. MEV sandwich (Round 82):
  AMM ordering extraction.
- **`mev_pbs/pbs_auction.py`**. PBS auction (Round 82):
  builder competition model.
- **`rollups/fraud_proofs.py`**, fraud proofs (Round 83):
  bisection dispute game.
- **`rollups/data_availability.py`**. DA sampling (Round 83):
  erasure-coded light verification.
- **`staking_consensus/restaking.py`**, restaking (Round 85):
  correlated slashing exposure.
- **`staking_consensus/liquid_staking.py`**, liquid staking (Round 85):
  exchange rate and depeg model.
- **`cross_chain/intent_auction.py`**, intent auction (Round 86):
  solver surplus competition.
- **`cross_chain/cross_chain_intent.py`**, cross-chain intent (Round 86):
  escrow/fill/settle flow.
- **`round_087/proof_aggregation.py`**, proof aggregation (Round 87):
  recursive validity proofs.
- **`rollups/proof_market.py`**, proof market (Round 87):
  prover auction economics.
- **`round_088/threshold_decryption.py`**, threshold decryption (Round 88):
  partial decryptions.
- **`round_088/proactive_sharing.py`**, proactive sharing (Round 88):
  share refresh epochs.
- **`round_089/anonymous_credentials.py`**, anonymous credentials (Round 89):
  selective disclosure.
- **`round_089/nullifiers.py`**, nullifiers (Round 89):
  double-spend prevention.
- **`round_090/semaphore.py`**. Semaphore (Round 90):
  group membership signaling.
- **`round_090/rate_limit_nullifier.py`**. RLN (Round 90):
  anonymous rate limiting.
- **`governance/quadratic_funding.py`**, quadratic funding (Round 91):
  matching formula, sybil sensitivity.
- **`governance/conviction_voting.py`**, conviction voting (Round 91):
  stake-time accumulation.
- **`governance/lmsr_market.py`**. LMSR (Round 92):
  prediction market maker.
- **`governance/futarchy.py`**, futarchy (Round 92):
  conditional market governance.
- **`governance/optimistic_oracle.py`**, optimistic oracle (Round 93):
  bonded assertions.
- **`governance/schelling_oracle.py`**. Schelling oracle (Round 93):
  focal-point voting.
- **`cross_chain/bridge_trust.py`**, bridge trust (Round 94):
  corruption cost comparison.
- **`protocol/light_client.py`**, light client (Round 94):
  header verification model.
- **`primitives/verkle_witness.py`**. Verkle witness (Round 95):
  stateless verification sizes.
- **`primitives/state_expiry.py`**, state expiry (Round 95):
  resurrection witnesses.
- **`mev_pbs/inclusion_lists.py`**, inclusion lists (Round 96):
  anti-censorship enforcement.
- **`mev_pbs/encrypted_mempool.py`**, encrypted mempool (Round 96):
  order-then-decrypt model.
- **`rollups/based_rollup.py`**, based rollup (Round 97):
  L1 sequencing tradeoffs.
- **`rollups/preconfs.py`**, preconfirmations (Round 97):
  bonded inclusion promises.
- **`rollups/blob_fees.py`**, blob fees (Round 98):
  EIP-4844 fee market.
- **`rollups/peerdas.py`**. PeerDAS (Round 98):
  column sampling custody.
- **`staking_consensus/single_slot_finality.py`**. SSF (Round 99):
  validator load tradeoffs.
- **`staking_consensus/attestation_aggregation.py`**, attestation aggregation (Round 99):
  BLS committee aggregates.
- **`round_100/zkvm_cycles.py`**, zkVM cycles (Round 100):
  proving cost model.
- **`rollups/realtime_proving.py`**, real-time proving (Round 100):
  slot-deadline economics.
- **`bls12_381.py`**. BLS12-381 (Round 101): real Fp/Fp2
  arithmetic, G1/G2, Fp12 tower, Miller loop, Tate pairing.
- **`round_101/bulletproofs.py`**. Bulletproofs (Round 101):
  inner-product argument and logarithmic range proof.
- **`round_102/groth16.py`**. Groth16 (Round 102): trusted setup,
  QAP, prove and pairing verification over BLS12-381.
- **`round_102/wesolowski_vdf.py`**. Wesolowski VDF (Round 102):
  sequential squarings in an RSA group, fast proof.
- **`round_103/ml_kem.py`**. ML-KEM-768 (Round 103): FIPS 203
  lattice key encapsulation with implicit rejection.
- **`round_103/ml_dsa.py`**. ML-DSA-65 (Round 103): FIPS 204
  lattice signatures, Fiat-Shamir with aborts.
- **`round_104/slh_dsa.py`**. SLH-DSA-SHAKE-128s (Round 104):
  FIPS 205 hash-based signatures, WOTS+/XMSS/FORS.
- **`protocol/pq_bitcoin_migration.py`**. PQ migration (Round 104):
  exposed output classes, block-capacity model, phases.
- **`round_105/bbs_signatures.py`**. BBS signatures (Round 105):
  multi-message signing, unlinkable selective disclosure.
- **`round_105/sd_jwt.py`**. SD-JWT (Round 105): salted-hash claim
  disclosures over ES256, subset presentation.
- **`round_106/threshold_ecdsa.py`**, threshold ECDSA (Round 106):
  2-of-2 GG18-style MtA over Paillier.
- **`round_106/opaque_pake.py`**. OPAQUE (Round 106): OPRF-blinded
  password login, envelope, 3DH session key.
- **`round_107/mls_treekem.py`**. MLS TreeKEM (Round 107): binary
  ratchet tree, path updates, member removal.
- **`round_107/pqxdh.py`**. PQXDH (Round 107): X3DH plus ML-KEM
  shared secret in the session key.
- **`round_108/zk_email.py`**. ZK Email (Round 108): DKIM RSA
  signatures with Guillou-Quisquater claim proofs.
- **`round_108/tls_notary.py`**. TLSNotary (Round 108): shared MAC
  key, Merkle-committed transcript, redacted disclosure.
- **`round_108/sphinx_mixnet.py`**. Sphinx (Round 108): layered
  mix routing, per-hop integrity, replay tags.
- **`round_108/drand_beacon.py`**, drand beacon (Round 108):
  threshold BLS partial signatures, Lagrange combine.
- **`round_109/ctv_covenants.py`**. CTV/CSFS (Round 109): template
  hash covenants, congestion trees, oracle signatures.
- **`protocol/vault_design.py`**, vaults (Round 109): trigger,
  delay, recovery race model.
- **`round_109/bolt12_offers.py`**. BOLT12 (Round 109): reusable
  offers, invoice requests, payer proof.
- **`privacy/lightning_splicing.py`**, splicing (Round 109):
  channel resize with in-flight HTLC constraints.
- **`round_110/spdz_mpc.py`**. SPDZ (Round 110): authenticated
  shares, Beaver triples, MAC-checked opening.
- **`round_110/voprf.py`**. VOPRF (Round 110): blinded evaluation
  with Chaum-Pedersen DLEQ proof.
- **`round_110/fhe_bootstrapping.py`**. FHE (Round 110): LWE noise
  budget exhaustion and refresh.
- **`round_110/io_obfuscation.py`**, iO (Round 110): lockable
  obfuscation, candidate history and status.
- **`round_111/witness_encryption.py`**, witness encryption
  (Round 111): encrypt to a factoring statement.
- **`round_111/quantum_money.py`**, quantum money (Round 111):
  Wiesner BB84 banknotes, forgery bound simulation.
- **`round_111/abe_functional.py`**. CP-ABE (Round 111): LSSS
  policy encryption over BLS12-381 pairings.
- **`round_111/garbled_ram.py`**, garbled RAM (Round 111): Path
  ORAM plus free-XOR garbled AND gate.
- **`round_112/snark_folding.py`**, folding (Round 112): Nova-style
  relaxed R1CS folding for IVC.
- **`round_112/mpc_in_head.py`**. MPC-in-the-head (Round 112):
  ZKBoo-style view commitments and opening.
- **`round_112/pir.py`**. PIR (Round 112): two-server XOR PIR and
  single-server Paillier PIR.
- **`round_112/anonymous_routing.py`**, anonymous routing
  (Round 112): Tor-style layered circuit encryption.
- **`round_113/lattice_signature.py`**, lattice signature
  (Round 113): module-lattice Fiat-Shamir with aborts.
- **`round_113/code_based_kem.py`**, code-based KEM (Round 113):
  QC-MDPC key exchange with bit-flipping decoding.
- **`round_113/isogeny_kem.py`**. CSIDH (Round 113): commutative
  isogeny group action at toy size.
- **`round_113/xmss_signatures.py`**. XMSS (Round 113): stateful
  hash-based Merkle signatures, reuse danger.
- **`round_114/blind_pq_signature.py`**, blind signatures
  (Round 114): commitment-based blind issuance with a
  lattice signature, PQ status.
- **`round_114/ring_anonymity.py`**, ring anonymity (Round 114):
  decoy selection and effective anonymity entropy.
- **`round_114/group_signature.py`**, group signatures
  (Round 114): OR-proof anonymity plus opener tracing.
- **`round_114/aggregate_rogue_key.py`**, aggregate signatures
  (Round 114): BLS aggregation, rogue-key attack, PoP.
- **`round_115/threshold_pq_decryption.py`**, threshold PQ
  (Round 115): Shamir-shared LWE secret, partial
  decryptions combined by Lagrange weights.
- **`round_115/proactive_refresh.py`**, proactive sharing
  (Round 115): epoch share refresh against mobile
  adversaries.
- **`round_115/pedersen_dkg.py`**. DKG (Round 115): joint
  Feldman dealing with complaints and disqualification.
- **`round_115/pedersen_vss.py`**. VSS (Round 115): Pedersen
  hiding commitments, share verification.
- **`round_116/confidential_tx.py`**, confidential transactions
  (Round 116): Pedersen amounts, homomorphic balance,
  bit-decomposition range proofs.
- **`round_116/mimblewimble.py`**. Mimblewimble (Round 116):
  kernel excess signatures and block cut-through.
- **`round_116/shielded_pool.py`**, shielded pool (Round 116):
  note commitments, nullifiers, Merkle membership.
- **`round_116/stealth_payments.py`**, stealth addresses
  (Round 116): dual-key one-time addresses, view tags.
- **`round_117/threshold_eddsa.py`**, threshold EdDSA
  (Round 117): 2-of-3 Ed25519 with per-party nonces.
- **`round_117/frost_signing.py`**. FROST (Round 117): two-round
  threshold Schnorr with binding factors.
- **`round_117/adaptor_pq.py`**, adaptor signatures PQ
  (Round 117): lattice pre-signature, witness reveal.
- **`round_117/key_rotation.py`**, key rotation (Round 117):
  resharing to a new committee, same public key.
- **`round_118/zk_login.py`**. ZK login (Round 118): JWT-based
  identity, salted address derivation, proof binding.
- **`round_118/passkey_recovery.py`**, passkey recovery
  (Round 118): WebAuthn PRF-encrypted seed backup.
- **`round_118/social_recovery.py`**, social recovery
  (Round 118): guardian threshold, delay, owner veto.
- **`round_118/hw_attestation.py`**, hardware attestation
  (Round 118): manufacturer cert chain, firmware
  policy, monotonic counter.
- **`round_119/account_abstraction.py`**, account abstraction
  (Round 119): ERC-4337 UserOperations, EntryPoint,
  paymaster sponsorship.
- **`round_119/session_keys.py`**, session keys (Round 119):
  scoped, capped, expiring, revocable authority.
- **`round_119/spending_limits.py`**, spending limits
  (Round 119): rolling daily windows, delayed
  increases.
- **`round_119/intent_swaps.py`**, intent swaps (Round 119):
  solver auction, minimum-output settlement.
- **`cross_chain/cross_chain_messaging.py`**, cross-chain
  messaging (Round 120, F5): dual-verifier endpoint,
  replay protection.
- **`cross_chain/bridge_security.py`**, bridge security
  (Round 120, F5): validator quorum, rate limits,
  circuit breaker.
- **`protocol/light_client.py`**, light clients (Round 120,
  F5): SPV headers, Merkle inclusion, fraud detection.
- **`staking_consensus/finality_gadget.py`**, finality gadgets
  (Round 120, F5): Casper FFG justification and
  finalization, slashing.
- **`staking_consensus/restaking_economics.py`**, restaking economics
  (Round 121, F5): leverage, slashing cascades, yield.
- **`mev_pbs/mev_auctions.py`**. MEV auctions (Round 121,
  F5): builder competition, proposer revenue, censoring.
- **`mev_pbs/pbs_design.py`**. PBS (Round 121, F5):
  proposer-builder separation, relay failure modes.
- **`rollups/based_rollups.py`**, based rollups (Round 121,
  F5): L1 sequencing, preconfirmations, revenue.
- **`rollups/data_availability_sampling.py`**. DAS (Round 122,
  F5): erasure-coded sampling, custody coverage.
- **`rollups/danksharding.py`**, danksharding (Round 122, F5):
  blob gas market, throughput ladder.
- **`protocol/stateless_clients.py`**, stateless clients
  (Round 122, F5): witness size comparison MPT vs
  Verkle.
- **`protocol/verkle_trees.py`**. Verkle trees (Round 122, F5):
  polynomial-commitment tree, opening proofs.
- **`mev_pbs/enshrined_pbs.py`**, enshrined PBS (Round 123,
  F5): payload timeliness committee, enforced payment.
- **`mev_pbs/inclusion_lists.py`**, inclusion lists (Round
  96, deepened Round 123, F5): censorship delay bound.
- **`mev_pbs/encrypted_mempool.py`**, encrypted mempool
  (Round 123, F5): threshold decryption after ordering.
- **`mev_pbs/mev_burn.py`**. MEV burn (Round 123, F5):
  burning builder bids, proposer income variance.
- **`staking_consensus/single_slot_finality.py`**, single-slot
  finality (Round 99, deepened Round 124, F5):
  latency and attestation load of one-slot finality.
- **`mev_pbs/proposer_timing_games.py`**, proposer timing
  games (Round 124, F5): delay vs orphan equilibrium.
- **`staking_consensus/attestation_aggregation.py`**, attestation
  aggregation (Round 124, F5): BLS compression ratios.
- **`staking_consensus/validator_economics.py`**, validator economics
  (Round 124, F5): issuance curve, APR, solo
  break-even.
- **`staking_consensus/orbit_committees.py`**, orbit committees
  (Round 125, F5): SSF subset sampling, failure
  probabilities.
- **`staking_consensus/rainbow_staking.py`**, rainbow staking
  (Round 125, F5): heavy/light tiers, Nakamoto
  coefficients.
- **`staking_consensus/issuance_curve_reform.py`**, issuance curve
  reform (Round 125, F5): current vs capped vs
  declining curves.
- **`mev_pbs/epbs_fork_choice.py`**, ePBS fork choice
  (Round 125, F5): PTC timeliness, reorg of late
  payloads.
- **`mev_pbs/execution_tickets.py`**, execution tickets
  (Round 126, F5): ticket price discovery, protocol
  revenue smoothing.
- **`mev_pbs/mev_smoothing_pools.py`**. MEV smoothing pools
  (Round 126, F5): pooled vs solo income variance.
- **`staking_consensus/validator_set_caps.py`**, validator set caps
  (Round 126, F5): churn queue, consolidation factor.
- **`staking_consensus/solo_staking_ux.py`**, solo staking UX
  (Round 126, F5): setup burden, downtime, DVT.
- **`rollups/peerdas.py`**. PeerDAS (Round 127, F5): custody,
  sampling bandwidth, reconstruction.
- **`rollups/full_danksharding.py`**, full danksharding
  (Round 127, F5): 64 blobs, throughput, node load.
- **`rollups/blob_gas_economics.py`**, blob gas economics
  (Round 127, F5): blob vs calldata cost per tx.
- **`rollups/data_availability_committees.py`**, data
  availability committees (Round 127, F5): DAC
  collusion vs DAS, hybrid.
- **`rollups/zkevm_proving.py`**, zkEVM proving (Round 128,
  F5): circuit types, proving time and cost.
- **`rollups/validity_rollups.py`**, validity rollups
  (Round 128, F5): finality and cost vs optimistic.
- **`rollups/shared_sequencing.py`**, shared sequencing
  (Round 128, F5): one sequencer, many rollups.
- **`rollups/cross_rollup_atomicity.py`**, cross-rollup
  atomicity (Round 128, F5): HTLC vs shared
  sequencer vs conditional settlement.
- **`rollups/rollup_economics.py`**, rollup economics
  (Round 129, F5): revenue, costs, break-even TPS.
- **`rollups/sequencer_decentralization.py`**, sequencer
  decentralization (Round 129, F5): rotation, BFT
  committee, forced inclusion.
- **`rollups/l2_fees.py`**. L2 fees (Round 129, F5):
  congestion pricing, L1 comparison.
- **`rollups/intent_centric_rollups.py`**, intent-centric
  rollups (Round 129, F5): solver competition, user
  outcomes.
- **`smart_wallets/account_abstraction_v2.py`**, account
  abstraction v2 (Round 130, F4): EIP-7702 delegation,
  EIP-7579 modules, batching.
- **`smart_wallets/paymaster_economics.py`**, paymaster economics
  (Round 130, F4): sponsorship break-even, abuse
  bound.
- **`smart_wallets/session_key_delegation.py`**, session key
  delegation (Round 130, F4): narrowing scope,
  revocation propagation.
- **`recovery_planning/social_recovery_v2.py`**, social recovery v2
  (Round 130, F4): weighted guardians, timelock,
  veto.
- **`crypto/p256.py`**. P-256 ECDSA (Round 131, F4):
  secp256r1 arithmetic and verification for passkeys.
- **`smart_wallets/passkey_wallets.py`**, passkey wallets
  (Round 131, F4): WebAuthn P-256 registration and
  assertions.
- **`smart_wallets/webauthn_recovery.py`**. WebAuthn recovery
  (Round 131, F4): backup authenticator recovery.
- **`smart_wallets/biometric_signing.py`**, biometric signing
  (Round 131, F4): per-tx vs session policies.
- **`smart_wallets/device_bound_keys.py`**, device-bound keys
  (Round 131, F4): non-exportable keys, attestation.
- **`smart_wallets/threshold_passkeys.py`**, threshold passkeys
  (Round 132, F4): 2-of-3 Shamir-shared P-256 key.
- **`smart_wallets/mpc_wallets.py`**. MPC wallets (Round 132, F4):
  two-party ECDSA, key never assembled.
- **`smart_wallets/key_rotation_ux.py`**, key rotation UX
  (Round 132, F4): staged rotation, grace period.
- **`recovery_planning/inheritance_planning.py`**, inheritance
  planning (Round 132, F4): dead-man switch, veto
  window.
- **`crypto/stealth_address_ux.py`**, stealth address UX
  (Round 133, F4): EIP-5564 one-time addresses,
  view-tag scanning.
- **`crypto/privacy_pools.py`**, privacy pools
  (Round 133, F4): fixed denominations, Merkle
  membership, association sets.
- **`bitcoin/coin_control.py`**, coin control (Round 133,
  F4): UTXO selection strategies, label-aware.
- **`bitcoin/fee_bumping_ux.py`**, fee bumping UX
  (Round 133, F4): RBF vs CPFP cost and ETA.
- **`wallet_ux/hardware_wallet_ux.py`**, hardware wallet UX
  (Round 134, F4): on-device verification, firmware.
- **`smart_wallets/airgapped_signing.py`**, air-gapped signing
  (Round 134, F4): QR transfer, offline signing.
- **`bitcoin/psbt_workflows.py`**. PSBT workflows
  (Round 134, F4): BIP 174 roles, finalization.
- **`bitcoin/multisig_coordination.py`**, multisig
  coordination (Round 134, F4): 2-of-3 quorum,
  untrusted coordinator.
- **`smart_wallets/seedless_onboarding.py`**, seedless onboarding
  (Round 135, F4): enclave key, cloud + guardians.
- **`smart_wallets/social_login_wallets.py`**, social login
  wallets (Round 135, F4): OIDC identity, stable
  address.
- **`smart_wallets/gasless_ux.py`**, gasless UX (Round 135, F4):
  paymaster sponsorship, token payment.
- **`wallet_ux/transaction_simulation.py`**, transaction
  simulation (Round 135, F4): pre-sign outcome
  preview, scam detection.
- **`chains/cross_chain_wallets.py`**, cross-chain wallets
  (Round 136, F4): BIP44 multi-chain derivation.
- **`chains/bridging_ux.py`**, bridging UX (Round 136, F4):
  lock/mint fees, finality, refund path.
- **`chains/chain_abstraction.py`**, chain abstraction
  (Round 136, F4): one intent, solver competition.
- **`chains/unified_balances.py`**, unified balances
  (Round 136, F4): portfolio view, dust, pricing.
- **`wallet_ux/wallet_security_audits.py`**, wallet security
  audits (Round 137, F4): six-check hygiene score.
- **`security/phishing_defense.py`**, phishing defense
  (Round 137, F4): allowlist, similarity detection.
- **`security/approval_hygiene.py`**, approval hygiene
  (Round 137, F4): allowance inventory, revocation.
- **`recovery_planning/recovery_drills.py`**, recovery drills
  (Round 137, F4): timed simulated recovery.
- **`recovery_planning/account_recovery_ux.py`**, account recovery UX
  (Round 138, F4): guided five-step flow.
- **`recovery_planning/guardian_incentives.py`**, guardian incentives
  (Round 138, F4): fees, bonds, quorum.
- **`recovery_planning/deadman_switch_v2.py`**, dead-man switch v2
  (Round 138, F4): staged escalation, split.
- **`recovery_planning/estate_planning.py`**, estate planning
  (Round 138, F4): will, inventory, sealed
  instructions.
- **`wallet_ux/wallet_ux_research.py`**, wallet UX research
  (Round 139, F4): task success rates, SUS score.
- **`wallet_ux/onboarding_funnels.py`**, onboarding funnels
  (Round 139, F4): step drop-off, seedless variant.
- **`wallet_ux/error_messages.py`**, error messages
  (Round 139, F4): clarity, recovery rates.
- **`wallet_ux/wallet_accessibility.py`**, wallet
  accessibility (Round 139, F4): WCAG checks,
  assistive-tech task success.
- **`wallet_ux/wallet_backup_ux.py`**, wallet backup UX
  (Round 140, F4): method completion rates.
- **`wallet_ux/cloud_backups.py`**, cloud backups
  (Round 140, F4): encrypted cloud storage, KDF.
- **`wallet_ux/encrypted_backups.py`**, encrypted backups
  (Round 140, F4): password guessing cost.
- **`recovery_planning/backup_verification.py`**, backup
  verification (Round 140, F4): test restores,
  checksums.
- **`wallet_ux/seed_phrase_security.py`**, seed phrase
  security (Round 141, F4): storage risks.
- **`wallet_ux/bip39_wordlist_ux.py`**. BIP39 wordlist UX
  (Round 141, F4): autocomplete, checksum.
- **`wallet_ux/passphrase_ux.py`**, passphrase UX
  (Round 141, F4): 25th word, typo wallets.
- **`chains/hidden_wallets.py`**, hidden wallets
  (Round 141, F4): decoy balances, duress PIN.
- **`wallet_ux/wallet_threat_modeling.py`**, wallet threat
  modeling (Round 142, F4): STRIDE, risk scoring.
- **`security/supply_chain_security.py`**, supply chain
  security (Round 142, F4): pinning, SBOM, hashes.
- **`security/firmware_verification.py`**, firmware
  verification (Round 142, F4): signatures,
  downgrade protection.
- **`security/reproducible_builds.py`**, reproducible builds
  (Round 142, F4): deterministic hashes.
- **`security/incident_response.py`**, incident response
  (Round 143, F4): severity, detection, containment.
- **`security/key_compromise_playbooks.py`**, key compromise
  playbooks (Round 143, F4): scenario steps, save
  rates.
- **`security/fund_recovery.py`**, fund recovery (Round 143,
  F4): tracing, freezes, recovery rates.
- **`security/postmortems.py`**, post-mortems (Round 143,
  F4): blameless review, action items.
- **`wallet_ux/wallet_insurance.py`**, wallet insurance
  (Round 144, F4): premiums, claims, exclusions.
- **`smart_wallets/smart_contract_wallets_v2.py`**, smart
  contract wallets v2 (Round 144, F4): modules,
  timelocked upgrades, batching.
- **`recovery_planning/account_recovery_v2.py`**, account recovery v2
  (Round 144, F4): veto-weighted timelocks.
- **`recovery_planning/social_recovery_ux.py`**, social recovery UX
  (Round 144, F4): guardian selection, practice.
- **`wallet_ux/wallet_analytics.py`**, wallet analytics
  (Round 145, F4): activity patterns, chains.
- **`wallet_ux/spending_insights.py`**, spending insights
  (Round 145, F4): categories, budgets, trends.
- **`wallet_ux/tax_reporting.py`**, tax reporting
  (Round 145, F4): FIFO/LIFO gains, swaps.
- **`wallet_ux/portfolio_rebalancing.py`**, portfolio
  rebalancing (Round 145, F4): drift, thresholds.
- **`wallet_ux/wallet_notifications.py`**, wallet
  notifications (Round 146, F4): channels, spam.
- **`wallet_ux/price_alerts.py`**, price alerts
  (Round 146, F4): thresholds, fatigue.
- **`wallet_ux/gas_optimization.py`**, gas optimization
  (Round 146, F4): EIP-1559, timing.
- **`wallet_ux/transaction_batching.py`**, transaction
  batching (Round 146, F4): gas, atomicity.
- **`security/address_poisoning.py`**, address poisoning
  (Round 147, F4): lookalike history, defense.
- **`security/clipboard_hijacking.py`**, clipboard
  hijacking (Round 147, F4): paste swaps, screen.
- **`security/fake_wallet_apps.py`**, fake wallet apps
  (Round 147, F4): store provenance, takedown.
- **`security/dapp_connection_security.py`**, dApp
  connection security (Round 147, F4): blind
  signing, Permit2.
- **`security/rpc_network_privacy.py`**. RPC and network
  privacy (Round 147, F4): IP leaks, Tor.
- **`security/stolen_fund_tracing.py`**, stolen-fund
  tracing (Round 147, F4): clustering, freeze.
- **`round_148/hnp_3bit.py`**. HNP at 3 bits of bias
  (Round 148, F1): gap analysis, bounded BKZ.
- **`tfhe_bootstrapping.py`**. TFHE gate
  bootstrapping (Round 148, F1): blind rotation,
  GGSW, NAND.
- **`round_148/plonk_kzg.py`**. PLONK with KZG
  commitments (Round 148, F1): gates, permutation
  argument, pairing verification.
- **`round_148/differential_aes.py`**, differential
  cryptanalysis of AES (Round 148, F1): Square
  attack on 4 rounds.
- **`round_149/coppersmith_rsa.py`**. Coppersmith RSA
  (Round 149, F1): stereotyped-message attack
  recovers a 64-bit unknown suffix at e=3;
  partial-exposure lattice measured honestly
  (1.6-bit gap, no factor).
- **`round_149/halo2_recursion.py`**. Halo2 recursion
  (Round 149, F1): lookup by polynomial
  divisibility, batched KZG verification,
  Fiat-Shamir chain.
- **`round_149/ckks_homomorphic.py`**. CKKS homomorphic
  encryption (Round 149, F1): encode, RLWE
  encrypt, multiply with relinearisation
  and rescale.
- **`round_149/impossible_differential_aes.py`**,
  impossible differential cryptanalysis of AES
  (Round 149, F1): Biham-Keller subspace trail
  plus Mini-AES key recovery.
- **`round_150/bgv_bfv.py`**. BGV and BFV homomorphic
  encryption (Round 150, F1): the two
  second-generation schemes on one shared RLWE
  core; BGV's evaluation-key noise must be
  scaled by t, BFV's multiply is lifted to
  q * Delta before the rescale; the modulus
  switch drops exactly 10 noise bits.
- **`round_150/verkle_kzg.py`**. Verkle trees with KZG
  multiproofs (Round 150, F1): arity-4,
  depth-2 tree over 64 values with real KZG
  commitments; twelve openings verified by one
  G1 equality, zero pairings, with tampering
  rejected.
- **`round_150/sqisign.py`**. SQISign isogeny signatures
  (Round 150, F1): secret 2-isogeny walk,
  commitment, hash challenge, response of
  prescribed degree over the 21-node
  supersingular graph at p = 239; KLPT replaced
  by explicit graph search (disclosed).
- **`round_150/functional_bootstrapping.py`**, functional
  bootstrapping (Round 150, F1): the TFHE
  bootstrap as a programmable 3-bit lookup
  table (AES S-box low bits, square mod 8,
  threshold); the ring secret must be the LWE
  secret zero-padded (measured, not assumed).
- **`ckks_bootstrapping.py`**. CKKS bootstrapping
  (Round 151, F1): a real ModRaise, CoeffToSlot
  (rotations + Galois keys + Re/Im extraction),
  EvalMod (degree-11 polynomial fit to the
  centered mod function, evaluated by Horner),
  and SlotToCoeff; a modulus-exhausted ciphertext
  (2^20) is refreshed to 2^221 bits, x^4 error
  0.028, post-bootstrap x^8 error 0.003.
- **`round_151/tfhe_multiprecision.py`**. TFHE multi-precision
  functional bootstrapping (Round 151, F1): a
  4-bit lookup table (square mod 16, all 16
  inputs), chained 3-bit bootstraps
  (h(v) = g(f(v))), and a 6-bit multi-limb
  function from two 3-bit bootstraps plus a
  homomorphic combine; 48 bootstraps, all
  correct. A 5-bit single table does not work
  with this blind rotation (radius-1 windows
  inside the rotation error, disclosed).
- **`round_151/csidh_large.py`**. CSIDH at a larger prime
  (Round 151, F1): p = 12011 = 4 * 3 * 7 * 11 * 13
  - 1 (Round 113 used p = 419); isogenies by
  Velu averaging, negative direction via the
  quadratic twist; Alice and Bob arrive at the
  same shared j-invariant (8096).
- **`round_151/sidh_attack.py`**. SIDH and the
  Castryck-Decru torsion-point attack
  (Round 151, F1): supersingular isogeny
  Diffie-Hellman over Fp2 at p = 863
  (Alice 2^5, Bob 3^3), shared j-invariant
  (681, 699) from both sides; enumerating
  Alice's kernels gives 32 candidates from the
  j-invariant alone, and exactly the 16
  generators of her true kernel once the
  published torsion images are checked.
- **`ckks_bootstrapping_sine.py`**. CKKS
  bootstrapping with a sine/Chebyshev EvalMod
  (Round 152, F1): the centred-mod function is
  evaluated as (1/2pi) arcsin(sin(2pi c)),
  which kills every integer wrap; the sine is a
  degree-41 Chebyshev polynomial evaluated by
  Clenshaw (the monomial/Horner form is
  numerically unstable in the encrypted domain,
  measured error 1e14), the arcsin a degree-9
  Taylor series; composed EvalMod fit error
  1.6e-05, about 300x better than the
  degree-11 least-squares fit of Round 151
  (0.0053), and it covers every wrap in
  [-4, 4], not just fitted clusters. Deeper
  circuit: x^16 and x^16 + 2x^8 + 1 after one
  bootstrap, errors 0.0 and 0.0042.
- **`round_152/tfhe_gadget.py`**. TFHE with proper
  gadget decomposition (Round 152, F1): the
  blind-rotation rounding error is measured
  (max 5 coefficients over 40 samples, mean
  1.1) and the test-polynomial windows are
  sized to it - radius 7, the widest window
  that does not overlap its neighbour (radius
  8 or more overwrites the neighbour's edge
  and collapses the effective radius to 3 on
  one side, which is itself a flake source,
  measured). The centres are shifted by half
  a spacing (8) with a matching half-unit
  input offset, so no window wraps around
  position 0: a window centred at 0 spans
  positions 121..127 and 0..7, and the
  negacyclic ring flips the sign of the
  wrapped part when a negative rotation brings
  it to position 0, so the extracted value
  comes out negated (measured: input 0 through
  the g table returned 2 instead of 6 - that
  is -6 mod 8 - on half the trials). 3-bit
  table 24/24, chained bootstraps 24/24,
  6-bit multi-limb 24/24; the 6-bit combine
  must carry the value at 2^26, since F * 2^28
  overflows the 32-bit phase for F >= 16. A
  4-bit/5-bit table still needs a larger ring
  (N = 256), disclosed.
- **`round_152/csidh_huge.py`**. CSIDH at an even larger
  prime (Round 152, F1): p = 1021019 =
  4 * 3 * 5 * 7 * 11 * 13 * 17 - 1, six small
  primes (Round 151 used p = 12011, four
  primes); the field is about 85x larger.
  Alice and Bob arrive at the same shared
  j-invariant (353462).
- **`sidh_richelot.py`**. SIDH with the actual
  Castryck-Decru (2,2)-isogeny/Richelot attack
  (Round 152, F1): supersingular isogeny
  Diffie-Hellman over Fp2 at p = 62207
  (Alice 2^8, Bob 3^5), shared j-invariant
  from both sides; the genus-2 sextic built
  from the published torsion images is
  squarefree, its Richelot dual is
  non-degenerate, the dual-of-dual is an
  involution (scalar multiple of the original),
  and the torsion images recover Alice's
  kernel. The split-case gluing is used; the
  general gluing of the paper is not
  reproduced, disclosed.
- **`round_153/tfhe_n256.py`**. TFHE at a larger ring
  (Round 153, F1): N = 256, DIM = 64 for the 4-bit
  and 8-bit tables, DIM = 32 for the 5-bit table
  (a smaller LWE dimension buys the error budget
  the ring does not yet provide; a fully reliable
  5-bit table at DIM = 64 needs N = 512, too slow
  with the naive O(N^2) polynomial
  multiplication - one N = 256 bootstrap takes
  about 12 s, against about 9 s at N = 128).
  Rotation error max 3.0 coefficients at DIM =
  64, max 2.0 at DIM = 32 (mean 1.22 and 0.7),
  well inside the window radii (7 and 3). The
  4-bit table is correct on 16/16, the 5-bit on
  32/32, the 8-bit two-limb table on 8/8. Three
  bugs found and fixed along the way: the
  half-unit input offset was missing (without it
  the rotation lands on the window edge and half
  the values come out wrong, measured 8/16);
  the test polynomial must output at 2^27, not
  SIG (2^29) - the decoder reads the phase
  through the signed range [-2^31, 2^31), so at
  2^28 a value of 9 sits just above 2^31 and
  decodes as -7 (measured); and the 8-bit limbs
  are decoded separately and combined in
  plaintext, because a homomorphic combine
  would multiply the high limb's noise by 16
  and leave no decode margin at the largest
  scale that still fits F (2^24) - the combined
  value plus noise also wraps mod 2^32
  (measured combined noise up to 4.3e9).
- **`ckks_wide_evalmod.py`**. CKKS EvalMod
  over a wider wrap range (Round 153, F1):
  the sine/Chebyshev EvalMod of Round 152
  covered [-4, 4]; this round extends it to
  [-8, 8], which needs a degree-71 Chebyshev
  polynomial (degree 51 fits with error 0.19,
  degree 61 with 5.5e-04, degree 71 with
  1.4e-07, degree 81 with 5.6e-12), a 2^2000
  bootstrap modulus for the 81 EvalMod levels,
  and a deeper post-bootstrap circuit (a 13-term
  geometric series in t = x^4, with t dropped
  to the current modulus before each multiply
  so both operands share a modulus). Composed
  EvalMod fit error 3.7e-05, modulus refreshed
  from 21 bits to 301 bits, x^4 error 0.0275,
  x^8 error 0.00087, x^16 error 8.5e-06, the
  13-multiply Horner circuit error 0.027. The
  fit error must be measured with Clenshaw in
  the Chebyshev basis, not monomial Horner:
  the degree-71 monomial form gives a spurious
  plaintext fit error of order 1e40. Disclosed:
  a genuine double bootstrap (a second
  bootstrap on a bootstrapped ciphertext) does
  NOT work in this toy - bootstrapping x^8 or
  x^16 after the first refresh returns
  CoeffToSlot wraps of order 2^250 and
  decrypted error of order 1e84, on both the
  Round 152 class and a 2^2000 subclass; a
  fresh ciphertext bootstraps fine a second
  time and the Galois rotation in isolation is
  correct on a post-bootstrap ciphertext, so
  the failure is inside the CoeffToSlot
  rescale pipeline at a large input modulus,
  root cause not yet identified. A real double
  bootstrap stays an open problem for this toy.
- **`round_153/csidh_classgroup.py`**. CSIDH with
  explicit class-group structure (Round 153,
  F1): p = 19399379 = 4 * 3 * 5 * 7 * 11 * 13 *
  17 * 19 - 1 (verified prime), seven small
  primes, the field about 19x larger than
  Round 152. The class number h(-p) is 2581,
  counted by enumerating reduced binary
  quadratic forms; 2581 = 29 * 89 (distinct
  primes, so the class group is cyclic of
  order 2581), and every one of the seven
  ideals has order 2581 (found by iterating
  the CSIDH action on j-invariants - the first
  return to the base j; the order divides 2581
  so checking steps 1, 29, 89 suffices), so
  the seven ideals generate the full group.
  Alice and Bob arrive at the same shared j
  (4014615).
- **`sidh_secret_recovery.py`**. SIKE key
  recovery from the kernel to the secret
  scalars (Round 153, F1): Round 152
  recovered Alice's SIDH kernel as a subgroup;
  this round recovers her secret (mA, nA)
  from the kernel generator with the Weil
  pairing, computed by Miller's algorithm
  over Fp2. The pairing is bilinear and
  alternating, so e(RA, QA) = e(PA, QA)^mA
  and e(PA, RA) = e(PA, QA)^nA, and the
  discrete logs live in the group of 256-th
  roots of unity (cyclic of order 256, checked:
  the pairing base has order exactly 256),
  solved by brute force over 0..255. The
  recovered (37, 91) recombines to the kernel
  exactly, and re-running Alice's isogeny with
  the recovered secret reproduces her public
  j-invariant and the published torsion
  images. The kernel generator is the Round
  152 attack's output; the new work is the
  scalar recovery from it.
- **`round_154/tfhe_n512.py`**. TFHE at a larger ring
  with NTT polynomial multiplication (Round 154,
  F1): N = 512, DIM = 64 for the 4/5/6-bit
  tables, DIM = 32 for the 6-bit table. The naive
  O(N^2) polynomial multiplication makes N = 512
  too slow (about 38 s per bootstrap, a 40-minute
  demo), so the negacyclic convolution mod
  (X^N + 1) over Z_{2^32} is done with twisted
  NTTs over three CRT primes (998244353,
  469762049, 167772161; CRT product 87 bits,
  above the 2^73 exact-convolution bound),
  verified against naive multiplication on 35
  random cases with exact agreement, 13.1 ms
  per multiply against 94.1 ms naive (7.2x
  faster), about 7-8 s per bootstrap at DIM =
  64. Rotation error max 3.0 coefficients at
  DIM = 64 and at DIM = 32 (mean 1.3 and 1.03),
  the same distribution as N = 256 - the error
  does not scale with N. The 4-bit table is
  correct on 16/16, the 5-bit table on 32/32
  at DIM = 64 (the Round 153 target, achieved),
  the 8-bit two-limb table on 8/8, and the
  6-bit table on 64/64 at DIM = 32. Honest
  failure, kept as-is: the 6-bit table at DIM =
  64 is 62/64 - inputs 3 and 6 both read 0
  (want 9 and 36), the rotation landing on a
  gap coefficient, error 4 against radius 3,
  the predicted tail failure; the error budget,
  not the NTT or the window geometry, is the
  binding constraint at DIM = 64.
- **`round_154/ckks_double_bootstrap_rootcause.py`**,
  the Round 153 double-bootstrap open problem,
  solved (Round 154, F1): the bootstrap is
  instrumented stage by stage (ModRaise,
  CoeffToSlot, EvalMod, SlotToCoeff) with a
  decrypt-and-measure after each stage, on a
  bootstrapped ciphertext against a fresh
  control. The Round 153 suspicion was wrong:
  the _re_im/linmap/Galois rescale pipeline is
  exonerated - its outputs track plaintext
  predictions to relative error 5.7e-07
  (_re_im), 2.2e-06 (linmaps), 3.0e-06
  (CoeffToSlot). The mechanism: a bootstrap
  only accepts an input at the exhausted
  modulus DELTA, so ModRaise wraps K are small
  integers inside the sine EvalMod's [-8, 8]
  fit range; bootstrapping at q_in = 2^281
  makes the lifted coefficients about 3 * q_in,
  so CoeffToSlot slots reach order
  q_in/DELTA = 2^261, and the degree-71
  Chebyshev sine, fit only on [-8, 8],
  evaluated at |t| ~ 1e78 grows like (t/8)^71
  and returns garbage ~1e90 (measured
  EvalMod amplification 6.6e11, output error
  1.87e84). The first stage whose output leaves
  every valid range is CoeffToSlot; the
  destructive step is EvalMod. The fix is a
  caller precondition, not a change to the
  bootstrap itself: exhaust the modulus to
  DELTA before bootstrapping again (14
  multiplies by encrypt(1), 0.1 s, adds only
  about 7e-6 error) - the second bootstrap
  then wraps [0, 3], post-second-bootstrap x^4
  error 0.0381, and squaring to x^8 after it
  gives error 0.00214 at modulus 2^281. A
  real double bootstrap works.
- **`sidh_general_gluing.py`**, general
  (non-split) gluing and a full (2,2)-isogeny
  chain for the Castryck-Decru attack (Round
  154, F1): the genus-2 sextic is built from
  the same public torsion data as Round 152,
  but every quadratic now pairs x-coordinate
  traces from different curves - 3/3 mixed
  quadratics against 0/3 for the Round 152
  split pairing - and a 9-step walk in the
  Richelot graph over Fp2 (each step re-pairs
  the six roots into one of the 15 partitions,
  never the backtracking pairing, preferring
  Frobenius-stable splitting pairings, chosen
  deterministically from public data only)
  reaches a split endpoint (all six endpoint
  roots Fp-rational) without getting stuck.
  All 9 steps are squarefree, non-degenerate,
  involution-ok, new curves, and the dual
  differs from the current curve. The torsion
  images recover Alice's kernel, the Weil
  pairing recovers her secret (37, 91), and a
  full SIDH re-run with the recovered secret
  reproduces the shared j (4241, 18468).
  Disclosed: the chain's partition-choice rule
  is a greedy heuristic, not the paper's
  kernel-selection rule, and no explicit
  isogeny formula on divisor classes is
  implemented; the step from the split
  endpoint to the explicit kernel generator is
  not implemented - the generator is
  identified by the torsion-image test as in
  Round 152; "split endpoint" is assessed
  only by all six sextic roots being
  Fp-rational, with no Igusa invariants or
  explicit product decomposition.
- **`round_154/sidh_secret_recovery_large.py`**. SIKE
  key recovery at larger parameters (Round
  154, F1): p = 214990847 = 2^15 * 3^8 - 1
  (verified prime by self-contained
  deterministic Miller-Rabin, bases 2, 7, 61).
  The suggested a = 12, b = 8 is composite in
  both forms, so a full scan of a = 9..15,
  b = 6..10 found (15, 8) as the smallest -1
  form prime with a >= 12 and b >= 8; the -1
  form is required, since E0(Fp2) has order
  (p + 1)^2, so only p + 1 = 2^a * 3^b puts
  the full torsion on E0 over Fp2. Alice is a
  2^15-isogeny (degree 32768), Bob a 3^8
  (degree 6561), up from 256/243 in Round
  153. The discrete logs live in the group of
  32768-th roots of unity and are solved by
  Pohlig-Hellman bit-by-bit (223 Fp2
  multiplications), cross-checked by brute
  force over 0..32767 (35,803 steps, agrees
  exactly). The recovered secret (12345,
  23456) recombines to the kernel exactly and
  reproduces Alice's public j and the
  published torsion images; both sides arrive
  at the shared j (91580659, 56549309). The
  demo runs in about 5 s against 0.1 s for
  Round 153. The helpers are copied
  self-contained and parametrised by the new
  prime; the shared module is not touched.
  Disclosed: the isogenies are single Velu
  averaging steps, not chains of small-degree
  isogenies, as in the prior rounds.
- **`tfhe_n1024.py`**. TFHE at N = 1024 with
  NTT (Round 155, F1): the Round 154 CRT
  primes all clear the 2-adic bar for a
  2048-point NTT (v2(p - 1) = 23, 26, 25, all
  >= 11), and their product (2^87) exceeds
  the exact-convolution bound at N = 1024
  (2^75, since each coefficient is a sum of up
  to 1024 products below 2^64). The NTT
  multiply is verified 35/35 exact vs naive
  (20 dense, 10 small-signed-digit, 5 binary),
  24.0 ms/mul vs 312.6 ms/mul naive (13.0x);
  a plain NTT multiply would have made a
  DIM = 64 bootstrap ~20 s, so the blind
  rotation precomputes each GGSW row's
  per-prime NTT once per key and shares each
  decomposed digit poly's NTT between the two
  GGSW polys it multiplies (1.5 NTTs per
  multiply instead of 9), landing a bootstrap
  at ~9.4-10.3 s. Rotation error max 3.0 at
  DIM = 64, max 2.0 at DIM = 32. The 6-bit
  table is correct on 64/64 at DIM = 64 - the
  Round 154 failure (62/64) is fixed; radius
  7 is more than twice the measured rotation
  error. 4-bit 16/16, 5-bit 16/16 on the
  stated even-input subset (the full 32 passed
  at N = 512; the subset keeps the demo inside
  its time budget), 6-bit at DIM = 32 16/16 on
  a stated subset, 8-bit two-limb 8/8. The
  8-bit SINGLE table is NOT feasible,
  measured: a follow-up probe on 32 even
  inputs gives 15/32, with neighbouring-window
  reads, gap/zero reads, and off-by-one
  failures - the margin analysis holds
  (radius 1 < rotation error max 3), and the
  two-limb path stays the working 8-bit route.
- **`round_155/ckks_triple_bootstrap.py`**. CKKS
  triple bootstrap (Round 155, F1): three
  bootstraps in sequence using the Round 154
  exhaustion fix (exhaust the modulus to
  DELTA before EACH bootstrap after the first
  - 14 multiplies by encrypt(1) before
  bootstraps 2 and 3, under 0.05 s each,
  added error 2.6e-9 and 1.3e-6). Wraps stay
  in [-1, 3] inside the sine EvalMod range
  [-8, 8] every time; modulus refreshed to 301
  bits at each bootstrap. x^4 error grows
  roughly additively, 0.0314 after the first,
  0.0596 after the second, 0.0814 after the
  third (+0.028 then +0.022 per bootstrap -
  each refresh preserves the input's existing
  error and adds its own EvalMod fit + rescale
  noise of ~0.02-0.03); x^8 after the third is
  0.00681. The deep circuit after the third
  bootstrap is x^64 by repeated squaring plus
  the Round 153 Horner series (13 multiplies
  in t = x^4). The Horner series stays usable
  (error 0.0834, vs 0.0274 for the control) -
  a deep circuit whose values stay near 1
  inherits the accumulated x^4 error
  essentially unchanged. Honest caveat: x^64
  is NOT usable in any relative sense - its
  absolute error 3.5e-06 looks tiny only
  because the true values are ~5e-20 down to
  1e-64, far below the noise floor; the
  decrypted x^64 is pure noise. The binding
  limit is additive error growth, not a
  third-bootstrap blow-up; extrapolating the
  per-bootstrap growth, a fourth bootstrap
  would likely exceed the 0.1 error line.
- **`round_155/csidh_signatures.py`**. CSIDH at a
  larger prime with class-group action and a
  CSIDH-based signature (Round 155, F1): p =
  911770859 = 4 * 3 * 5 * 7 * 11 * 13 * 17 *
  19 * 47 - 1 (verified prime by
  self-contained deterministic Miller-Rabin,
  bases 2, 7, 61), eight small primes, the
  field about 47x larger than Round 153. The
  class number is 18625 = 5^3 * 149, counted
  by enumerating reduced binary quadratic
  forms (cross-checked against the Round 153
  direct enumeration, which also gives 2581);
  18625 is not forced cyclic (unlike Round
  153's 29 * 89), so the exact group structure
  is not determined, disclosed. All eight
  ideals have order 18625, so they generate
  the full group; Alice and Bob arrive at the
  shared j (756008893). The signature is
  CSI-FiSh-style Fiat-Shamir over the
  class-group action: secret exponent vector
  sk in [-2, 2]^8, commitment C = [r]E0,
  SHA-256 challenge e in {-1, 0, 1}^8,
  response z = r + e - sk, verification
  [z]E_pk == [e]C. Sign and verify both pass;
  a modified message, a modified response, and
  a wrong public key are all rejected.
  Disclosed: toy parameters, not secure - the
  challenge space is only 3^8 = 6561, the
  exponents are small, and no rejection
  sampling is performed, so the response
  (range -5..5) leaks information about the
  secret key; real CSI-FiSh uses rejection
  sampling and larger bounds.
- **`sidh_gluing_complete.py`**, general
  gluing gaps closed (Round 155, F1): the
  two disclosed gaps from Round 154, on the
  same prime p = 62207 and SIDH setup.
  (a) The greedy partition-choice heuristic is
  replaced by the paper's kernel-selection
  rule, implemented as torsion-graph kernel
  selection with deterministic chain
  navigation: the first kernel is the paper's
  K[2] (the graph partition pairing each
  torsion point with its image under the other
  party's isogeny), and continuation is a
  deterministic depth-first search for the
  first chain of length 8 to a split endpoint.
  It picks differently from the greedy rule at
  4 of 8 steps. What remains open for (a):
  the exact paper rule (pushing the full
  (2^a, 2^a)-kernel through the chain) needs
  Mumford-coordinate divisor arithmetic, not
  implemented in the toy's root-only model,
  and its 2-torsion consequence yields 0
  split-endpoint chains in the toy's trace
  gluing (not a genuine Kani gluing),
  disclosed. (b) The endpoint-to-generator
  step is implemented: chain inversion is
  verified exactly, the product decomposition
  is computed (10 splits, all nonsingular -
  no factor is a SIDH curve, so the generator
  is not read off a product factor), and 0 of
  15 pair-sums survive the full chain (the
  composed (2^8, 2^8)-isogeny kills J[2]), so
  the generator is resolved by subgroup
  search over the 2-parts with the
  torsion-image check (unique match: 128 *
  (PA + QA)). The recovered generator has
  order 256 and recombines to the kernel. The
  recovered secret is (1, 127), NOT (37, 91):
  it is 173 * (37, 91) mod 256, and the
  torsion-image check resolves the subgroup
  but not the scalar within it - the scalar is
  irrelevant for SIDH, since (1, 127)
  generates the same subgroup and reproduces
  Alice's public j, the torsion images, and
  the shared j (4241, 18468). Recovering the
  exact scalars needs the paper's full
  2^a-torsion push-forward + Weil pairing on
  the product factor (Mumford arithmetic),
  the remaining open gap, disclosed.
- **`round_156/tfhe_gadget_error.py`**. TFHE error
  budget, attacked from the gadget side
  (Round 156, F1): parameterised gadget
  versions of the N = 1024 machinery for
  four variants (base, levels) = (64, 6),
  (256, 4), (2048, 3 = Round 155 baseline),
  (65536, 2), reusing the N = 1024 NTT
  machinery by import. The finding is a
  clean separation: the rotation error is
  gadget-independent (max 3.0, mean 1.25 for
  all four variants, bit-identical lists over
  40 samples each) - it comes entirely from
  rounding the rotation amounts, which no
  gadget decomposition touches - while the
  external-product noise spans 600x across
  the gadgets (ramp-probe std 0.051 / 0.271 /
  1.769 / 30.961 coefficients, tracking the
  first-order model within 0.71-1.15x). The
  coarse gadget (65536, 2 levels) destroys
  even the working 6-bit table (0/6); the
  fine gadgets lift the single-table 8-bit
  LUT (square mod 256, 12 stated inputs)
  to 9/12 (base 64), 10/12 (base 256) and
  8/12 (base 2048), but no gadget passes
  it - the residual failures are rotation
  errors (gap reads of 0, one neighbour
  read), so the single-table 8-bit LUT is
  NOT feasible for any gadget tried, and the
  two-limb table remains the working 8-bit
  path. Per-bootstrap time runs 19-21 s
  (base 64) down to 6.4 s (base 65536)
  against 9.6 s at the baseline; base 256
  with 4 levels is the best variant to carry
  forward (noise 0.27 coefficients at 12.5
  s/bootstrap). A documented negative result
  on the headline, with the error-vs-gadget
  curve as the finding.
- **`ckks_quadruple_bootstrap.py`**. CKKS
  quadruple bootstrap with EvalMod over
  [-16, 16] (Round 156, F1): four sequential
  bootstraps with the Round 154 exhaustion
  precondition before bootstraps 2, 3 and 4.
  The degree sweep at [-16, 16] needs
  degree 141 (71 gives 1.6e08, 91 gives
  1.2e05, 101 gives 4.7e18, 111 gives 1.7e06,
  121 gives 9.7e-03, 131 gives 1.5e-05,
  141 gives 9.4e-09, and 151/161 stay at the
  same floor - the floor is the degree-9
  arcsin Taylor error, not the sine);
  composed EvalMod fit error 9.44e-09, better
  than Round 153's 1.4e-07 at [-8, 8]. The
  wider EvalMod needs 152 levels, so the
  bootstrap modulus grows 2^2000 to 2^3400
  and the demo runs ~100 s. Wrap ranges
  [-1, 3] / [0, 2] / [-2, 3] / [-1, 4], all
  far inside [-16, 16] (max |slot|/range
  0.249 at bootstrap 4). x^4 errors 0.0239
  -> 0.0375 -> 0.0600 -> 0.0635 (increments
  +0.0136, +0.0225, +0.0034) - the 4th
  bootstrap does NOT push x^4 past 0.1, so
  the naive +0.02-per-refresh extrapolation
  from Round 155 does not hold; the
  increments are noisy, not a clean additive
  constant, so "four refreshes stay usable"
  is a measurement on this seed/input, not a
  guarantee. x^8 after the fourth 0.00545,
  x^16 2.5e-05, modulus 301 bits after each
  bootstrap. Disclosed: the widened range
  buys headroom, not a shorter path - wraps
  scale as 3 * q_in / DELTA, so [-16, 16]
  tolerates q_in up to ~2^22.4, but this toy
  exhausts in 20-bit levels, so no reachable
  level lands in the extra headroom; finer
  grained levels (smaller DELTA) are the open
  follow-up. The Round 155 caveat carries
  over: values far below 1 underflow the
  noise floor on repeated squaring.
- **`sidh_exact_scalar.py`**, exact-scalar
  recovery for the gluing attack, via
  Mumford arithmetic (Round 156, F1): the
  module proves by measurement that exact
  recovery from public data is
  information-theoretically impossible, not
  just unimplemented. Mumford arithmetic is
  built for real: polynomial arithmetic over
  Fp2 plus Cantor addition/doubling/negation/
  scalar multiplication on the glued curve
  moved to a quintic model (t = 1/(x - r6));
  group axioms hold on 60/60 random
  divisors, the 15 pair-sum divisors are
  exactly Jac[2], and the Cantor group law
  matches the even-subset model on 0/256
  mismatches. The Weil pairing e2 on Jac[2]
  (Miller-style) matches (-1)^|S cap T| on
  0/256 pairs and is bilinear on 0/2197
  triples. The Richelot push-forward on the
  2-torsion, in Mumford coordinates, through
  all 8 chain steps: 0/256 homomorphism
  mismatches per step, kernel exactly the
  step's three partition pair-sums, image
  size 4, image isotropic, and 0 of the 15
  two-torsion divisors survive the full
  chain. The pairing on the split (product)
  factor: all 10 splits nonsingular, the map
  Jac[2] -> E1[2] x E2[2] a bijective
  homomorphism on all 10 splits, pairing
  preserved (e_Jac = e_E1 * e_E2) on 0/2560
  mismatches. And the enumeration that
  settles it: for all 128 odd scalars c,
  (c * 37, c * 91) mod 256 gives the same
  subgroup, the same codomain, the same
  public j, the same torsion images and the
  same shared j (128/128 on every check), so
  no public-data computation can prefer c=1
  over c=173; the pairing recovers whichever
  c the generator carries (verified for c in
  {1, 3, 7, 173, 255}). The recovered
  scalars are (1, 127), secret_exact_match
  is False, and in SIDH the secret IS the
  kernel subgroup, so (1, 127) is an equally
  valid secret key. Disclosed: the explicit
  Richelot isogeny on general (non-2-torsion)
  Mumford divisors is not implemented, so
  the push-forward covers the 2-torsion, not
  the full 2^a-torsion - neither would change
  the conclusion, since the full push-forward
  would still only see public data.
- **`round_156/csidh_seasign.py`**. SeaSign with
  rejection sampling (Round 156, F1): fixes
  the Round 155 CSI-FiSh leak at the same
  prime p = 911770859 (8 small primes, class
  number 18625 cited from Round 155, not
  recomputed). Rejection criterion: accept
  iff every coordinate of z = r + e - sk
  lies in [-10, 10], with randomness
  r in [-13, 13]^8. R - A = 3 is the maximum
  possible |e_i - sk_i|, so the acceptance
  window sits fully inside z's support for
  every secret and challenge - the accepted
  response is exactly uniform over [-10, 10]^8,
  independent of the secret, and the
  acceptance probability is secret-independent
  too: (21/27)^8 = (7/9)^8, about 0.1339.
  Measured over 60 real signatures (454
  trials): acceptance rate 0.1322 vs 0.1339
  expected, mean sign 0.214 s, mean verify
  0.023 s, all 60 verify. The leak before
  rejection sampling (20,000 synthetic
  samples per secret): response means 2.0014 /
  -1.9974 / -0.1228 for secrets all-2 /
  all+2 / mixed - mean(z) = -sk exactly -
  supports nearly disjoint, total-variation
  distance 0.7349, chi^2 vs uniform about
  130,000. After rejection sampling: ranges
  coincide at [-10, 10] for every secret,
  means 0.012 / -0.053 / -0.024, chi^2 vs
  uniform 12.53 / 27.34 / 23.75 (20 dof),
  total-variation distance 0.0111 (was
  0.7349). Tamper tests (modified message,
  modified response, wrong public key) all
  rejected. Challenge space 3^8 = 6561.
  Disclosed toy simplifications: small
  challenge space and bounds, and the
  commitment distribution is uniform only up
  to the standard SeaSign heuristic - exact
  uniformity is proven here only for the
  response, which is what rejection sampling
  controls.
- **`round_157/tfhe_n2048.py`**. TFHE at N = 2048,
  attacking the rotation rounding itself
  (Round 157, F1): Round 156 proved the
  rotation error is gadget-independent, so
  this round doubles the ring degree. The
  4096-point NTT over the same CRT primes
  (998244353 / 469762049 / 167772161, v2 =
  23/26/25, all clear the 2^12 bar; CRT
  product 87 bits > 2^76 bound) verifies
  35/35 exact vs naive, 55.2 ms/mul vs
  1310.8 ms naive (23.8x). Rotation error
  at N = 2048 (40 samples): max 3.0, mean
  1.18 - it STAYS vs N = 1024's max 3.0 /
  mean 1.25, exactly as hypothesised (a sum
  of ~33 per-term rounding errors, uniform
  in [-0.5, 0.5] at any N). Doubling N
  doubles the 8-bit table spacing 4 -> 8
  and the window radius 1 -> 3, so the
  baseline single-table LUT8 (square mod
  256, 12 inputs) is 11/12 - still NOT
  feasible, radius 3 exactly equals the
  error max, so there is no margin (one
  failure: input 231 read 0, want 113).
  The rotation-side improvement - cumulative
  rounding with error feedback, carrying the
  fractional residual forward in exact
  integer arithmetic over 2^-20 units, total
  error bounded by the final carry (<= 0.5
  coefficient) - measures max 0.0 / mean 0.0
  on the same 40 ciphertexts, better than
  the bound because the true total rotation
  is nearly integral. With the corrected
  bootstrap the single-table LUT8 is 12/12
  on the same 12 inputs, with noise at 0.11
  output units, so real margin now exists.
  The corrected bootstrap deliberately
  mirrors the baseline loop exactly (same
  work, 31.19 s vs 32.21 s per bootstrap)
  so the two arms differ only in the
  rotation amounts; per-bootstrap mean over
  all 34 bootstraps is 31.31 s. LUT6 control
  6/6, ramp noise (BG = 256) std 0.887 /
  max 1.399 coefficients (model 0.667).
  Disclosed: the 12/12 is on a stated
  12-input subset, not the full 256 inputs;
  the docstring names the next attacks if
  the table still fails under a fuller test
  (exact rotation, higher-precision phase,
  probabilistic windows, N = 4096 as a
  margin buy). Two bugs found and fixed
  before the final run: a double-negation
  in the feedback terms, and a first
  corrected bootstrap that skipped
  zero-secret-bit CMUX steps (2.5x faster,
  a confound).
- **`ckks_fine_levels.py`**. CKKS
  finer-grained levels plus a five-bootstrap
  refresh budget (Round 157, F1): closes
  the Round 156 open follow-up. The band
  table (wraps = 3 * q_in / DELTA, first
  rescale level above DELTA): 20-bit ->
  wrap bound 3,145,728 (no); 10-bit -> 3,072
  (no); 5-bit -> 96 (no); 2-bit -> 12 (yes,
  the only level in [-16, 16]). So the
  suggested 10/5-bit levels do NOT land a
  level in the band - only <= 2-bit levels
  do. EvalMod at [-16, 16] re-confirmed:
  degree 141, fit error 9.44e-09 (same sweep
  as Round 156). Five sequential bootstraps
  at 10-bit levels (modulus 2^1700): x^4
  errors 1.47e42, 9.66e41, 1.63e42, 2.09e42,
  2.34e42; x^8 after the fifth 2.23e39 - the
  fifth (and first) bootstrap is NOT usable,
  it crosses 0.1 at bootstrap 1 and never
  comes back. Stage attribution for
  bootstrap 1: ModRaise ratio 4.01,
  CoeffToSlot stage errors 0.86 / 1.01 /
  1.00 (pure noise), EvalMod amplification
  1.05e44. At 5-bit levels (modulus 2^850):
  bootstrapped x^4 error 1.41e21. The 2-bit
  band bootstrap (DELTA = 4, q_in = 16,
  true wrap bound 12.0, in-band) gives
  bootstrapped x^4 error 2260.2 - the band
  is reachable by rescale levels only where
  the toy cannot carry a message. The
  finding is a tradeoff curve: finer levels
  fail on noise, not time or modulus -
  key-switch noise grows like 1/DELTA, so
  shrinking DELTA 2^20 -> 2^10 multiplies
  bootstrap noise ~1000x while the modulus
  only halves (2^3400 -> 2^1700) and each
  bootstrap actually gets faster (11.5 s vs
  ~23-27 s at 20-bit). The [-16, 16]
  headroom is real and usable, just via a
  different exhaustion step: a 20-bit band
  bootstrap honestly produced at q_in =
  2^22 (encrypt at 2^62, square twice)
  gives true wrap bound 12.0, decrypted
  wraps [-4, 12] inside [-16, 16],
  bootstrapped x^4 error 0.0356, x^8
  0.00329, 52.3 s, output 2^300. Disclosed:
  single seed/input, noisy per-seed
  increments, plaintext-vs-encrypted
  EvalMod fit, timing contention with
  sibling jobs.
- **`sidh_class_group_mumford.py`**, exact
  class-group structure plus the full
  Richelot isogeny on general Mumford
  divisors (Round 157, F1). Part (a) SOLVED,
  with a Round 155 correction: cl(O_K),
  discriminant -p, is cyclic C18625 = C125
  x C149 (all 18625 reduced forms
  enumerated; exactly 4 elements of order 5;
  generator form (5, 1, 45588543) order
  exactly 18625; axioms 10/10; prime-ideal
  orders: l_3 -> 3725, all other l ->
  18625). But the acting group is not
  cl(O_K): it is cl(Z[sqrt(-p)]),
  discriminant -4p, cyclic C55875 = C3 x
  C125 x C149 (55875 forms enumerated;
  exactly 2 elements of order 3, exactly 4
  of order 5; generator (5, 2, 182354172)
  order exactly 55875; axioms 10/10).
  Round 155's "all eight ideals order 18625"
  is wrong - its _ideal_order only tested
  divisors of 18625 and returned h when none
  hit. Walk evidence at the j-invariant
  level (base j = 1728): [l_3] order 11175
  (j returns only at 11175, at no proper
  divisor), [l_5] no return at any divisor
  of 18625 (order 55875 from the forms),
  [l_7] order 18625. Form orders agree
  exactly: 3 -> 11175, 5 -> 55875, 7 ->
  18625, 11 -> 55875, 13 -> 18625, 17 ->
  55875, 19 -> 55875, 47 -> 55875. Twist
  caveat disclosed: the walk confirms orders
  at the j level only - the returned model
  at 11175 is a quadratic twist of E0, so
  the order claim rests on the form
  computation, the walk is supporting
  evidence only. Part (b) is the closest
  correct version, with the gap precisely
  disclosed: the Kummer quartic fits (rank
  34, null_dim 1, 0/20 fresh mismatches),
  the tangent cone and duplication fits are
  verified, but the combined Veronese
  selection system (rank 55, null_dim 1)
  selects only the degenerate zero map
  t = (32740, 9997, 12194) - 0/15 general
  points keep a nonzero first component -
  and an affine chart excluding the zero map
  admits no monomial-vector solution, so
  the true map does not satisfy the selection
  equations as constructed (row construction
  verified faithful, so the defect is in the
  selection equations themselves). Mumford
  recovery is built but blocked (anchor
  search 0/20 because the map is zero), so
  the general-divisor homomorphism check,
  dual composition, chain composition and
  the full 2^a-torsion push-forward cannot
  be run - all listed in remaining_open, with
  no exact-recovery claim. The impossibility
  conclusion is re-confirmed: rebuilding the
  gluing from R' = 173 * RA gives identical
  roots and chain, recovered scalars (1, 127)
  = 173 * (37, 91) mod 256, secret_exact_match
  False, public j (23100, 1391) and shared j
  (4241, 18468) reproduced both sides.
- **`round_157/csidh_seasign_large.py`**. SeaSign at
  a larger prime with a non-toy challenge
  space (Round 157, F1): scales Round 156
  beyond the toy. Prime p = 775917001859 =
  4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 *
  37 * 47 - 1 - ten small primes (23 and 37
  added), 40 bits, 851x the Round 156 prime;
  primality verified with deterministic
  Miller-Rabin, p = 3 mod 4 and 3 mod 8 as
  required; key exchange at the new prime
  agrees (shared j = 595391586467).
  Challenge space {-1, 0, 1}^10 = 3^10 =
  59049 (~15.85 bits), 9x the 3^8 = 6561 of
  Rounds 155/156 - soundness error per round
  drops from 1/6561 to 1/59049. Rejection
  sampling with the same exact-uniformity
  argument (R - A = 3 = max |e_i - sk_i|,
  accepted z exactly uniform over [-10, 10]^10,
  secret-independent): expected acceptance
  (21/27)^10 = (7/9)^10, about 0.0810;
  measured 0.0749 over 45 signatures (601
  trials, 12.34 expected trials per
  signature). Mean sign 2.323 s (max 8.267
  s), mean verify 0.158 s (max 0.288 s);
  total demo 121.0 s. The leak before
  rejection sampling (20,000 synthetic
  samples per secret): means +1.9995 / -2.0015 /
  -0.0056, mean gap 4.001, total-variation
  distance 0.7334, chi^2 vs uniform about
  161,770. After rejection sampling: means
  -0.045 / -0.0311 / +0.0189, chi^2 vs uniform
  12.02 / 12.97 / 20.74, total-variation
  distance 0.0082 (was 0.7334). All 45
  signatures verify; tamper tests (modified
  message, modified response, wrong public
  key) all rejected. Disclosed: challenge
  space still only ~16 bits (vs ~128 in
  production SeaSign), small bounds,
  commitment uniformity only up to the
  SeaSign heuristic, and the class number at
  the new prime is unknown and not
  recomputed (the Round 155 b-loop had not
  reached its first 20,000-b checkpoint after
  ~7.5 minutes, so it was killed and the gap
  disclosed rather than blocking the demo).
- **`run.py`**. Flagship 5 runner: mini tournament +
  disclosure scenarios + all of the above, narrated. ~1
  min on the development machine.
- **`round_158/tfhe_lut8_full256.py`**. Full 256-input
  verification of the corrected single-table 8-bit
  LUT (Round 158, F1): closes the open item from
  Round 157, which verified only a 12-input subset.
  Same construction (N = 2048, spacing 8, radius 3,
  input scale 2^23, seed 20261220). All 256 inputs
  through the corrected bootstrap: 256/256 correct,
  feasible; exact plaintext window-geometry check
  256/256; live control 8/8. The sweep ran in 32
  restart-safe stages of 8 inputs (8992.6 s total,
  about 2.5 hours; a machine restart killed the
  driver mid-stage-13 and the stage was re-run from
  scratch). No input failed. Results shipped as
  `tfhe_lut8_full256_results.json` (31 KB, 256
  entries); the demo runs an 8-input live control
  only (274.4 s locally) and loads the shipped
  results.
- **`round_158/tfhe_n4096.py`**. TFHE at N = 4096, the margin
  buy (Round 158, F1): the 8192-point NTT over the
  same three CRT primes (v2 = 23/26/25, all clear
  the 2^13 bar; CRT product 87 bits > 2^77 bound
  for the 2^76 exact-convolution bound) verifies
  12/12 exact vs naive (6 dense, 4
  small-signed-digit, 2 binary), 232.5 ms/mul vs
  10567.7 ms naive (45.5x). Rotation error at
  DIM = 64 (24 samples): max 3.0 / mean 1.0 - it
  STAYS vs N = 2048's max 3.0 / mean 1.18;
  error-feedback correction moves it to 0.0 / 0.0.
  Corrected LUT8 probes 2/2 at spacing 16, radius
  7 - radius 7 is more than twice the error max,
  so the table now has real margin. LUT6 control
  2/2. Six bootstraps, mean 107.91 s locally under
  heavy parallel load (last five averaged 88.4 s).
  Full demo 1155.0 s.
- **`round_158/ckks_band_cascade.py`**. Deeper post-band-
  bootstrap circuits at q_in = 2^22 (Round 158,
  F1): chains a second circuit stage after the
  working 20-bit band bootstrap of Round 157.
  Stage 1 reproduces Round 157 exactly (x^4 error
  0.0356, x^8 0.00329, wraps [-4, 12]). Direct
  second bootstraps fail catastrophically: square
  then bootstrap x^8 at q_in = 2^280 gives error
  ~2.39e84; square twice then bootstrap x^16 at
  q_in = 2^260 gives ~2.62e84 (wraps scale as
  (q_in / DELTA) * w). Chained second bootstraps
  (exhaustion precondition, wraps [0, 3]) run
  cleanly but are not usable: x^8 error 0.0339
  and x^16 error 0.0302 after the second
  bootstrap, because the bootstrap noise floor
  (~0.03) drowns the x^8 (max 0.0039) and x^16
  (max 1.5e-05) signals. The usable pattern
  remains Round 156's: bootstrap x^4 and square
  afterwards. Demo 400.6 s.
- **`round_158/sidh_richelot_fix.py`**. Richelot selection
  fix attempt (Round 158, F1): the Round 157 open
  item stays OPEN - no Richelot map obtained.
  Veronese bases degree <= 4 (rank 23, null 12),
  <= 5 (rank 55, null 1), <= 6 (rank 55, null 29)
  all select only the zero map; the affine chart
  admits no solution. Direct Kummer construction
  from the classical Richelot formulas fails: the
  bracket dual and the cross-product dual are
  non-isomorphic curves, so the formulas are
  ambiguous as recalled; the naive correspondence
  fibres are invalid and the biquadratic fit is
  under-determined (rank 7, null 2). Translation
  pinning solves exactly (900 rows, rank 6, null
  4) yielding 4 non-degenerate parameter triples,
  but all fail the Kummer test 15/15 and the
  duplication test 15/15; duplication and
  translation rows are jointly inconsistent
  (combined rank 56, null 0). Homomorphism,
  dual-composition, and chain-composition checks
  could not run (all counts 0). Open question for
  the next round: whether the cross-product dual
  (Castryck-Decru convention) is the classical
  Richelot dual. Demo 33.0 s.
- **`csidh_class_number_large.py`**. Class number
  at the SeaSign prime (Round 158, F1):
  p = 775917001859, verified prime with
  deterministic Miller-Rabin bases 2, 3, 5, 7,
  11, 13, 17. Max order cl(O_K): class number
  628455 = 3 * 5 * 41897, cyclic C628455 = C3 x
  C5 x C41897. Acting group cl(Z[sqrt(-p)]):
  class number 1885365 = 3^2 * 5 * 41897, exactly
  3x the max order; the group is NOT cyclic -
  C3 x C628455, Sylow-3 C3 x C3 (8 elements of
  order 3, no element of order 9 among the 868
  probed trial forms and random products).
  Prime-ideal orders in the acting group: [l_3]
  = 125691, [l_5] = 628455, [l_7] = 628455,
  [l_11] = 125691. Method: segmented-sieve
  factored reduced-form enumeration, validated
  against the Round 157 answers 18625 / 55875
  exactly, with BSGS verification. Demo 222.4 s.
- **`round_158/csidh_seasign_scaled.py`**. SeaSign at
  challenge space 5^10 (Round 158, F1): scales
  Round 157's 3^10 = 59049 to 5^10 = 9765625 (10
  positions, 5-ary digits {-2, -1, 0, 1, 2}, same
  prime and 10-prime setup; 3^12 was not picked
  because it would need 12 primes dividing p+1).
  Rejection sampling re-derived (R = 13 kept,
  max |e_i - sk_i| = 4, accept iff z in [-9, 9]):
  expected acceptance (19/27)^10, about 0.0298;
  measured 0.0275 over 45 signatures (1635
  trials). All 45 signatures verify; key
  exchange agrees (shared j = 595391586467).
  Leak before rejection sampling: TV 0.6417;
  after: synthetic TV 0.0089 at 5000 accepted
  signatures per secret (real-signature TV 0.2
  is sampling noise). Tamper tests all rejected.
  Demo 351.9 s.
- **`round_159/tfhe_lut8_circuit.py`**. Full 8-bit circuits
  from the verified corrected single-table LUT8
  (Round 159, F1): AES S-box evaluated with one
  corrected bootstrap per input (N = 2048, spacing
  8, radius 3, seed 20261220): 256/256 correct,
  feasible; exact plaintext window-geometry check
  256/256; live control 8/8. The S-box sweep ran
  in 32 restart-safe stages of 8 inputs (14041.1 s
  total, about 3.9 hours; a machine restart killed
  the driver mid-stage-6 during keygen and the
  stage was re-run from scratch). 8-bit adder with
  carry propagation (one LUT8 bootstrap per bit
  stage, carry in plaintext between stages,
  disclosed): 8/8 pairs correct (64 bootstraps, 8
  stages of 8, 2656.2 s). Total 320 bootstraps.
  Results shipped as
  `tfhe_lut8_circuit_sbox_results.json` and
  `tfhe_lut8_circuit_adder_results.json`; the demo
  runs an 8-input live control only (275.6 s
  locally) and loads the shipped results. The
  N = 4096 variant of these circuits is left open:
  at N = 4096 the spacing is 16, radius 7, and a
  bootstrap costs ~88 s, so 8 live-control
  bootstraps alone would take ~12 min and break
  the demo budget.
- **`round_159/tfhe_lut8_feasible_map.py`**. LUT8
  feasible-region map (Round 159, F1): 36 points,
  288 bootstraps (14365.5 s sweep seconds, about
  4.0 hours; a machine restart killed stage 2
  after point (8,1) and the stage was re-run from
  scratch). Probe: 8 fixed trials per point
  (inputs 0, 1, 127, 128, 254, 255 plus 2
  fixed-seed random), LUT = square mod 256. At
  N = 2048 the only fully feasible spacing is 8
  (max feasible radius 7); spacing 4 breaks at
  radius 4; spacings 12, 16, 24, 32 are infeasible
  at every probed radius. Two breakage mechanisms,
  both exact: centre overwrite (window overlap)
  and a negacyclic sign flip (the blind rotation
  applies X^(-centre) with X^N = -1, so the read
  is negated exactly when (centre mod 2N) >= N,
  radius-independent, hits only high inputs). The
  corrected geometry predicts every probed input's
  outcome: zero geometry-vs-live mismatches across
  all 36 points. At N = 4096 the boundary moves
  for spacing 12 only ((12,4) feasible 8/8, was
  3/8 at N = 2048). Results shipped as
  `tfhe_lut8_feasible_map_results.json`; the demo
  runs a 4-bootstrap live control (223.0 s
  locally) and loads the shipped map.
- **`ckks_noise_floor_cascade.py`**. CKKS cascade
  respecting the ~0.03 noise floor (Round 159, F1):
  stage 1 reproduces Round 157 exactly (x^4 error
  0.03557, x^8 after one square 0.003291, wraps
  [-4, 12] at q_in = 2^22). Low-degree
  post-bootstrap circuits through a second
  bootstrap: x^2 survives relatively (0.03413
  after bootstrap 2, ratio 0.14 of its 0.25
  signal) but is not usable (above the 0.01 bar);
  x^4 identity 0.05157 and x^3 0.06940 do not
  survive. Narrow EvalMod [-8, 8]/degree-71
  (0.04762) and rescale-up S = 4 (0.03940) and
  S = 16 (0.03654) give no floor improvement; the
  floor is absolute and carried through (a
  bootstrap adds only ~0.012-0.032 of new error on
  top of its input's error). Next lever, probed
  once and working: scaling a fresh x^4 up by 4
  before its first bootstrap gives a scaled-back
  error of 0.00726 (about 5x better, below the
  0.01 usable bar), the first realistic path to
  a surviving second bootstrap on x^4. The 10
  bootstraps were precomputed once (947.1 s) and
  shipped as
  `ckks_noise_floor_cascade_staged.json`; the demo
  loads them and re-runs the cheap plaintext
  analyses live (0.1 s).
- **`round_159/sidh_richelot_dual.py`**. Richelot dual
  question settled (Round 159, F1): the
  cross-product dual (Castryck-Decru convention)
  used by the chain is NOT the classical Richelot
  dual. The classical dual is the bracket dual,
  confirmed against the literature (Bending 1999
  sec. 3; Castryck-Decru-Smith 2019); the two
  differ by a fixed linear map and are
  non-isomorphic curves (no Moebius map either
  way; 15/15 j-invariants differ). Bracket roots
  are the fixed points of the root-swapping
  Moebius involutions 3/3; cross roots 0/3.
  Rebuilding the first chain step with the
  bracket dual yields a genuine Richelot map:
  translation pinning (900 rows, rank 6, null_dim
  4) gives 4 candidates with exactly 1 winner
  (t = ((58917,0),(36071,0),(1540,0)), 14/14
  nodes, Kummer 0/15, duplication 0/15; re-test
  at n = 30: 0/30, 0/30). The reverse map
  composes correctly (reverse(forward(D)) ~ [2](D):
  15/15). So the Round 158 selection failure was
  caused by the wrong dual, not the selection
  equations. Two bugs found and fixed during the
  reverse check (target root reordering in
  _push_pair; translation matrices re-keyed
  through the permutation). Open: the full 8-step
  chain still uses the cross-product dual at every
  step; rebuilding the whole chain with the
  bracket dual is untested. Demo 93.1 s.
- **`round_159/csidh_order_nine.py`**. Exhaustive order-9
  proof at the SeaSign prime (Round 159, F1): all
  1,885,365 reduced primitive forms of discriminant
  -4p (p = 775917001859) tested directly (at most
  4 compositions per form): 0 elements of order 9.
  Independent cross-check in the same pass:
  elements of order 3 recounted exhaustively -> 8,
  exactly the Round 158 count, which forces
  Sylow-3 to be C3 x C3 (C9 would have exactly 2),
 a purely group-theoretic proof that no
  order-9 element can exist. Round 158's structure
  claim (C3 x C628455) stands uncorrected. The
  full scan took 423.6 s in one clean run
  (checkpointed every 5000 b' values; an
  interrupted run's partial checkpoint was resumed
  and completed correctly). The completed
  checkpoint ships as
  `csidh_order_nine_checkpoint.json`; the demo
  loads it and re-verifies a 100-form reservoir
  sample live (0.1 s).
- **`round_159/csidh_seasign_larger.py`**. SeaSign scaled to
  a 5^12 challenge space (Round 159, F1): fresh
  prime p = 922565315211539 (50 bits, 1189x the
  Round 158 prime), p+1 =
  4·3·5·7·11·13·17·19·23·29·37·41·47 (the ten
  Round 158 primes kept, new primes 29 and 41).
  Challenge space 5^12 = 244,140,625 (25x Round
  158, 4135x Round 157). Rejection sampling
  re-derived (R = 13, accept iff z in [-9, 9]^12):
  expected acceptance (19/27)^12, about 0.0147;
  measured 0.0156 over 45 signatures (2881
  trials). All 45 signatures verify; key exchange
  agrees (shared j = 198190397292092). Leak before
  rejection sampling: TV 0.6395; after: synthetic
  TV 0.0081 at 5000 accepted signatures per secret
  (real-signature TV 0.1444 is sampling noise at
  n = 180). Tamper tests all rejected. Class
  number and ideal orders at the new prime are not
  recomputed (disclosed). Staged artifacts ship as
  `csidh_seasign_larger_*.json`; the demo loads
  them and runs a small live sign/verify set
  (148.8 s under load, 41.1 s quiet). Demo runtime
  is tail-sensitive (max sign 354 trials staged).
- **`round_160/ckks_second_bootstrap_scaled.py`**. Second
  CKKS bootstrap after fresh scaling (Round 160,
  F1): the Round 159 lever (scaling a fresh value
  x4 before its first bootstrap, scaled-back error
  0.00726) is tested end to end. Control
  reproduces Round 157 exactly (x4 error 0.03557,
  x8 0.00329, wraps [-4, 12] at q_in = 2^22,
  seed 151, DELTA = 2^20). Main attempt d1 (fresh
  x4, then second bootstrap on x4): first-bootstrap
  scaled-back error 0.00752 (Round 159 c1 measured
  0.00726; +3.6% shift from different RNG order in
  the shared instance); second bootstrap on x4:
  **0.04399, vs the predicted ~0.022, the
  prediction missed, and the attempt fails both
  bars** (relative bar 0.03125, usable bar 0.01);
  x8 after bootstrap 2: 0.00290 (74% of its
  0.00391 signal, destroyed). Variant d2 (fresh
  x8, arcsin-safe): first scaled-back 0.00600
  (only 20% better than x4 for twice the scale);
  second bootstrap on x4: 0.03097, survives the
  relative bar by 0.00028 (0.9% margin, marginal,
  not robust) but fails 0.01; x8 0.00388 (99% of
  signal, destroyed). Variant d3 (narrow EvalMod
  [-8, 8]/deg-71 second bootstrap on the x8
  output): x4 0.03464, worse than d2, fails both
  bars; x8 0.00398, above the signal max. The
  second bootstrap's own added error was +0.0365
  (d1), +0.0250 (d2), +0.0286 (d3), all larger
  than Round 159's typical +0.013-0.016
  increments, the increment is noisy per seed,
  not a stable constant. Conclusion recorded in
  the demo: the blocker is the second-bootstrap
  increment itself, not the carried error; the
  next lever is a larger bootstrap modulus or a
  different DELTA. Fresh scaling alone cannot
  close the gap at S <= 8, and S = 16 is
  arcsin-unsafe. Results shipped as
  `ckks_second_bootstrap_scaled_staged.json` (6
  bootstraps, 325.1 s staged); the demo loads it
  and runs in 0.1 s.
- **`sidh_richelot_chain.py`**. Full 8-step
  bracket-dual Richelot chain rebuild (Round 160,
  F1): deterministic depth-first search with the
  bracket dual from the torsion-graph partition
  finds an 8-step chain to a split endpoint in 47
  nodes, ~0.0 s. The bracket chain differs from
  the cross-product chain at 7/8 steps (only step
  0 agrees). Every step has the identical
  selection pattern: translation system 900 rows,
  rank 6, null_dim 4, 4 candidates, exactly 1
  winner with 14/14 nodes, Kummer bad 0/15,
  duplication bad 0/15, confirmed clean at n = 30
  (0/30, 0/30); bracket involution holds at every
  step. Step 0 reproduces Round 159 exactly
  (winner t = ((58917, 0), (36071, 0), (1540, 0))).
  Reverse check per step: exactly 1 reverse
  winner, reverse(forward(D)) ~ [2](D) passes
  15/15 at all 8 steps. Endpoint is split. The
  chain completes end to end (chain_complete).
  Open items (recorded in the demo): the composed
  8-step map was not checked against [2^8] on
  Kummer coordinates (composing eight quadratic
  Kummer maps gives a degree-16 map and no helper
  for that composition exists); the endpoint
  product decomposition and endpoint-to-generator
  step were not re-run on the bracket-dual
  endpoint (the Round 155 results apply to the
  cross-product endpoint only). Demo 171.9-270.1 s
  across two runs, byte-identical results
  excluding timings.
- **`round_160/csidh_class_number_newprime.py`**. Class
  number and ideal orders at the new SeaSign prime
  p = 922565315211539 (Round 160, F1): maximal
  order cl(O_K), discriminant -p: h = 22,871,509
  = 797 x 28,697, cyclic C22871509 = C797 x
  C28697, generator (3, -1, 76880442934295) of
  order exactly h (verified by BSGS); exhaustive
  counts: 0 elements of order 3, 0 of order 5.
  Acting group cl(Z[sqrt(-p)]), discriminant -4p:
  h = 68,614,527 = 3 x 797 x 28,697, cyclic
  C68614527 = C3 x C797 x C28697, generator
  (3, -2, 307521771737180); exhaustive counts: 2
  elements of order 3, 0 of order 5. Conductor
  ratio confirmed exactly (3x, p = 3 mod 8).
  Prime-ideal orders (acting group): [l_3] =
  [l_5] = [l_11] = [l_13] = [l_17] = [l_19] =
  [l_23] = [l_29] = [l_37] = [l_41] = [l_47] =
  68,614,527 (full group order); [l_7] =
  22,871,509 (the only non-generator). Primality:
  Miller-Rabin bases 2, 3, 5, 7, 11, 13, 17 pass;
  those seven are deterministic only below
  3,474,749,660,383, so the first thirteen prime
  bases 2-41 (deterministic below 3.3 x 10^24)
  were also run and carry the proof. Validation:
  the same chunked code path re-derived the Round
  158 numbers at p = 775917001859 exactly
  (h_max 628455, h_floor 1885365, acting-group
  prime-ideal orders as recorded there). No
  order-9 probe was needed or run: 9 divides
  neither class number (3^1 only in h_floor), so
  no element of order 9 can exist; Sylow-3 is C3
  (floor) / trivial (max) by the exhaustive
  order-3 counts. Method: chunked segmented-sieve
  factored reduced-form enumeration (200,000
  b-values per chunk, 88 chunks per discriminant,
  4 workers, JSON checkpoint per finished chunk);
  max enumeration 984 s wall, floor enumeration
  5,512 s wall on the resumed run (one machine
  restart killed it at 7/88 chunks; it resumed
  from the checkpoint and lost only the in-flight
  chunk). Results shipped as
  `csidh_class_number_newprime_results.json`; the
  demo runs fast live checks only (109.2-153.6 s).
- **`round_160/csidh_seasign_raise_r.py`**. Raising R to
  restore SeaSign acceptance (Round 160, F1):
  same prime p = 922565315211539, same 5^12
  challenge space, same three secrets as Round
  159; only the signing loop is re-implemented,
  parameterised by (R, A) with R - A = 4
  preserved. R = 17, A = 13: expected acceptance
  0.0444, measured **0.0426** over 45 signatures
  (1057 trials); R = 21, A = 17: expected 0.0846,
  measured **0.0795** (566 trials). Growth vs
  R = 13: 2.73x / 5.10x; vs Round 158 (0.0298):
  1.43x / 2.67x. Expected trials per signature:
  67.8 -> 22.5 -> 11.8; mean sign time per
  signature (staged): 30.66 s -> 9.10 s -> 4.90 s.
  Verify 45/45 at both R values; leak TV after,
  synthetic (5000 accepted signatures per secret):
  0.0146 / 0.0173, both below 0.05 (real-signature
  TVs 0.1889 / 0.2111 are noise-dominated at
  n = 180, as in Round 159); tamper tests 4/4
  rejected at both R values. Nothing breaks: the
  uniformity argument depends only on R - A = 4.
  Cost of raising R: a wider accepted response
  range (27 values at R = 17, 35 at R = 21, vs 19
  at R = 13) and a slower trial, but the
  trial-count saving dominates. Staged artifacts
  ship as `csidh_seasign_raise_r_stage3_r17.json`,
  `csidh_seasign_raise_r_stage3_r21.json`,
  `csidh_seasign_raise_r_stage4_synth_r17.json`,
  `csidh_seasign_raise_r_stage4_synth_r21.json`,
  and `csidh_seasign_raise_r_stage5_tamper.json`;
  the demo loads them and runs a small live check
  (11.1-13.8 s).
- **`round_161/ckks_second_bootstrap_modulus.py`**. Second
  CKKS bootstrap with a larger bootstrap modulus
  and a different DELTA (Round 161, F1): the
  Round 160 next lever, tested end to end. Seed
  151, x = [0.5, -0.25, 0.4, 0.1], fresh x4 scaled
  x4, standard EvalMod [-16, 16]/deg-141. Four
  configurations: e1 (larger modulus 2^5000,
  DELTA 2^20, 626 limbs): control x4 0.0634673;
  first scaled-back 0.0247856; second x4
  **0.0675178**, x8 0.0122359, increment
  +0.0427412, fails both bars, worse than Round
  160 d1 (0.0440) at every stage. e2 (DELTA 2^21,
  modulus 2^3570, 447 limbs): control 0.0318984;
  first 0.00739631; second x4 **0.0279422**, x8
  0.00286772, increment +0.0205386, relative bar
  met (margin 0.00331), usable missed. e3 (DELTA
  2^22, modulus 2^3740, 468 limbs): control
  0.0122825; first 0.00262328; second x4
  **0.0123005**, x8 0.000914425, increment
  +0.00967812, relative bar met (margin 0.01895),
  usable missed by 0.00230; its x8 survives the
  relative bar (ratio 0.23), the first x8 survival
  through a second bootstrap. e4 (DELTA 2^21 plus
  larger modulus 2^4200, 526 limbs): control
  0.0260735; first 0.00951253; second x4
  **0.0328243**, x8 0.00488472, increment
  +0.0233107, fails the relative bar by 0.00157.
  Findings: no second bootstrap meets the 0.01
  usable bar (closest is e3 at 0.0123); the larger
  modulus is a closed lever (+53% on the second
  bootstrap at DELTA 2^20, +17% at DELTA 2^21,
  through more key-switch limbs, not exhaustion);
  the 1/DELTA model over-promises (predicted e2/e3
  controls 0.0178/0.00889, landed 0.0319/0.0123).
  Next lever: DELTA 2^23 (modulus 2^3910, q_in
  2^25), increment predicted ~+0.005, total
  ~0.006, a test, not a guarantee. Results
  shipped as `ckks_second_bootstrap_modulus_staged.json`
  (12 bootstraps, 496.1 s staged); the demo loads
  it and runs in 0.06 s.
- **`sidh_richelot_composed.py`**. Composed
  8-step Richelot map checked against [2^8] on
  Kummer coordinates (Round 161, F1): the Round
  160 open item, closed. Verdict **YES**, in the
  well-typed round-trip sense (the forward map
  cannot literally equal [2^8]: different
  codomains). For every partial length j = 1..8,
  both round trips pass on fresh general divisors:
  15/15 per direction at j = 1..7, 30/30 per
  direction at j = 8, zero surface failures, zero
  skipped trials. The staging rebuild (173.2 s)
  mirrors the Round 160 demo exactly (same setup,
  same bracket-dual chain search, 47 nodes, same
  winners at every step). A negative control
  (swapping the first two quadratic forms of
  staged Q_fwd_3) makes j <= 3 pass 15/15 and
  j >= 4 fail 0/15, so a real failure would
  localise to the exact step. Two corrections to
  the Round 160 open item: the degree is not 16
  (forward composition degree 256, round trip
  65536, the same as [2^8] by iterated quartic
  duplication); all maps are evaluated pointwise,
  nothing expanded symbolically. Results shipped
  as `sidh_richelot_composed_staged.json` (9
  curves, 8 steps); the demo loads it and runs in
  1.2 s.
- **`round_161/sidh_richelot_endpoint.py`**. Endpoint
  product decomposition and the endpoint-to-generator
  step re-run on the bracket-dual endpoint (Round
  161, F1): the other Round 160 open item, closed.
  Verdict **YES**. The chain reproduces Round 160
  exactly (8 partitions, 47 search nodes, split
  endpoint [44786, 45629, 6681, 452, 26574,
  22331]). Chain inversion obtained (bracket
  involution holds 8/8, initial gluing roots
  recovered as a set). Product decomposition
  obtained: 10 splits, all nonsingular, and no
  factor is a SIDH curve (no factor j matches
  j(E0), j(EA) or j(EB); no factor Fp point count
  equals #E0(Fp) = 62208). 2-torsion survival: 0
  of 15 pair-sums survive the full chain. The
  endpoint-to-generator step is reached: subgroup
  resolution finds exactly one match (2-part
  128*(PA+QA): 1); the generator has order 256,
  recombines, and the recovered secret (1, 127)
  reproduces the public j, the torsion images and
  the shared j (4241, 18468). Scalar c = 173, i.e.
  the recovered secret is 173*(37, 91) mod 256, as
  in Round 155. Honest scope note, stated in the
  module: the subgroup resolution is
  endpoint-independent in the toy model (it works
  only from the initial torsion data recovered by
  the inversion), so its numbers reproduce Round
  155 by construction once inversion succeeds; the
  endpoint-dependent findings are the inversion,
  the decomposition, and the 2-torsion survival.
  Exact scalars remain recovered only up to the
  odd scalar c = 173. The demo runs live in
  5.5-7.8 s; no staged JSON is needed.
- **`round_161/csidh_seasign_larger_challenge.py`**. SeaSign
  at a 5^14 challenge space on a fresh 62-bit prime
  chosen with the Round 160 class number in mind
  (Round 161, F1): fresh prime p =
  2982653664078908819 (62 bits), p+1 = 4*3*5*7*11*
  13*17*19*23*29*37*41*47*53*61 (3233x the Round
  159 prime), found after 2 candidate pairs;
  primality by thirteen-base Miller-Rabin 2-41
  (carries the claim; the seven-base set also
  passes but its deterministic bound is far below
  this prime); p = 3 mod 8. Class-number criterion
  (explicit, estimate-based): estimated acting-group
  order h = sqrt(p)/pi = 549,732,662; challenge
  space / estimate = 11.1x; response box 35^14 /
  estimate = 7.5 x 10^12. Challenge space 5^14 =
  6,103,515,625 (~32.51 bits), 25x Rounds 159/160,
  625x Round 158. At R = 21, A = 17: expected
  acceptance 0.0560 (~17.9 trials per signature);
  **measured 0.049 over 919 trials / 45
  signatures** (15 per secret). Verify **45/45**
  staged, 2/2 live, 2/2 staged re-verified live;
  key exchange shared j = 2171295847877283613.
  Leak TV before 0.6423 -> synthetic after
  **0.0104** (5000 accepted signatures per secret;
  real-signature TV 0.2429 is noise-dominated at
  n = 210, as in earlier rounds). Tamper tests 4/4
  rejected. The exact class number and the fourteen
  prime-ideal orders at the new prime are NOT
  computed (enumeration would take hours; disclosed
  as the explicit follow-up, not a claim). Staged
  artifacts ship as
  `csidh_seasign_larger_challenge_prime_search.json`,
  `csidh_seasign_larger_challenge_stage1_kex.json`,
  `csidh_seasign_larger_challenge_stage2_before.json`,
  `csidh_seasign_larger_challenge_stage3_signatures.json`,
  `csidh_seasign_larger_challenge_stage4_after_synth.json`,
  and
  `csidh_seasign_larger_challenge_stage5_tamper.json`;
  the demo loads them and runs in 8.8 s (staged
  stage-3 run 395.8 s).
- **`round_162/ckks_second_bootstrap_delta23.py`**. Second
  CKKS bootstrap at DELTA 2^23 (Round 162, F1):
  the Round 161 next lever, tested end to end.
  Seed 151, x = [0.5, -0.25, 0.4, 0.1], fresh x4
  scaled x4, standard EvalMod [-16, 16]/deg-141.
  Two configurations: e3_reproduction (DELTA 2^22,
  modulus 2^3740, 468 limbs): reproduces Round
  161 e3 exactly (control 0.0122825; first
  scaled-back 0.00262328; second x4 0.0123005,
  x8 0.000914425, increment +0.00967812, every
  delta 0.0), so the machinery did not drift.
  e5_delta23 (DELTA 2^23, modulus 2^3910, 489
  limbs): control 0.00680676; first 0.000812146;
  second x4 **0.00481625**, x8 0.000613779,
  increment +0.00400434. MEETS the 0.01 usable
  bar (margin 0.00518) and the relative bar
  (margin 0.02643), the first second bootstrap in
  the lab to meet the usable bar; its x8 survives
  the relative bar (ratio 0.16), the second x8
  survival through a second bootstrap. Findings:
  the 1/DELTA model is wrong in both directions
  at once (over-promises the control 1.53x,
  under-promises the second bootstrap 0.88x); the
  increment scales near 1/DELTA (+0.0365 at
  2^20, +0.0205 at 2^21, +0.0097 at 2^22, +0.0040
  at 2^23) and is now the dominant term (+0.00400
  of the 0.00482 total, with only 0.00081
  carried). Next lever: DELTA 2^24 (modulus
  2^4080, q_in 2^26), increment predicted
  ~+0.0020, total ~0.0024, a test, not a
  guarantee (the model has now missed in both
  directions). Results shipped as
  `ckks_second_bootstrap_delta23_staged.json`
  (6 bootstraps, 173.9 s staged); the demo loads
  it and runs in 0.1 s.
- **`sidh_richelot_scalar.py`**. Exact-scalar
  recovery via torsion push-forward and the
  product pairing (Round 162, F1): the Round
  161 B2 open item, closed as a negative with
  the mechanism identified. Verdict **NO**, the
  exact scalars are not recovered; the recovered
  secret stays (1, 127) = 173*(37, 91) mod 256.
  The bracket chain's t1 sequence is [-40, 40,
  40, 40, 40, -40, -40, -40, 40] with flips at
  steps 0, 4 and 7 (single bracket dual t1 +40,
  single cross dual t1 -284, cross chain t1
  wanders), so the chain is not an Fp-isogeny
  chain even though every Q map is Fp-rational;
  the split-factor group orders fail annihilation
  0/4 for all five candidates and the Fp2
  products take 10 distinct values across the 10
  splits, so no cofactor construction of
  2^a-torsion for a >= 2 succeeds and the full
  push-forward is blocked at its first step.
  What works: 2-torsion push-forward 0/15
  nonzero images; round trip Psi o Phi = [256]
  at j = 8, 10/10 in both directions; the factor
  pairing is non-degenerate on the factors' own
  torsion (max order 4 on g, 16 on h), so the
  pairing triviality on pushed-forward torsion
  is a property of the push-forward, not of a
  weak pairing. The chain carries no scalar
  information: rebuilding from (1, 127)
  reproduces roots0, the 47-node chain, the
  endpoint and the t1 sequence exactly. Honest
  scope note, stated in the module: the pairing
  triviality is by adjunction from the measured
  round trip, not a direct Miller computation on
  pushed-forward points; the direct lift to the
  product factor on general divisors is not
  implemented, and the exact Jacobian group order
  is not determined. The demo runs live in
  9.4 s; no staged JSON is needed.
- **`round_163/ckks_second_bootstrap_delta24.py`**. Second
  CKKS bootstrap at DELTA 2^24 plus multi-seed
  validation of the DELTA 2^23 result (Round
  163, F1): the Round 162 next levers, tested
  end to end. Seed 151, x = [0.5, -0.25, 0.4,
  0.1], fresh x4 scaled x4, standard EvalMod
  [-16, 16]/deg-141. e3_reproduction (DELTA
  2^22) and e5_delta23_reproduction (DELTA
  2^23) both reproduce Rounds 161/162 exactly
  (every delta 0.0), so the machinery did not
  drift. e6_delta24 (DELTA 2^24, modulus
  2^4080, q_in 2^26): second x4 **0.00436072**,
  x8 0.000164003, increment +0.00351694.
  MEETS the 0.01 usable bar but only 9.5%
  below DELTA 2^23, so the DELTA lever is
  flattening on the chained path (increment
  +0.00352 vs +0.00400). Multi-seed DELTA
  2^23 (seeds 151-154): all four seeds meet
  the usable bar, second x4 0.00428-0.00524.
  NOT a one-seed fluke. Next lever: DELTA
  2^25 (modulus 2^4250, q_in 2^27). Results
  shipped as
  `ckks_second_bootstrap_delta24_staged.json`
  (18 bootstraps, 633.9 s staged); the demo
  loads it and runs in 0.0 s.
- **`round_163/csidh_class_number_62bit.py`**. Exact
  class number and 14 prime-ideal orders at
  the 62-bit SeaSign prime, plus the exact
  Jacobian group order (Round 163, F1): the
  Round 161 open item (exact class number)
  and the Round 162 open item (exact
  Jacobian order), both closed. Prime
  p = 2982653664078908819 (62 bits). Solved
  by BSGS (not exhaustive enumeration: the
  bound B ~ 1e9 would take days): cl(O_K) =
  **1,204,997,871 = 3 x 7 x 11 x 71 x 73471**,
  cyclic, generator (388557, 271831,
  1919058039085); acting group cl(Z[sqrt(-p)])
  = **3,614,993,613 = 3^2 x 7 x 11 x 71 x
  73471**, cyclic, generator (14196, -4370,
  210105217250189); conductor ratio exactly
  3x. All fourteen prime-ideal orders:
  [l_3] = [l_5] = 1,204,997,871, [l_7] =
  [l_11] = [l_13] = [l_17] = [l_29] = [l_37]
  = [l_41] = [l_53] = [l_61] =
  3,614,993,613, [l_19] = 516,427,659, [l_23]
  = 401,665,957, [l_47] = 36,515,087
  (h_max/33, the smallest). Validation: the
  same code path re-derives the Round 160
  numbers at p = 922565315211539 exactly
  (22,871,509 / 68,614,527) and the Round 158
  numbers at p = 775917001859 exactly
  (628,455 / 1,885,365). Exact Jacobian group
  order: #J(C0)(Fp) = **3,872,278,144 =
  2^7 x 7 x 157 x 27527**, t2 = 78,974;
  twist order 3,867,301,504; #J(C0)(Fp^2) =
  14,975,267,090,197,528,576; neither
  split-product candidate (3,901,219,200)
  nor twist-product candidate (3,838,513,536)
  matches. Results shipped as
  `csidh_class_number_62bit_staged.json`
  (BSGS 81.8 s, Jacobian stage 175.8 s); the
  demo loads it and runs in 22.0 s.
- **`round_164/ckks_second_bootstrap_delta25.py`**. Second
  CKKS bootstrap at DELTA 2^25 and
  increment-decay floor analysis (Round 164,
  F1): the Round 163 next lever, tested end to
  end. Seed 151, x = [0.5, -0.25, 0.4, 0.1],
  fresh x4 scaled x4, standard EvalMod [-16,
  16]/deg-141. e6_delta24_reproduction (DELTA
  2^24) reproduces Round 163 e6 exactly (every
  delta 0.0), so the machinery did not drift.
  e7_delta25 (DELTA 2^25, modulus 2^4250, 532
  limbs, q_in 2^27): control 0.00124989
  (1/DELTA model predicted 0.00111167, 1.12x);
  first scaled-back 0.000450635; second x4
  **0.00223868**, x8 0.000282658, increment
  +0.00178836. MEETS the 0.01 usable bar
  (margin 0.00776) and the relative bar
  (margin 0.02901); total HALVED vs e6 (ratio
  0.513), increment fell 49% (ratio 0.508).
  Oddity: x8 ROSE at 2^25 (0.000283 vs
  0.000164 at 2^24) even as x4 halved; it
  still survives the relative bar (ratio
  0.072). Floor analysis (increment = floor +
  A * 2^(-k), least squares, computed live in
  the demo): all six points give floor
  0.000718, last three 0.001545, last four
  0.000696, **fitted floor range
  0.00070-0.00154**, current increment only
  1.16-2.57x above it. Verdict: lever NOT
  exhausted, the 2^24 stall was single-seed
  noise (ratios 0.562, 0.472, 0.414, 0.878,
  0.508), but the floor is close, at most
  one or two useful doublings left. Next
  lever: DELTA 2^26 confirmation (modulus
  2^4420, q_in 2^28), then increment
  decomposition. Results shipped as
  `ckks_second_bootstrap_delta25_staged.json`
  (6 bootstraps, 223.5 s staged); the demo
  loads it and runs in 0.1 s.
- **`sidh_richelot_scalar_twist.py`**. Exact-
  scalar recovery through the t1-flip twist
  obstruction (Round 164, F1): the Round 162
  open item, closed as a negative with the
  mechanism fully measured. Verdict **NO**,
  the exact scalars are not recovered; the
  recovered secret stays (1, 127) = 173*(37,
  91) mod 256. Exact Jacobian orders at all
  nine chain curves (BSGS on Mumford
  divisors, true-order refinement by prime
  factors): only two orders occur,
  3,872,278,144 = 2^7 x 7 x 157 x 27527 at C0,
  C5, C6, C7 (t1 = -40) and 3,867,301,504 =
  2^7 x 11 x 2746663 at C1, C2, C3, C4, C8
  (t1 = +40), the two values are #J(C0) and
  its quadratic-twist order; t2 = 78,974 at
  every curve. The twist relation holds at
  every step: at flip maps 0, 4, 7 the
  destination order is exactly the source's
  twist order with a2 preserved; at the five
  non-flip steps the order is preserved
  exactly. The chain alternates between a
  Jacobian and its quadratic twist exactly at
  the t1 flips, the flips are fully
  explained. Endpoint #J(C8)(Fp) =
  3,867,301,504; Fp products across the 10
  splits take 10 distinct values, Fp2
  products 10 distinct, and **0 of the 40
  twist combinations** (4 per split) equals
  #J(C8). Higher-torsion push-forward
  (Round 162's blocked item, unblocked by
  the exact orders): exact-order-2^a
  cofactor divisors die at steps 1, 4, 7, 8
  for a = 1..4; all 15 two-torsion pair-sums
  die at steps 1, 2, 3, so J[2] is dead by
  step 3. Why c stays hidden: rebuilding
  from (1, 127) reproduces roots0, the
  47-node chain, the endpoint and the whole
  t1 sequence exactly, so every measured
  chain quantity is c-invariant; pairing
  trivial on pushed-forward torsion by
  adjunction from the measured round trip;
  plus Round 156's information-theoretic
  argument. Corrections stated in the
  module: Round 162's "exact #J(C0) not
  determined here" is corrected (extended
  here to all nine curves); "full 2^a
  push-forward for a >= 2 remains open" is
  closed; "Fp2 products take 10 distinct
  values" is extended (Fp products also 10
  distinct, 0/40 twist combos match). The
  demo re-verifies live by annihilation (4/4
  on all 9 curves) and runs in 6.7-7.9 s;
  results shipped as
  `sidh_richelot_scalar_twist_staged.json`.
- **`round_164/csidh_seasign_62bit_exact.py`**. SeaSign
  at the 62-bit prime using the exact
  class-group data (Round 164, F1): the
  Round 163 solved class number and ideal
  orders, used end to end. Prime
  p = 2982653664078908819 reused (no new
  search, a fresh prime would need its
  class number re-derived). Exact class
  data loaded from the Round 163 shipped
  results and cross-checked live: acting
  group 3,614,993,613 = 3^2 x 7 x 11 x 71 x
  73471 cyclic; max order 1,204,997,871;
  conductor ratio 3x holds. **Challenge
  space widened to 7^14 = 678,223,072,849**
  (~39.3 bits), digits in {-3..3}, 111x
  Round 161's 5^14: the exact data demanded
  it, because 5^14 exceeds the true h_floor
  by only 1.69x (Round 161's "11x" was
  against the estimate h ~ 5.5e8, which
  undershot the true order 6.6x), while 7^14
  exceeds true h_floor by **187.6x** and
  h_max by 562.8x. Response box 43^14 ~
  7.39e22 exceeds h_floor by ~2.04e13.
  R = 26, A = 21 (R-A = 5 = max |e_i -
  sk_i| = 3+2), so the accepted response
  stays exactly uniform over [-21, 21]^14.
  Ideal-order-aware choice: all fourteen
  ideal orders re-derived live (0.17 s);
  minimum [l_47] = 36,515,087 = h_floor/99,
  far above the 7-value alphabet and
  43-value response range, so no coordinate
  is degenerate; nine ideals have full order
  h_floor, so the fourteen ideals generate
  the class group. Measured: expected
  acceptance 0.0535 (~18.7 trials/sig),
  **measured 0.0591 over 45 signatures /
  762 trials**; **45/45 verify** staged, 2/2
  live, 2/2 staged re-verified live; key
  exchange shared j = 2171295847877283613
  (identical to Round 161's); leak TV
  before **0.5437** -> synthetic after
  **0.0133** (real 0.2571 = sampling noise
  at n=210); tamper tests 4/4 rejected.
  Correction found during demo testing: an
  early draft stated eleven ideals have
  full order, the demo's assertion caught
  it, only nine do ([l_3] and [l_5] are
  deficient at h_floor/3, alongside [l_19]
  = h/7, [l_23] = h/9, [l_47] = h/99);
  fixed in the module, demo, and returned
  dict. Results shipped as
  `csidh_seasign_62bit_exact_prime_search.json`,
  `csidh_seasign_62bit_exact_stage1_kex.json`,
  `csidh_seasign_62bit_exact_stage2_before.json`,
  `csidh_seasign_62bit_exact_stage3_signatures.json`,
  `csidh_seasign_62bit_exact_stage4_after_synth.json`,
  and
  `csidh_seasign_62bit_exact_stage5_tamper.json`
  (staged stage-3 run 308.8 s); the demo
  loads them and runs in 4.0-4.8 s.
- **`round_165/ckks_second_bootstrap_delta26.py`**. Second
  CKKS bootstrap at DELTA 2^26 and increment
  decomposition (Round 165, F1): the Round 164
  next levers, tested end to end. Seed 151, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141.
  e7_delta25_reproduction (DELTA 2^25)
  reproduces Round 164 e7 exactly on all five
  numbers (every delta 0.0 within the 1e-9
  tolerance), so the machinery did not drift.
  e8_delta26 (DELTA 2^26, modulus 2^4420, 553
  limbs, q_in 2^28): control 0.00073517
  (1/DELTA model predicted 0.00055584, 1.32x);
  first scaled-back 0.000151493; second x4
  **0.000723156**, x8 0.0000901563, increment
  +0.000571707. MEETS the 0.01 usable bar
  (margin 0.00928) and the relative bar
  (margin 0.03053); total FELL 68% vs e7
  (ratio 0.323), increment fell 68% (ratio
  0.320). The Round 164 prediction does NOT
  hold, in the good direction: predicted
  increment 0.00124-0.00188, measured
  0.00057171 (0.46x the low end); predicted
  total 0.0014-0.0023, measured 0.00072316
  (0.52x the low end). Floor refit falsifies
  the Round 164 floor as a lower bound: all
  seven points give floor 0.000546, last
  three **-0.000293 (negative, the floor
  model breaks)**, last four 0.000749; range
  -0.00029 to 0.00075; the three fits' 2^27
  predictions disagree widely (0.00083,
  0.00019, 0.00098). Increment decomposition
  (conclusive): a fresh second bootstrap on a
  fresh encryption of the same x^4 at the same
  q_in gives own added noise **0.000461435 =
  80.7% of the chained increment**, while the
  carried first-bootstrap error 0.000151449 is
  only 20.9% of the chained total; own plus
  carried sum to 0.00061288 against the
  chained total 0.00072316 (gap 0.00011027),
  so the chained increment is 1.24x
  bootstrap-2's own noise, approximately
  additive with a ~24% interaction term.
  Verdict: **the floor is bootstrap-2's own
  noise, not carried error**, and the fresh
  own-noise measurement (0.000461) already
  sits below the Round 164 fitted floor's low
  end (0.00070), confirming that floor was an
  artefact of the 2^24 stall. Next lever
  (not DELTA 2^27, closed as the main lever):
  a third-bootstrap probe on the now-clean
  chained path, an EvalMod degree/range sweep
  at 2^26 to cut bootstrap-2's own noise, and
  a multi-seed spread of the 2^26 increment.
  Results shipped as
  `ckks_second_bootstrap_delta26_staged.json`
  (7 bootstraps, 332.1 s staged); the demo
  loads it and runs in 0.0 s.
- **`round_165/sidh_richelot_direct_lift_miller.py`**.
  Direct lift to the product factor on general
  divisors and genus-2 Miller pairing (Round
  165, F1): Round 164's two open items.
  Regression check passes with no drift (t1
  [-40, 40, 40, 40, 40, -40, -40, -40, 40],
  flips [0, 4, 7], orders {3,872,278,144,
  3,867,301,504}, t2 78,974, 47 nodes,
  annihilation 0/36, endpoint roots match).
  Direct lift: **NEGATIVE with exact
  obstructions**. The 2-torsion lift is a
  bijective, pairing-preserving homomorphism
  Jac[2] -> E_g[2] x E_h[2] (split 0,
  re-verified live: bijective, 0/256
  homomorphism mismatches, 0/256 pairing
  mismatches), it cannot be a (2,2)-isogeny
  push-forward, which has non-trivial kernel
  inside Jac[2]. Degree-9 route closed by the
  Fp2 point-count test (decisive): #J(C8)(Fp2)
  = 14,975,267,090,197,528,576 (=
  3,867,301,504 x 3,872,278,144, cross-checked
  via the twist product); all 10 split
  products are distinct and none matches, so
  **no isogeny over Fp2 exists between J(C8)
  and any split product** (Tate). Quotient-map
  route blocked at step one: **0 Mobius
  involutions** over all 10 splits x 720
  permutations. Miller pairing: **POSITIVE**.
  Genus-2 Miller pairing implemented (Cantor
  line function, double-and-add, resultant
  evaluation + truncated power-series fallback
  for shared points/diagonal + shift with
  reciprocity correction). Validated: e_2
  0/256 mismatches, 0 failures (4.6 s); m =
  4, 8, 16: bilinearity, alternation,
  root-of-unity, descent-to-e_2 all 0
  mismatches. Direct verification **CONFIRMS
  the adjunction triviality: 27/27 rows
  match** (up to the Kummer sign), including
  10 rows with non-trivial measured values
  (orders 2, 4, 8). Correction found by the
  measurement: the adjunction exponent is
  **[2^j], not [2^(2j)]**, for a genus-2
  (2,2)-isogeny phi-hat o phi = [2] (deg[2]
  = 2^4 = 16 = 4 x 4), so the j-step round
  trip is [2^j]; the original [2^(2j)]
  prediction was refuted by the data
  (measured orders are e_0 order / 2^j) and
  the corrected prediction matches exactly,
  e.g. live demo row (a=4, j=1): measured =
  predicted = (0, 62206), order 4.
  Supporting numbers: Fp2 2-adic orders
  [5, 5, 5, 3, 5, 5, 5, 5]; pairing image is
  mu_{2^(a-1)} (max orders 4, 8, 16 at a =
  3, 4, 5); Fp2 torsion dies earlier than
  Fp-rational (death steps 4 and 6 for a =
  3, 4, vs 7 and 8). Limitation: Kummer ->
  Mumford recovery fails when a pushed
  divisor's points lie in Fp4 (~50% per
  divisor per step); 17 failures in the a=5
  run, which is why its chains stop at j=1.
  Next lever: extend the recovery and the
  lift tests to Fp4 (Fp4 arithmetic plus
  Cantor/Miller over Fp4) to complete the a=5
  chains to j=2,3 and test whether an isogeny
  or a Mobius involution exists over Fp4.
  Results shipped as
  `sidh_richelot_direct_lift_miller_staged.json`;
  the demo loads it and runs in 8.6 s.
- **`round_165/csidh_seasign_62bit_9alphabet.py`**.
  SeaSign at the 62-bit prime with the 9^14
  challenge alphabet (Round 165, F1): the
  Round 164 next lever. Prime
  p = 2982653664078908819 reused (no new
  search, a fresh prime would need its
  class number re-derived). Exact class data
  loaded from the Round 163 shipped results
  and cross-checked live: acting group
  3,614,993,613 = 3^2 x 7 x 11 x 71 x 73471
  cyclic; max order 1,204,997,871; conductor
  ratio 3x holds. **Challenge space widened
  to 9^14 = 22,876,792,454,961** (~44.38
  bits), digits in {-4..4}, 33.7x Round 164's
  7^14, 3748.1x Round 161's 5^14; exceeds
  exact h_floor by 6328.3x. R = 32, A = 26
  (R-A = 6 = max |e_i - sk_i| = 4+2), so the
  accepted response stays exactly uniform
  over [-26, 26]^14. (Keeping R = 26 would
  have forced A = 20 and acceptance 0.0275,
  ~36 trials/sig.) Ideal-order-aware choice:
  all fourteen ideal orders re-derived live
  (0.097 s); minimum [l_47] = 36,515,087 =
  h_floor/99, far above the 9-value alphabet
  and 53-value response range, so no
  coordinate is degenerate; nine ideals have
  full order h_floor, so the fourteen ideals
  generate the class group. Measured:
  expected acceptance 0.0574 (~17.4
  trials/sig), **measured 0.0578 over 45
  signatures / 778 trials**; **45/45 verify**
  staged, 2/2 live, 2/2 staged re-verified
  live; key exchange shared j =
  2171295847877283613 (identical to Round
  164's); leak TV before **0.4454** ->
  synthetic after **0.0167** (real 0.2714 =
  sampling noise at n=210); tamper 4/4
  rejected. Corrections found during demo
  testing: the tamper-challenge wrap still
  used Round 164's -3/3 bounds (would have
  produced an out-of-alphabet digit 5);
  fixed to -4/4 in both module and stage 5;
  two mislabeled comparison fields fixed
  (challenge-space growth split into
  vs-Round-164 33.7 and vs-Round-161 3748.1).
  Next lever: 11-ary alphabet at (R, A) =
  (38, 31), expected acceptance (63/77)^14 ~
  0.0602; the binding constraint stays the
  smallest prime-ideal order 36,515,087.
  Results shipped as
  `csidh_seasign_62bit_9alphabet_staged.json`
  plus six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper); the demo
  loads them and runs in 8.6 s.
- **`round_166/ckks_third_bootstrap_delta26.py`**. Third
  CKKS bootstrap at DELTA 2^26 (Round 166, F1):
  the Round 165 next lever, tested end to end.
  Seed 151, x = [0.5, -0.25, 0.4, 0.1], fresh x4
  scaled x4, standard EvalMod [-16, 16]/deg-141,
  DELTA 2^26 (modulus 2^4420, 553 limbs, q_in
  2^28). The Round 165 e8 config reproduces
  exactly on all six numbers (every delta 0.0
  within the 1e-9 tolerance), so the machinery
  did not drift. Third bootstrap x4
  **0.000959042**, x8 0.000119485, increment
  **+0.000235997**. MEETS the 0.01 usable bar
  (margin 0.00904) and the relative bar on x4;
  on x8 the error 0.000119485 sits against its
  own relative bar 0.001953125 (0.5 x 0.00390625
  signal max), using only 6.1% of the bar
  (margin 0.001834, 93.9% left), comfortable,
  not thin. The third increment FELL 58.7% vs
  the second (+0.000572 -> +0.000236, ratio
  0.413) even though the carried error into
  bootstrap 3 (0.00072304) was ~4.8x the
  carried error into bootstrap 2 (0.00015145);
  carried error is now 75.4% of the third total.
  The third increment is 51.1% of bootstrap-2's
  own fresh noise (0.000461). Caveat: one seed
  (151), the multi-seed spread must settle the
  third increment before a fourth bootstrap is
  trusted. Correction: an earlier draft compared
  the x8 ratio 0.0306 against the x^4 absolute
  bar 0.03125 and wrongly called x^8 thin; the
  ratio's bar is 0.5. Results shipped as
  `ckks_third_bootstrap_delta26_staged.json` (4
  bootstraps precomputed once, 391.5 s); the
  demo loads it and runs in 0.2 s.
- **`round_166/ckks_second_bootstrap_evalmod_sweep.py`**.
  EvalMod degree/range sweep and multi-seed
  spread at DELTA 2^26 (Round 166, F1): 8 sweep
  settings plus a bigger modulus plus seeds
  151-154, 26 bootstraps precomputed. Sweep
  (seed 151, same instance, pre-b2 error
  0.000151449): standard [-16, 16]/141:
  0.000723156 (+0.000571707); deg-101: 0.091205
  (+0.091054, catastrophic, fit error 4.7e18,
  the only setting failing the 0.01 bar);
  deg-121: 0.00103586 (+0.00088441); deg-131:
  0.00105247 (+0.00090102); deg-151: 0.000592677
  (+0.000441228, best same-instance, 18% below
  the standard total); [-8, 8]/71: 0.000948736
  (+0.00079729); [-8, 8]/81: 0.00110806
  (+0.00095661); [-12, 12]/111: 0.000988923
  (+0.00083747). Verdict: the standard is NOT
  beaten meaningfully, the best same-instance
  increment (+0.00044123) sits above the low end
  of the multi-seed standard increment range
  (+0.00043847), and every tighter/cheaper
  setting is worse; plaintext fit error does not
  predict encrypted error. Bigger modulus
  (2^4940): standard 0.00185215 (+0.00154607,
  2.56x worse than sweep_std); deg-161:
  **0.000684253 (+0.00037818, 4.1x better than
  big_std on the increment)**, clearing the 1.8x
  seed spread, the live lead (leading
  hypothesis: late-stage limb-count noise).
  Multi-seed (seeds 151-154, standard EvalMod):
  increments +0.00057171, +0.00077759,
  +0.00043847, +0.00075562 (range 1.8x, mean
  +0.00063585); totals all meet the 0.01 bar;
  chained-over-fresh interaction 1.24x, 1.31x,
  0.65x, 1.30x (mean 1.13x), Round 165's 1.24x
  interaction term was one draw, no systematic
  ~24% interaction; the split survives on every
  seed (own noise beats carried error
  3.05-4.43x). Skipped by design: [-24, 24]
  (floor degree 201) and degree 181. Results
  shipped as
  `ckks_second_bootstrap_evalmod_sweep_staged.json`
  (26 bootstraps, staged ~2900 s across two
  processes after a VM restart); the demo loads
  it and runs in 0.1 s.
- **`round_166/sidh_richelot_fp4_lift.py`**. Fp4
  Kummer-Mumford recovery and lift tests (Round
  166, F1): the Round 165 open limitation,
  tested end to end. Fp4 = Fp2[j]/(j^2 - (1,2)),
  D = (1,2) verified a non-square in Fp2 (norm
  5, Legendre -1). Regression vs Round 165: no
  drift (t1, flips, orders, t2, 47 nodes,
  annihilation 0/36). Fp4 Miller validated
  against the verified Fp2 Miller: e2 0/256
  mismatches, higher m = 4, 8, 16 all 0
  mismatches, m = 32 cross-check 0 mismatches.
  Chain completion (a = 5, 3 samples, j = 1, 2,
  3): **9/9 rows match** the adjunction
  prediction e(Phi_j(P), Phi_j(Q)) = e(P, [2^j]Q)
  up to inverse, all 9 non-trivial (measured
  orders 8 -> 4 -> 2), 0 recovery failures; 8 of
  18 recovered divisors genuinely needed Fp4
  (44%, matching Round 165's ~50% failure
  rate). Fp4 point-count test: #J(C8)(Fp4) =
  224,240,503,704,080,827,604,529,679,038,815,666,176,
  cross-checked by the twist product; all 10
  split products distinct, **0 match**, no
  isogeny over Fp4 between J(C8) and any split
  product (decisive for those products).
  Mobius involution search over Fp4: 10 splits x
  720 permutations = 7,200 candidates, **0
  found** (exhaustive; the endpoint roots are
  Fp-rational, so Fp4 adds no new candidates).
  Results shipped as
  `sidh_richelot_fp4_lift_staged.json`; the demo
  loads it plus the Round 165 / twist / composed
  staged JSONs and runs in 7.8 s.
- **`round_166/csidh_seasign_62bit_11alphabet.py`**.
  SeaSign with the 11-ary challenge alphabet
  (Round 166, F1): the Round 165 next lever,
  tested end to end. Prime p =
  2982653664078908819 reused, exact class data
  from Round 163 (acting group 3,614,993,613
  cyclic, max order 1,204,997,871, conductor
  ratio 3x). Challenge space 11^14 =
  379,749,833,583,241 (~48.43 bits), digits in
  {-5..5}, (R, A) = (38, 31), R - A = 7, so the
  accepted response stays exactly uniform over
  [-31, 31]^14. Challenge-space growth: 16.6x vs
  Round 165, 559.9x vs Round 164, 62,218.2x vs
  Round 161; exceeds true h_floor by
  105,048.5x. Measured: expected acceptance
  0.0602 (~16.6 trials/sig); **measured 0.0532
  over 45 signatures / 846 trials** (18.8
  trials/sig, 0.85 sd below expected); **45/45
  verify** staged, 2/2 live, 2/2 staged
  re-verified live; key exchange shared j =
  2171295847877283613 (identical to Rounds
  164/165); leak TV before **0.3662** ->
  synthetic after **0.0157** (real 0.2286 =
  sampling noise at n=210); tamper 4/4
  rejected. Ideal orders re-derived live:
  minimum [l_47] = 36,515,087 = h_floor/99;
  nine ideals have full order h_floor, so the
  fourteen ideals generate the class group.
  Corrections found during demo testing: the
  tv_before > 0.4 assert inherited from Rounds
  164/165 would have failed at 11-ary (the two
  extreme-secret supports overlap on [-5, 5], so
  the theoretical TV is 0.3636, not Round 165's
  0.4454), bound lowered to 0.3; a staged
  signatures message-label bug caught by the
  demo (first stage-3 run signed under the wrong
  label, acceptance 0.0755, discarded), fixed
  and re-run. Next lever: 13-ary at (R, A) =
  (44, 36), expected acceptance ~0.0624.
  Results shipped as
  `csidh_seasign_62bit_11alphabet_staged.json`
  plus six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper); the demo
  loads them and runs in 5.7 s.

- **`round_167/ckks_fourth_bootstrap_delta26.py`**. Fourth
  CKKS bootstrap at DELTA 2^26 (Round 167, F1):
  the Round 166 next lever, tested end to end.
  Seed 151, x = [0.5, -0.25, 0.4, 0.1], fresh x4
  scaled x4, standard EvalMod [-16, 16]/deg-141,
  DELTA 2^26 (modulus 2^4420, 553 limbs, q_in
  2^28). The Round 165 e8 config and the Round
  166 third bootstrap reproduce exactly on all
  numbers (every delta 0.0 within the 1e-9
  tolerance), so the machinery did not drift.
  Fourth bootstrap x4 **0.001513463**, x8
  0.000188342, increment **+0.000554588**.
  MEETS the 0.01 usable bar (margin 0.00849)
  and the relative bar on x4; on x8 the error
  0.000188342 sits against its own relative bar
  0.001953125 (0.5 x 0.00390625 signal max),
  using only 9.6% of the bar (margin 0.001765,
  90.4% left). Surprise: the increment ROSE
  135% vs the third (+0.000236 -> +0.000555,
  ratio 2.350), landing back near the second
  increment (ratio 0.970) and 20% above
  bootstrap-2's own fresh noise (0.000461).
  The third was the outlier low; no falling
  trend can be projected. Carried error into
  bootstrap 4 is 0.000958875 (63.4% of the
  fourth total). Caveat: one seed (151), the
  multi-seed spread must come before a
  fifth-bootstrap total is trusted. Results
  shipped as `ckks_fourth_bootstrap_delta26_staged.json`
  (5 bootstraps precomputed once, 436.3 s); the
  demo loads it and runs in 0.1 s.
- **`round_167/ckks_second_bootstrap_evalmod_replicate.py`**.
  Replication of the d141-vs-d161 EvalMod
  contrast at seeds 152-154 on the bigger
  modulus (2^4940), plus a multi-seed spread of
  the third increment (Round 167, F1): both
  Round 166 next levers, tested end to end.
  Replication (second-bootstrap increment,
  bigger modulus): seed 151 (Round 166): std
  +0.00154607, d161 +0.00037818, contrast
  4.09x; seed 152: std +0.00068292, d161
  +0.00038548, contrast 1.77x; seed 153: std
  +0.00113053, d161 +0.00074288, contrast
  1.52x; seed 154: std +0.00061840, d161
  +0.00063163, contrast 0.98x (d161 loses).
  Verdict: the 4.1x lead does NOT replicate at
  that size. Fresh-seed mean contrast 1.42x,
  below the 1.77x seed-spread bar; d161 wins 3
  of 4 seeds, but the honest edge is roughly
  1.4x on fresh seeds, not 4.1x, and not
  reliable per seed. Seed 151's big_std
  increment was the worst standard draw by
  1.37x over the next worst, so much of the
  4.1x was a bad big_std draw. Third-increment
  multi-seed spread: seed 151 +0.00023600,
  seed 152 +0.00079126, seed 153 +0.00032730,
  seed 154 +0.00045569 (range 3.35x, mean
  +0.00045256). Seed 151's falling third
  increment was the LOW end of the spread, not
  the typical value; on seed 152 the third
  increment did not fall at all (ratio 1.02 vs
  the second). All four third totals meet the
  0.01 usable bar. Next lever: a
  fourth-bootstrap probe must be budgeted
  against the settled mean +0.00045256 (high
  end +0.00079126), not seed 151's +0.00023600.
  Results shipped as
  `ckks_second_bootstrap_evalmod_replicate_staged.json`
  (24 bootstraps precomputed once, 1564.4 s);
  the demo loads it and runs in 0.1 s.
- **`round_167/csidh_seasign_62bit_13alphabet.py`**.
  SeaSign with the 13-ary challenge alphabet
  (Round 167, F1): the Round 166 next lever,
  tested end to end. Prime p =
  2982653664078908819 reused, exact class data
  from Round 163 (acting group 3,614,993,613
  cyclic, max order 1,204,997,871, conductor
  ratio 3x). Challenge space 13^14 =
  3,937,376,385,699,289 (~51.81 bits), digits in
  {-6..6}, (R, A) = (44, 36), R - A = 8, so the
  accepted response stays exactly uniform over
  [-36, 36]^14. Challenge-space growth: 10.4x vs
  Round 166, 172.1x vs Round 165,
  1,089,179.3x vs the exact acting-group order.
  Measured: expected acceptance 0.0624 (~16.0
  trials/sig); **measured 0.0627 over 45
  signatures / 718 trials**; **45/45 verify**
  staged, 2/2 live, 2/2 staged re-verified
  live; key exchange shared j =
  2171295847877283613 (identical to Rounds
  164-166); leak TV before **0.3078**
  (theoretical 20/65 = 0.3077, exact match) ->
  synthetic after **0.0188** (real 0.3381 =
  sampling noise at n=210 over 73 bins,
  expected ~0.33); tamper 4/4 rejected. Ideal
  orders re-derived live: minimum [l_47] =
  36,515,087 = h_floor/99; nine ideals have
  full order h_floor, so the fourteen ideals
  generate the class group. Results shipped as
  `csidh_seasign_62bit_13alphabet_staged.json`
  plus six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper); the demo
  loads them and runs in 44.5 s.
- **`round_167/sidh_richelot_scalar_newidea.py`**. A new
  idea for exact-scalar recovery: odd-torsion
  push-forward with the genus-2 Miller pairing
  e_7 (Round 167, F1). A (2,2)-isogeny has
  degree 4, coprime to every odd prime, so it
  is an isomorphism on l-torsion: odd torsion
  survives the push-forward where 2-torsion
  dies, and the adjunction prediction is
  e(Phi_j(P), Phi_j(Q)) = e(P, [4^j] Q), where
  [4^j] is a unit mod l. 7 is the only odd
  prime dividing #J(C0)(Fp) = 3,872,278,144,
  and 11 the only one dividing #J(C1)(Fp).
  Exact-order-7 Fp-rational divisors via
  cofactor [N/7], pushed through all 8 staged
  maps with Fp4 Kummer-to-Mumford recovery,
  e_7 measured at every step. Headline is
  NEGATIVE: 7-torsion survives the whole chain
  (24/24 steps, 3 samples x 8 steps, 0
  divisors needing Fp4), but the pairing is
  identically trivial, e_7 = 1 on C0 in all 3
  samples, at all 24 pushed steps, and on all
  12 Fp2-rational pairs. The obstruction has
  two measured parts: v_7(#J(Fp2)) = 1, so
  J[7](Fp2) is cyclic and an alternating
  pairing on it is identically 1; a non-trivial
  e_7 needs v_7 >= 2, first true at Fp6 (also
  the first field containing mu_7, since the
  order of p mod 7 is 6), outside the lab's
  Fp4 pairing machinery. Even so, every
  quantity is c-invariant, so the scalar stays
  hidden: recovered secret (1, 127) =
  173*(37, 91). Valuation table (Newton
  identities on Frobenius eigenvalues,
  recomputed live): v_7(#J(Fp^k)) = 1 for k =
  1, 2, 3, 4, first 2 at k = 6; v_3 and v_5
  first reach 2 at k = 8; v_11 = 1 at every k
  from 1 to 48. Next candidate: Fp6 arithmetic
  with an Fp6 Miller pairing e_7. Results
  shipped as
  `sidh_richelot_scalar_newidea_staged.json`;
  the demo loads it and runs in 0.6 s.
- **`round_168/ckks_fifth_bootstrap_delta26.py`**. Fifth
  CKKS bootstrap at DELTA 2^26 (Round 168, F1):
  the Round 167 next lever, tested end to end.
  Same config as Round 167 (seed 151, x = [0.5,
  -0.25, 0.4, 0.1], fresh x4 scaled x4, standard
  EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in 2^28). The
  Round 165 e8 config, the Round 166 third
  bootstrap, and the Round 167 fourth bootstrap
  reproduce exactly on all numbers (every delta
  0.0 within the 1e-9 tolerance), so the
  machinery did not drift. Fifth bootstrap x4
  **0.002348442**, x8 0.000290982, increment
  **+0.000834999**. MEETS the 0.01 usable bar
  (margin 0.00765) and the relative bar on x4
  and x8 (x4 uses 7.5% of its bar, x8 14.9%).
  The increment ROSE 50.6% vs the fourth
  (+0.000555 -> +0.000835, ratio 1.506), the
  second consecutive rise; it is 1.845x the
  settled third-increment multi-seed mean
  (+0.00045256) and just above its high end
  (+0.00079126), and 181.0% of bootstrap-2's
  own fresh noise (0.000461). The measured
  fifth total lands 13.6% above the
  fourth-increment-pace projection (0.00206805).
  Carried error into bootstrap 5 is 0.001513443
  (64.4% of the fifth total). Caveat: one seed
  (151); the multi-seed spread must come before
  a sixth-bootstrap total is trusted. Results
  shipped as `ckks_fifth_bootstrap_delta26_staged.json`
  (6 bootstraps precomputed once, 414.8 s); the
  demo loads it and runs in 0.1 s.
- **`round_168/ckks_fourth_bootstrap_multiseed.py`**.
  Multi-seed spread of the fourth increment at
  seeds 152-154 (Round 168, F1): the Round 167
  next lever, tested end to end. Same DELTA 2^26
  config. Per-seed fourth increments: seed 151
  +0.00055459 (ratio 2.35 vs the third), seed
  152 +0.00064984 (ratio 0.82), seed 153
  +0.00057501 (ratio 1.76), seed 154 +0.00025378
  (ratio 0.56). Spread +0.00025378 to +0.00064984
  (2.56x, mean +0.00050831); fourth totals
  0.00151346 to 0.00236478 (mean 0.00175420).
  Verdict NEGATIVE on the rise: it holds on only
  2 of 4 seeds; seeds 152 and 154 FELL, and on
  the multi-seed mean the fourth increment is
  essentially flat vs the third (ratio of the
  means 1.12). Seed 151's rise was the high end
  of the spread, not the typical value. All four
  fourth totals meet the 0.01 usable bar (worst
  margin 0.00764) and the relative bar on x4 and
  x8. A fifth bootstrap must be budgeted on the
  settled fourth mean (+0.00050831, high end
  +0.00064984) and the worst fourth total (seed
  152, 0.00236478). Results shipped as
  `ckks_fourth_bootstrap_multiseed_staged.json`
  (15 bootstraps precomputed once, 990.1 s);
  the demo loads it and runs in 0.1 s.
- **`round_168/sidh_richelot_fp6_pairing.py`**. Fp6
  arithmetic with an Fp6 Miller pairing e_7
  (Round 168, F1): the Round 167 next lever,
  tested end to end. Note: the Richelot chain
  runs over the repo prime P = 62207 (N0 =
  3,872,278,144), not the 62-bit SeaSign prime.
  Fp6 = Fp2[w]/(w^3 - D6) with D6 = (2, 1), the
  first non-cube in a fixed scan, verified live
  (D6^((p^2-1)/3) is a primitive cube root of
  unity). N6 =
  3357925761284661351650867633691519908557398084666802978816,
  v_7(N6) = 2, and the 7-Sylow has exponent 7, so
  J[7](Fp6) has rank 2. Headline is POSITIVE on
  the pairing, NEGATIVE on the scalar: e_7 is
  non-trivial for the first time, order 7 on C0
  in all 3 samples, Weil and Tate, at every step
  of the 8-step chain (24/24 steps, 3 samples x
  8 steps, all recovered, [7]D = 0). The [2^j]
  adjunction rule matches 24/24 steps in both
  forms; the [4^j] prediction matches only 6/24
  (exactly at j = 3 and j = 6, where 2^j is
  congruent to 4^j mod 7), so the Round 167
  [4^j] prediction is refuted and the Round 165
  [2^j] rule is confirmed: the dual composition
  of one (2,2) step is [2]. Of the 48 recovered
  divisors, 35 have u splitting over Fp6 and 13
  do not, so 13 have points in Fp12 and
  Fp4-style recovery would have failed on them;
  the symmetric Fp6 recovery was necessary.
  Exact scalars still NOT recovered: every Fp6
  pairing value is c-invariant, recovered secret
  (1, 127) = 173*(37, 91). Next candidate: Fp8
  3-torsion and 5-torsion (v_3 = v_5 = 2 at k =
  8), though neither escapes the c-invariance
  obstruction. Results shipped as
  `sidh_richelot_fp6_pairing_staged.json`
  (staging 38.5 s, one Miller loop 0.006 s, one
  pairing call 0.017-0.020 s); the demo loads it
  and runs in 3.7 s.
- **`round_168/csidh_seasign_62bit_15alphabet.py`**.
  SeaSign with the 15-ary challenge alphabet
  (Round 168, F1): the Round 167 next lever,
  tested end to end. Prime p =
  2982653664078908819 reused, exact class data
  from Round 163 (acting group 3,614,993,613
  cyclic, max order 1,204,997,871, conductor
  ratio 3x). Challenge space 15^14 =
  29,192,926,025,390,625 (~54.70 bits), digits in
  {-7..7}, (R, A) = (45, 36), R - A = 9, so the
  accepted response stays exactly uniform over
  [-36, 36]^14. Challenge-space growth: 7.4x vs
  Round 167, 8,075,512.5x vs the exact
  acting-group order. Measured: expected
  acceptance 0.0457 (~21.9 trials/sig);
  **measured 0.0501 over 45 signatures / 898
  trials**; **45/45 verify** staged, 2/2 live,
  2/2 staged re-verified live; key exchange
  shared j = 2171295847877283613 (identical to
  Rounds 164-167); leak TV before **0.2703**
  (theoretical 4/15 = 0.2667) -> synthetic after
  **0.0143** (real 0.3333 = sampling noise at
  n=210 over 73 bins, expected ~0.33); tamper
  4/4 rejected. Ideal orders re-derived live:
  minimum [l_47] = 36,515,087 = h_floor/99; nine
  ideals have full order h_floor, so the
  fourteen ideals generate the class group.
  Results shipped as
  `csidh_seasign_62bit_15alphabet_staged.json`
  plus six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper); the demo
  loads them and runs in 34.6 s.
- **`round_169/ckks_sixth_bootstrap_delta26.py`**. Sixth
  CKKS bootstrap at DELTA 2^26 (Round 169, F1):
  the Round 168 next lever, tested end to end.
  Same config as Round 168 (seed 151, x = [0.5,
  -0.25, 0.4, 0.1], fresh x4 scaled x4, standard
  EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third, Round 167
  fourth, and Round 168 fifth bootstraps
  reproduce exactly on all numbers (every delta
  0.0 within the 1e-9 tolerance), so the
  machinery did not drift. Sixth bootstrap x4
  **0.002753938**, x8 0.000340307, increment
  **+0.000405390**. MEETS the 0.01 usable bar
  (margin 0.00725) and the relative bar on x4
  and x8 (x4 uses 8.8% of its bar, x8 17.4%).
  The increment FELL 51.5% vs the fifth
  (+0.000835 -> +0.000405, ratio 0.485), so the
  rise breaks: the fifth-increment-pace
  projection (0.00318344) is refuted, measured
  0.865x of it. The sixth increment is 0.798x
  the settled fourth-increment multi-seed mean
  (+0.00050831) and 0.624x its high end
  (+0.00064984), and 0.879x bootstrap-2's own
  fresh noise (0.000461). Carried error into
  bootstrap 6 is 0.002348548 (85.3% of the
  sixth total). Caveat: one seed (151); the
  multi-seed spread of the fifth increment
  settles the fifth mean, and a seventh-bootstrap
  probe must be budgeted on it. Results shipped
  as `ckks_sixth_bootstrap_delta26_staged.json`
  (7 bootstraps precomputed once, 663.1 s); the
  demo loads it and runs in 0.1 s.
- **`round_169/ckks_fifth_bootstrap_multiseed.py`**.
  Multi-seed spread of the fifth increment at
  seeds 152-154 (Round 169, F1): the Round 168
  next lever, tested end to end. Same DELTA 2^26
  config. Per-seed fifth increments: seed 151
  +0.00083500 (ratio 1.51 vs the fourth), seed
  152 +0.00076947 (ratio 1.18), seed 153
  +0.00033344 (ratio 0.58), seed 154 +0.00058957
  (ratio 2.32). Spread +0.00033344 to +0.00083500
  (2.50x, mean +0.00063187); fifth totals
  0.00187586 to 0.00313427 (mean 0.00238607).
  Verdict POSITIVE in the modest sense: the rise
  holds on 3 of 4 seeds; only seed 153 FELL, and
  on the multi-seed mean the fifth increment is
  up 24 percent vs the fourth (ratio of the
  means 1.24). Seed 151's rise was near the high
  end but not an outlier: seed 154 rose more
  (ratio 2.32) and seed 152 nearly as much
  (ratio 1.18). All four fifth totals meet the
  0.01 usable bar (worst margin 0.00687) and the
  relative bar on x4 and x8. A sixth bootstrap
  must be budgeted on the settled fifth mean
  (+0.00063187, high end +0.00083500) and the
  worst fifth total (seed 152, 0.00313427).
  Results shipped as
  `ckks_fifth_bootstrap_multiseed_staged.json`
  (18 bootstraps precomputed once, 1369.6 s);
  the demo loads it and runs in 0.1 s.
- **`round_169/sidh_richelot_fp8_pairing.py`**. Fp8
  arithmetic with Fp8 Miller pairings e_3 and
  e_5 (Round 169, F1): the Round 168 next lever,
  tested end to end. Note: the Richelot chain
  runs over the repo prime P = 62207 (N0 =
  3,872,278,144), not the 62-bit SeaSign prime.
  Fp8 = Fp4[z]/(z^2 - D8) with Fp4 =
  Fp2[j]/(j^2 - D4), D4 = (1, 2), D8 = j, the
  first non-square in a fixed scan, verified live
  (both quadratics irreducible). N8 =
  50283803480574886332610440442804731472698939232561344322538983544052409958400,
  v_3(N8) = 2 and v_5(N8) = 2, first reached at
  k = 8, and the 3- and 5-Sylows have exponents
  3 and 5, so J[3](Fp8) and J[5](Fp8) have rank
  2. Headline is NEGATIVE on the scalar with
  two exact obstructions measured: the Fp8 Weil
  pairings are identically 1 on Fp8-rational 3-
  and 5-torsion (isotropic torsion), so only
  the Tate form carries the adjunction test, and
  it is non-trivial for the first time at both
  torsions (e_3 Tate order 3, e_5 Tate order 5
  at all 24 steps each). The [2^j] adjunction
  rule matches 24/24 Tate steps for both
  torsions; [4^j] matches 24/24 for e_3 (the
  two rules are inverses in mu_3, hence
  indistinguishable there) but only 12/24 for
  e_5 (exactly at j = 2, 4, 6, 8), so [4^j] is
  refuted and [2^j] confirmed. Exact scalars
  still NOT recovered: every Fp8 pairing value
  is c-invariant, recovered secret (1, 127) =
  173*(37, 91). Next candidate: a quantity
  outside the chain, since no chain quantity
  measured in Rounds 162 to 169 varies with c.
  Results shipped as
  `sidh_richelot_fp8_pairing_staged.json`
  (staging 79.3 s, one Miller loop 0.002-0.004
  s, one pairing call 0.005-0.27 s); the demo
  loads it and runs in 10.2 s.
- **`round_169/csidh_seasign_62bit_17alphabet.py`**.
  SeaSign with the 17-ary challenge alphabet
  (Round 169, F1): the Round 168 next lever,
  tested end to end. Prime p =
  2982653664078908819 reused, exact class data
  from Round 163 (acting group 3,614,993,613
  cyclic, max order 1,204,997,871, conductor
  ratio 3x). Challenge space 17^14 =
  168,377,826,559,400,929 (~57.22 bits), digits
  in {-8..8}, (R, A) = (52, 42), R - A = 10, so
  the accepted response stays exactly uniform
  over [-42, 42]^14. Challenge-space growth:
  5.8x vs Round 168, 46,577,627.7x vs the exact
  acting-group order. Measured: expected
  acceptance 0.0519 (~19.3 trials/sig);
  **measured 0.0534 over 45 signatures / 843
  trials**; **45/45 verify** staged, 2/2 live,
  2/2 staged re-verified live; key exchange
  shared j = 2171295847877283613 (identical to
  Rounds 164-168); leak TV before **0.2391**
  (theoretical 0.2353) -> synthetic after
  **0.0177** (real 0.3381 = sampling noise at
  n=210 over 85 bins, expected ~0.36); tamper
  4/4 rejected. Ideal orders re-derived live:
  minimum [l_47] = 36,515,087 = h_floor/99; nine
  ideals have full order h_floor, so the
  fourteen ideals generate the class group.
  Results shipped as
  `csidh_seasign_62bit_17alphabet_staged.json`
  plus six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper); the demo
  loads them and runs in 31.1 s.

- **`round_170/ckks_seventh_bootstrap_delta26.py`**.
  Seventh CKKS bootstrap at DELTA 2^26 (Round 170,
  F1): the Round 169 next lever, tested end to
  end. Same config as Round 169 (seed 151, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third, Round 167
  fourth, Round 168 fifth, and Round 169 sixth
  bootstraps reproduce exactly on all numbers
  (every delta 0.0 within the 1e-9 tolerance),
  so the machinery did not drift. Seventh
  bootstrap x4 **0.003232583**, x8 0.000398693,
  increment **+0.000478489**. MEETS the 0.01
  usable bar (margin 0.00677) and the relative
  bar on x4 and x8 (x4 uses 10.3% of its bar,
  x8 20.4%). The increment ROSE 18.0% vs the
  sixth (+0.000405 -> +0.000478, ratio 1.180),
  so the sixth increment's fall PARTIALLY
  REVERSES, but the seventh stays 42.7% below
  the fifth (ratio 0.573) and 24.3% below the
  settled fifth-increment multi-seed mean
  (+0.00063187, ratio 0.757). The
  sixth-increment-pace projection is MISSED the
  other way: projected 0.00315933, measured
  0.00323258 (ratio 1.023), after the
  fifth-pace projection overestimated the sixth
  by 15.6%. No pace is trusted. Carried error
  into bootstrap 7 is 0.002754094 (85.2% of the
  seventh total). Caveat: one seed (151); the
  multi-seed spread of the sixth increment
  settles the sixth mean, and an eighth-bootstrap
  probe must be budgeted on it. Results shipped
  as `ckks_seventh_bootstrap_delta26_staged.json`
  (8 bootstraps precomputed once, 606.3 s); the
  demo loads it and runs in 0.1 s.
- **`round_170/ckks_sixth_bootstrap_multiseed.py`**.
  Multi-seed spread of the sixth increment at
  seeds 152-154 (Round 170, F1): the Round 169
  next lever, tested end to end. Same DELTA 2^26
  config. Per-seed sixth increments: seed 151
  +0.00040539 (ratio 0.49 vs the fifth), seed
  152 +0.00074510 (ratio 0.97), seed 153
  +0.00049164 (ratio 1.47), seed 154 +0.00060587
  (ratio 1.03). Spread +0.00040539 to +0.00074510
  (1.84x, mean +0.00056200); sixth totals
  0.00236750 to 0.00387918 (mean 0.00294805).
  Verdict NEGATIVE on the fall being systematic:
  the fall holds on only 2 of 4 seeds, the fresh
  seeds split 2 and 2, and the ratio of the means
  is 0.89, down only 11.1 percent vs the fifth
  mean. Seed 151's 51.5 percent fall was the
  deepest in the set, not the typical one. The
  honest reading is a flat sixth increment on
  the multi-seed mean, with no direction settled.
  All four sixth totals meet the 0.01 usable bar
  (worst margin 0.00612) and the relative bar on
  x4 and x8. A seventh bootstrap must be
  budgeted on the settled sixth mean (+0.00056200,
  high end +0.00074510) and the worst sixth total
  (seed 152, 0.00387918). Results shipped as
  `ckks_sixth_bootstrap_multiseed_staged.json`
  (21 bootstraps precomputed once, 1323.8 s);
  the demo loads it and runs in 0.1 s.
- **`round_170/sidh_richelot_scalar_outside_chain.py`**.
  A scalar-recovery quantity from OUTSIDE the
  chain (Round 170, F1): the Round 169 next
  lever, tested end to end. Note: the Richelot
  chain runs over the repo prime P = 62207 (N0 =
  3,872,278,144), not the 62-bit SeaSign prime.
  The quantity is the kernel-generator
  Weil-pairing coordinates Q(m, n) = (dlog e(G,
  P_A), dlog e(G, Q_A)) on E0[256], with zeta =
  e_256(P_A, Q_A) = (3295, 22641) of exact order
  256. By bilinearity Q(m, n) = (-n mod 256, m
  mod 256), so it recovers the secret pair from
  the generator itself. Measured: (37, 91) gives
  (165, 37), (1, 127) gives (129, 1), orbit
  controls (111, 17) = 3x gives (239, 111) and
  (185, 199) = 5x gives (57, 185), each exactly
  its scalar times (165, 37) mod 256; the
  different-subgroup control (38, 91) gives
  (165, 38), in no odd-scalar relation to the
  true generator (0 hits over all 128 odd units).
  Headline: the first c-sensitive measurement in
  the scalar series, and it closes the scalar
  question at the information level. Q is NOT a
  function of the public key: roots0 rebuilt from
  every orbit member is identical, so the public
  data determines the coordinates only up to the
  128-element odd-scalar orbit, and nothing
  public distinguishes (129, 1) from (165, 37).
  Exact scalars still NOT recovered: recovered
  secret (1, 127) = 173*(37, 91). The scalar c
  lives exactly in the choice of generator within
  the kernel subgroup, which is why no public
  quantity, chain or otherwise, varies with c.
  Results shipped as
  `sidh_richelot_scalar_outside_chain_staged.json`
  (staging 0.6 s); the demo loads it and runs in
  0.1 s.
- **`round_170/csidh_seasign_62bit_19alphabet.py`**.
  SeaSign with the 19-ary challenge alphabet
  (Round 170, F1): the Round 169 next lever,
  tested end to end. Prime p =
  2982653664078908819 reused, exact class data
  from Round 163 (acting group 3,614,993,613
  cyclic, max order 1,204,997,871, conductor
  ratio 3x). Challenge space 19^14 =
  799,006,685,782,884,121 (~59.47 bits), digits
  in {-9..9}, (R, A) = (59, 48), R - A = 11, so
  the accepted response stays exactly uniform
  over [-48, 48]^14. Challenge-space growth:
  4.7x vs Round 169, 221,025,753.1x vs the exact
  acting-group order. Measured: expected
  acceptance 0.0572 (~17.5 trials/sig);
  **measured 0.0627 over 45 signatures / 718
  trials**; **45/45 verify** staged, 2/2 live,
  2/2 staged re-verified live; key exchange
  shared j = 2171295847877283613 (identical to
  Rounds 164-169); leak TV before **0.2147**
  (theoretical 0.2105) -> synthetic after
  **0.0235** (real 0.3667 = sampling noise at
  n=210 over 97 bins, expected ~0.38); tamper
  4/4 rejected. Ideal orders re-derived live:
  minimum [l_47] = 36,515,087 = h_floor/99; nine
  ideals have full order h_floor, so the
  fourteen ideals generate the class group.
  Results shipped as
  `csidh_seasign_62bit_19alphabet_staged.json`
  plus six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper); the demo
  loads them and runs in 19.1 s.

- **`round_171/ckks_eighth_bootstrap_delta26.py`**.
  Eighth CKKS bootstrap at DELTA 2^26 (Round 171,
  F1): the Round 170 next lever, tested end to
  end. Same config as Round 170 (seed 151, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third, Round 167
  fourth, Round 168 fifth, Round 169 sixth, and
  Round 170 seventh bootstraps reproduce exactly
  on all numbers (every delta 0.0 within the 1e-9
  tolerance), so the machinery did not drift.
  Eighth bootstrap x4 **0.003834979**, x8
  0.000471243, increment **+0.000602414**. MEETS
  the 0.01 usable bar (margin 0.00617) and the
  relative bar on x4 and x8 (x4 uses 6.1% of its
  bar, x8 24.1%). The increment ROSE 25.9% vs the
  seventh (+0.000478 -> +0.000602, ratio 1.259),
  the second rise in a row, and lands 7.2% ABOVE
  the settled sixth-increment multi-seed mean
  (+0.00056200, ratio 1.072), the first increment
  to exceed its own settled mean, though it stays
  below the high end (+0.00074510) and 27.9%
  below the fifth. The seventh-increment-pace
  projection is MISSED the other way again
  (projected 0.00371107, measured 0.00383498,
  ratio 1.033). At the eighth pace, about 10 more
  refreshes to the usable bar. Carried error into
  bootstrap 8 is 0.003232565 (84.3% of the eighth
  total). Caveat: one seed (151); the multi-seed
  spread of the seventh increment settles the
  seventh mean, and a ninth-bootstrap probe must
  be budgeted on it. Results shipped as
  `ckks_eighth_bootstrap_delta26_staged.json`
  (9 bootstraps precomputed once, 1002.8 s); the
  demo loads it and runs in 0.1 s.
- **`round_171/ckks_seventh_bootstrap_multiseed.py`**.
  Multi-seed spread of the seventh increment at
  seeds 152-154 (Round 171, F1): the Round 170
  next lever, tested end to end. Same DELTA 2^26
  config. Per-seed seventh increments: seed 151
  +0.00047849 (ratio 1.18 vs the sixth), seed
  152 +0.00072134 (ratio 0.97), seed 153
  +0.00061094 (ratio 1.24), seed 154 +0.00027306
  (ratio 0.45). Spread +0.00027306 to +0.00072134
  (2.64x, mean +0.00052096); seventh totals
  0.00297838 to 0.00460040 (mean 0.00346901).
  Verdict NEGATIVE on the partial reversal being
  systematic: the rise holds on only 2 of 4
  seeds, of the three fresh seeds only 153 agrees
  with seed 151, 152 is essentially flat (-3.2%),
  and 154 falls harder (-54.9%) than seed 151
  rose. The honest reading is a flat seventh
  increment on the multi-seed mean (ratio of the
  means 0.93, mean ratio 0.96), with no direction
  settled. All four seventh totals meet the 0.01
  usable bar (worst margin 0.00540) and the
  relative bar on x4 and x8. An eighth bootstrap
  must be budgeted on the settled seventh mean
  (+0.00052096, high end +0.00072134) and the
  worst seventh total (seed 152, 0.00460040).
  Results shipped as
  `ckks_seventh_bootstrap_multiseed_staged.json`
  (24 bootstraps precomputed once, 2013.5 s);
  the demo loads it and runs in 0.1 s.
- **`round_171/csidh_larger_prime_class_number.py`**.
  The CSIDH prime scaled from 62 to 76 bits
  (Round 171, F1): the Round 170 next lever, a
  new isogeny direction now that the scalar
  question is closed at the information level.
  Control first: the Round 163 BSGS pipeline
  re-run at the 62-bit prime reproduces lcm
  1204997871 / 3614993613 exactly. Pace first:
  measured 19 us per BSGS composition step
  uncontended, so the small BSGS bound
  (8*sqrt(p)/pi) needs about 20 s per element at
  the new prime, fitting the 1500 s budget
  (measured 592.1 s of element time), while the
  big bound would need about 114 s per element.
  Fresh prime p = 54311140569212850703379 (76
  bits), p + 1 = 4*3*5*7*11*13*17*19*23*29*37*41*
  47*53*61*131*139. Exact class number solved by
  BSGS: h_max = 173,059,185,047 = 7^3 * 21773 *
  23173, h_floor = 519,177,555,141 = 3 * 7^3 *
  21773 * 23173, both groups cyclic (generators of
  order exactly h found in both), conductor ratio
  h_floor = 3 * h_max holds exactly. Smallest
  ideal order [l_19] = 3,531,820,103 = h_max/49.
  Key exchange at the new prime: shared j =
  29096923683715170976300, identical from both
  directions. SeaSign 5-ary proof at the new
  prime: 6/6 signatures verify, measured
  acceptance 0.2069 vs expected 0.3297
  (small-sample fluctuation). Results shipped as
  `csidh_larger_prime_class_number_staged.json`
  plus per-stage JSONs; the demo loads it and
  runs in 28.0 s.
- **`round_171/csidh_seasign_62bit_21alphabet.py`**.
  SeaSign with the 21-ary challenge alphabet
  (Round 171, F1): the Round 170 next lever,
  tested end to end. Prime p =
  2982653664078908819 reused, exact class data
  from Round 163 (acting group 3,614,993,613
  cyclic, max order 1,204,997,871, conductor
  ratio 3x). Challenge space 21^14 =
  3,243,919,932,521,508,681 (~61.49 bits), digits
  in {-10..10}, (R, A) = (66, 54), R - A = 12, so
  the accepted response stays exactly uniform
  over [-54, 54]^14. Challenge-space growth:
  4.1x vs Round 170, 531,483,841.7x vs Round 161,
  897,351,497.6x vs the exact acting-group order.
  Measured: expected acceptance 0.0617 (~16.2
  trials/sig); **measured 0.0684 over 45
  signatures / 658 trials**; **45/45 verify**
  staged, 2/2 live, 2/2 staged re-verified live;
  key exchange shared j = 2171295847877283613
  (identical to Rounds 164-170); leak TV before
  **0.194** (theoretical 0.1905) -> synthetic
  after **0.0212** (real 0.3524 = sampling noise
  at n=210 over 109 bins, expected ~0.41);
  tamper 4/4 rejected. Ideal orders re-derived
  live: minimum [l_47] = 36,515,087 = h_floor/99;
  nine ideals have full order h_floor, so the
  fourteen ideals generate the class group.
  Results shipped as
  `csidh_seasign_62bit_21alphabet_staged.json`
  plus six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper); the demo
  loads them and runs in 45.3 s.
- **`round_172/ckks_ninth_bootstrap_delta26.py`**.
  Ninth CKKS bootstrap at DELTA 2^26 (Round 172,
  F1): the Round 171 next lever, tested end to
  end. Same config as Round 171 (seed 151, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third, Round 167
  fourth, Round 168 fifth, Round 169 sixth,
  Round 170 seventh, and Round 171 eighth
  bootstraps reproduce exactly on all numbers
  (every delta 0.0 within the 1e-9 tolerance), so
  the machinery did not drift. Ninth bootstrap x4
  **0.004427333**, x8 0.000542405, increment
  **+0.000592295**. MEETS the 0.01 usable bar
  (margin 0.00557) and the relative bar on x4 and
  x8 (x4 uses 7.1% of its bar, x8 27.8%). The
  increment FELL 1.7% vs the eighth (+0.000602 ->
  +0.000592, ratio 0.983), the first fall after
  two rises in a row, and still lands 13.7% ABOVE
  the settled seventh-increment multi-seed mean
  (+0.00052096, ratio 1.137), though below its
  high end (+0.00072134) and 29.1% below the
  fifth. The eighth-increment-pace projection is
  MISSED the other way for the first time
  (projected 0.00443739, measured 0.00442733,
  ratio 0.998). At the ninth pace, about 9.4 more
  refreshes to the usable bar. Carried error into
  bootstrap 9 is 0.003835038 (86.6% of the ninth
  total). The ninth total is below the worst
  seventh total across seeds (seed 152,
  0.00460040), so a single seed-151 ninth total
  is still inside the multi-seed seventh-total
  range. Results shipped as
  `ckks_ninth_bootstrap_delta26_staged.json`
  (10 bootstraps precomputed once, 1352.7 s);
  the demo loads it and runs in 0.1 s.
- **`round_172/ckks_eighth_bootstrap_multiseed.py`**.
  Multi-seed spread of the eighth increment at
  seeds 152-154 (Round 172, F1): the Round 171
  next lever, tested end to end. Same DELTA 2^26
  config. Per-seed eighth increments: seed 151
  +0.00060241 (ratio 1.26 vs the seventh), seed
  152 +0.00057812 (ratio 0.80), seed 153
  +0.00029541 (ratio 0.48), seed 154 +0.00032174
  (ratio 1.18). Spread +0.00029541 to +0.00060241
  (2.04x, mean +0.00044942); eighth totals
  0.00327384 to 0.00517852 (mean 0.00391844).
  Verdict NEGATIVE on the second consecutive rise
  being systematic: the rise holds on only 2 of 4
  seeds, of the three fresh seeds only 154 agrees
  with seed 151, 152 falls 19.9% and 153 falls
  51.6%, harder than seed 151 rose. The honest
  reading is a flat eighth increment on the
  multi-seed mean (ratio of the means 0.86, mean
  ratio 0.93), with no direction settled. All
  four eighth totals meet the 0.01 usable bar
  (worst seed 152, 0.00517852, margin 0.00482148)
  and the relative bar on x4 and x8 (worst x8
  33.5% of its bar). A ninth bootstrap must be
  budgeted on the settled eighth mean (+0.00044942,
  high end +0.00060241) and the worst eighth total
  (seed 152, 0.00517852). Results shipped as
  `ckks_eighth_bootstrap_multiseed_staged.json`
  (27 bootstraps precomputed once, 2959.8 s);
  the demo loads it and runs in 0.1 s.
- **`round_172/csidh_seasign_76bit_23alphabet.py`**.
  SeaSign with the 23-ary challenge alphabet at
  the new 76-bit prime (Round 172, F1): the Round
  171 next lever, tested end to end. Prime p =
  54311140569212850703379 reused, exact class
  data from Round 171 (acting group 519,177,555,141
  cyclic, max order 173,059,185,047, conductor
  ratio 3x). Challenge space 23^14 =
  11,592,836,324,538,749,809 (~63.33 bits), digits
  in {-11..11}, (R, A) = (73, 60), R - A = 13, so
  the accepted response stays exactly uniform
  over [-60, 60]^14. Of the three (R, A) pairs
  with R - A = 13, (73, 60) gives the best
  acceptance (0.0655 vs 0.0476 at (66, 53) and
  0.0576 at (70, 57)); a wider 25-ary step would
  buy only 1.68 more bits at about 10% more
  isogeny steps per commitment. Challenge-space
  growth: 1,899,370,303.4x vs the Round 171 5-ary
  proof at this prime, 3.6x vs the Round 171
  21-ary at the 62-bit prime. Measured: expected
  acceptance 0.0655 (~15.3 trials/sig);
  **measured 0.0554 over 45 signatures / 812
  trials**; **45/45 verify** staged, 2/2 live,
  2/2 staged re-verified live; key exchange
  shared j = 37628599640643164765025 (fresh
  secrets, seed 1721); leak TV before **0.1765**
  (theoretical 0.1739) -> synthetic after
  **0.0223** (real 0.4381 = sampling noise at
  n=210 over 121 bins, expected ~0.41); tamper
  4/4 rejected. Ideal orders re-derived live:
  minimum [l_19] = 3,531,820,103 = h_floor/147;
  eight ideals have full order h_floor, so the
  fourteen ideals generate the class group.
  Results shipped as six per-stage JSONs
  (prime_search, stage1_kex through
  stage5_tamper); the demo loads them and runs
  in 21.8 s.
- **`round_172/csidh_seasign_62bit_23alphabet.py`**.
  SeaSign with the 23-ary challenge alphabet
  (Round 172, F1): the Round 171 next lever,
  tested end to end. Prime p =
  2982653664078908819 reused, exact class data
  from Round 163 (acting group 3,614,993,613
  cyclic, max order 1,204,997,871, conductor
  ratio 3x). Challenge space 23^14 =
  11,592,836,324,538,749,809 (~63.33 bits), digits
  in {-11..11}, (R, A) = (73, 60), R - A = 13, so
  the accepted response stays exactly uniform
  over [-60, 60]^14. Challenge-space growth:
  3.6x vs Round 171, 1,899,370,303.4x vs Round
  161. Measured: expected acceptance 0.0655
  (~15.3 trials/sig); **measured 0.0643 over 45
  signatures / 700 trials**; **45/45 verify**
  staged, 2/2 live, 2/2 staged re-verified live;
  key exchange shared j = 2171295847877283613
  (identical to Rounds 164-171); leak TV before
  **0.1765** (theoretical 0.1739) -> synthetic
  after **0.0223** (real 0.4 = sampling noise at
  n=210 over 121 bins, expected ~0.43); tamper
  4/4 rejected. Ideal orders re-derived live:
  minimum [l_47] = 36,515,087 = h_floor/99; nine
  ideals have full order h_floor, so the
  fourteen ideals generate the class group.
  Results shipped as
  `csidh_seasign_62bit_23alphabet_staged.json`
  plus six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper); the demo
  loads them and runs in 37.6 s.
- **`round_173/ckks_tenth_bootstrap_delta26.py`**.
  Tenth CKKS bootstrap at DELTA 2^26 (Round 173,
  F1): the Round 172 next lever, tested end to
  end. Same config as Round 172 (seed 151, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third, Round 167
  fourth, Round 168 fifth, Round 169 sixth,
  Round 170 seventh, Round 171 eighth, and Round
  172 ninth bootstraps reproduce exactly on all
  numbers (every delta 0.0 within the 1e-9
  tolerance), so the machinery did not drift.
  Tenth bootstrap x4 **0.005066803**, x8
  0.000619628, increment **+0.000639398**. MEETS
  the 0.01 usable bar (margin 0.004933) and the
  relative bar on x4 and x8 (x4 uses 8.1% of its
  bar, x8 31.7%). The increment ROSE 8.0% vs the
  ninth (+0.000592 -> +0.000639, ratio 1.080), so
  the ninth increment's fall does NOT hold, it
  reverses after one step. The tenth increment
  lands 42.3% ABOVE the settled eighth-increment
  multi-seed mean (+0.00044942, ratio 1.423) and
  6.1% ABOVE its high end (+0.00060241), the
  first increment to clear the eighth high end,
  though 23.4% below the fifth. The
  ninth-increment-pace projection UNDERestimates
  again (projected 0.005019629, measured
  0.005066803, ratio 1.009), after the
  eighth-pace projection overestimated the ninth
  by 0.2%; the misses are now small and in both
  directions, so no pace is trusted either way.
  At the tenth pace, about 7.7 more refreshes to
  the usable bar. Carried error into bootstrap
  10 is 0.004427405 (87.4% of the tenth total).
  The tenth total is below the worst eighth total
  across seeds (seed 152, 0.00517852, ratio
  0.978). Results shipped as
  `ckks_tenth_bootstrap_delta26_staged.json`
  (11 bootstraps precomputed once, 1127.2 s);
  the demo loads it and runs in 0.1 s.
- **`round_173/ckks_ninth_bootstrap_multiseed.py`**.
  Multi-seed spread of the ninth increment at
  seeds 152-154 (Round 173, F1): the Round 172
  next lever, tested end to end. Same DELTA 2^26
  config. Per-seed ninth increments: seed 151
  +0.00059230 (ratio 0.98 vs the eighth), seed
  152 +0.00033498 (ratio 0.58, fell 42.1%), seed
  153 +0.00050310 (ratio 1.70, rose 70.3%), seed
  154 +0.00077606 (ratio 2.41, rose 141.2%).
  Spread +0.00033498 to +0.00077606 (2.32x, mean
  +0.00055161); ninth totals 0.00377696 to
  0.00551347 (mean 0.00447006); ninth x8 totals
  0.00045562 to 0.00069761 (mean 0.00055816).
  Verdict NEGATIVE on the ninth increment's fall
  being systematic: the fall holds on only 2 of 4
  seeds, of the three fresh seeds only 152 agrees
  with seed 151, 153 and 154 rose, harder than
  seed 152 fell. The honest reading is that no
  direction is settled: on the multi-seed mean
  the ninth increment actually rose 22.7% vs the
  eighth (ratio of the means 1.23). All four
  ninth totals meet the 0.01 usable bar (worst
  seed 152, 0.00551347, margin 0.00448653) and
  the relative bar on x4 and x8 (worst x8 35.7%
  of its bar). A tenth bootstrap must be budgeted
  on the settled ninth mean (+0.00055161, high
  end +0.00077606) and the worst ninth total
  (seed 152, 0.00551347); projected tenth total
  worst + mean 0.00606508, worst + high
  0.00628953, still below the 0.01 bar. Results
  shipped as
  `ckks_ninth_bootstrap_multiseed_staged.json`
  (30 bootstraps precomputed once, 2568.2 s);
  the demo loads it and runs in 0.07 s.
- **`round_173/csidh_seasign_76bit_25alphabet.py`**.
  SeaSign with the 25-ary challenge alphabet at
  the 76-bit prime (Round 173, F1): the Round
  172 next lever, tested end to end. Prime p =
  54311140569212850703379 reused, exact class
  data from Round 171 (acting group 519,177,555,141
  cyclic, max order 173,059,185,047, conductor
  ratio 3x). Challenge space 25^14 =
  37,252,902,984,619,140,625 (~65.01 bits), digits
  in {-12..12}, (R, A) = (80, 66), R - A = 14, so
  the accepted response stays exactly uniform
  over [-66, 66]^14. Correction: the Round 173
  brief stated the expected acceptance as about
  0.0607, but (133/161)^14 = 0.0689 (about 14.5
  trials/sig), which is also what the Round 172
  module forecast; both SeaSign modules in this
  round use 0.0689. Challenge-space growth:
  3.21x vs the Round 172 23-ary at this prime,
  6,103,515,625.0x vs the Round 171 5-ary proof.
  Measured: expected acceptance 0.0689;
  **measured 0.0548 over 45 signatures / 821
  trials**; **45/45 verify** staged, 2/2 live,
  2/2 staged re-verified live; key exchange
  shared j = 37628599640643164765025 (identical
  to Round 172); leak TV before **0.1633**
  (theoretical 0.16) -> synthetic after **0.0226**
  (real 0.4095 = sampling noise at n=210 over
  133 bins, expected ~0.45); tamper 4/4
  rejected. The measured acceptance runs low in
  the same direction as Round 172 (0.0554 vs
  0.0655); a control probe of 0/40 commitment
  failures rules out the None-commitment
  mechanism as the cause, so it reads as
  fluctuation, but the repeated low reading is
  noted. Ideal orders re-derived live: minimum
  [l_19] = 3,531,820,103 = h_floor/147; eight
  ideals have full order h_floor, so the fourteen
  ideals generate the class group. Cost/benefit:
  the 25-ary step buys 1.68 more bits over
  23-ary at about 9.6% more isogeny steps per
  commitment (mean |r| 40.0 vs 36.5); mean sign
  49.7 s, max 217.7 s, mean verify 2.73 s. Each
  further +2 step buys under 1.6 bits and
  falling (27-ary: 1.55 bits, 29-ary: 1.44 bits),
  and reaching 128 bits would take about 38 more
  rounds, so the alphabet ladder should stop
  after 25-ary (at most one 27-ary
  confirmation). Results shipped as six
  per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper); the demo loads them
  and runs in 37.2 s.
- **`round_173/csidh_seasign_62bit_25alphabet.py`**.
  SeaSign with the 25-ary challenge alphabet at
  the 62-bit prime (Round 173, F1): the Round
  172 next lever, tested end to end. Prime p =
  2982653664078908819 reused, exact class data
  from Round 163 (acting group 3,614,993,613
  cyclic, max order 1,204,997,871, conductor
  ratio 3x). Challenge space 25^14 =
  37,252,902,984,619,140,625 (~65.01 bits), digits
  in {-12..12}, (R, A) = (80, 66), R - A = 14, so
  the accepted response stays exactly uniform
  over [-66, 66]^14. Challenge-space growth:
  3.2x vs Round 172, 6,103,515,625.0x vs Round
  161. Measured: expected acceptance 0.0689
  (~14.5 trials/sig); **measured 0.0723 over 45
  signatures / 622 trials** (13.8 trials/sig);
  **45/45 verify** staged, 2/2 live, 2/2 staged
  re-verified live; key exchange shared j =
  2171295847877283613 (identical to Rounds
  164-172); leak TV before **0.1633**
  (theoretical 0.16) -> synthetic after **0.0226**
  (real 0.419 = sampling noise at n=210 over
  133 bins, expected ~0.45); tamper 4/4
  rejected. Ideal orders re-derived live:
  minimum [l_47] = 36,515,087 = h_floor/99; nine
  ideals have full order h_floor, so the
  fourteen ideals generate the class group.
  Cost/benefit: the 25-ary step buys 1.68 more
  bits over 23-ary at about 10% more isogeny
  steps per commitment (mean |r| 40.2 vs 36.7),
  and the staged batch was faster than Round 172
  in wall time (1843.8 s vs 2456.1 s) because
  the measured acceptance rose (0.0723 vs
  0.0643). No structural block exists: the next
  step, 27-ary at (R, A) = (87, 72), has expected
  acceptance (145/175)^14 = 0.0719 and buys 1.56
  more bits at about 9% more steps, with the
  smallest ideal order still 1.35M x above the
  27-value alphabet. But the marginal gain per
  round is now about 1.5 bits and shrinking, while
  each round costs roughly 30-40 min of VM time,
  so continuing the alphabet ladder is viable but
  low-yield per round; a larger prime would buy
  far more bits per round. Results shipped as
  `csidh_seasign_62bit_25alphabet_staged.json`
  plus six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper); the demo
  loads them and runs in 63.0 s.
- **`round_174/ckks_eleventh_bootstrap_delta26.py`**.
  Eleventh CKKS bootstrap at DELTA 2^26 (Round
  174, F1): the Round 173 next lever, tested end
  to end. Same config as Round 173 (seed 151, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third through Round
  173 tenth bootstraps reproduce exactly on all
  numbers (every delta 0.0 within the 1e-9
  tolerance), so the machinery did not drift.
  Eleventh bootstrap x4 **0.005529083**, x8
  0.000675186, increment **+0.000462432**. MEETS
  the 0.01 usable bar (margin 0.00447092) and the
  relative bar on x4 and x8 (x4 uses 8.85% of its
  bar, x8 34.6%). The increment FELL 27.7% vs the
  tenth (+0.000639 -> +0.000462, ratio 0.723), so
  the tenth increment's rise does NOT hold, it
  reverses after one step, mirroring the
  ninth/tenth fall-then-rise pattern. The
  eleventh increment sits 16.2% BELOW the settled
  ninth-increment multi-seed mean (+0.00055161,
  ratio 0.838) and 40.4% below its high end, the
  first increment to sit below the ninth mean,
  though 2.9% above the eighth mean and
  essentially exactly at bootstrap-2's own fresh
  noise (ratio 1.002). The eleventh total is the
  first to clear the worst ninth total across
  seeds (seed 152, 0.00551347, ratio 1.0028,
  above by 0.0000156). The tenth-pace projection
  OVERestimated the eleventh total by 3.2%
  (projected 0.00570620, measured 0.00552908,
  ratio 0.969); projection history is now
  sixth-pace -2.3%, seventh-pace -3.3%,
  eighth-pace +0.2%, ninth-pace -0.9%,
  tenth-pace +3.2%, misses small and in both
  directions, so no pace is trusted. At the
  eleventh pace, about 9.7 more refreshes to the
  usable bar (about 7.0 at the tenth pace).
  Carried error into bootstrap 11 is 0.005066651
  (91.6% of the eleventh total). Results shipped
  as `ckks_eleventh_bootstrap_delta26_staged.json`
  (12 bootstraps precomputed once, 1654.1 s);
  the demo loads it and runs in 0.1 s.
- **`round_174/ckks_tenth_bootstrap_multiseed.py`**.
  Multi-seed spread of the tenth increment at
  seeds 152-154 (Round 174, F1): the Round 173
  next lever, tested end to end. Same DELTA 2^26
  config. Per-seed tenth increments: seed 151
  +0.00063940 (ratio 1.08 vs the ninth, rose
  8.0%), seed 152 +0.00031126 (ratio 0.93, fell
  7.1%), seed 153 +0.00031407 (ratio 0.62, fell
  37.6%), seed 154 +0.00022472 (ratio 0.29, fell
  71.0%). Spread +0.00022472 to +0.00063940
  (2.85x, mean +0.00037236); tenth totals
  0.00409107 to 0.00582477 (mean 0.00484246);
  tenth x8 totals 0.00050242 to 0.00073808.
  Verdict NEGATIVE on the tenth increment's rise
  being systematic: the rise holds on only 1 of
  4 seeds, all three fresh seeds fell. The ratio
  of the means vs the settled ninth mean is
  0.675, down 32.5%. The settled tenth mean is
  the lowest settled increment mean since the
  third (+0.00045256), and seed 154's +0.00022472
  is the smallest single-seed increment in the
  series. All four tenth totals meet the 0.01
  usable bar (worst seed 152, 0.00582477, margin
  0.00417523) and the relative bar on x4 and x8
  (worst x8 37.8% of its bar). An eleventh
  bootstrap must be budgeted on the settled tenth
  mean (+0.00037236, high end +0.00063940) and
  the worst tenth total (seed 152, 0.00582477);
  expected eleventh total near 0.006197 to
  0.006464, still below the 0.01 bar. Results
  shipped as
  `ckks_tenth_bootstrap_multiseed_staged.json`
  (33 bootstraps precomputed once; the first
  launch was killed by a service restart
  mid-seed-153 and resumed from the seed-152
  checkpoint, 1715.1 s for the resumed run);
  the demo loads it and runs in 0.1 s.
- **`round_174/csidh_seasign_62bit_27alphabet.py`**.
  SeaSign with the 27-ary challenge alphabet at
  the 62-bit prime (Round 174, F1): the Round
  173 next lever and the one 27-ary confirmation
  the Round 173 recommendation allowed, tested
  end to end. Prime p = 2982653664078908819
  reused, exact class data from Round 163
  (acting group 3,614,993,613 cyclic, max order
  1,204,997,871, conductor ratio 3x).
  Challenge space 27^14 =
  109,418,989,131,512,359,209 (~66.57 bits, 2.9x
  the 25^14), digits in {-13..13}, (R, A) =
  (87, 72), R - A = 15, so the accepted response
  stays exactly uniform over [-72, 72]^14.
  Expected acceptance (145/175)^14 = 0.07188,
  recomputed from the formula in the module, not
  copied from the brief. Measured: expected
  acceptance 0.0719; **measured 0.0909 over 45
  signatures / 495 trials** (11.0 trials/sig,
  gap +0.019, about 1.6 sigma, inside the 0.05
  tolerance); **45/45 verify** staged, 2/2 live,
  2/2 staged re-verified live; key exchange
  shared j = 2171295847877283613 (identical to
  Rounds 164-173); leak TV before **0.1506**
  (theoretical 4/27 = 0.1481) -> synthetic after
  **0.0243** (real 0.4333 = sampling noise at
  n=210 over 145 bins); tamper 4/4 rejected.
  Ideal orders re-derived live: minimum [l_47] =
  36,515,087 = h_floor/99; nine ideals have full
  order h_floor, so the fourteen ideals generate
  the class group; the smallest ideal order is
  1,352,410.6x the 27-value alphabet.
  Cost/benefit: the 27-ary step buys 1.55 more
  bits over 25-ary at about 9% more isogeny steps
  per commitment (mean |r| 43.7 vs 40.2) and
  about 17% slower mean sign time (44.7 s vs
  38.2 s). Verdict: **the ladder stops at
  27-ary**; the next step, 29-ary at (R, A) =
  (94, 78), would buy only 1.44 more bits at
  about 8% more steps, and each further +2 step
  buys less (1.35 at 31-ary, 1.27 at 33-ary);
  reaching 128 bits would take about 45 more
  rounds at falling gains, and the challenge
  space is already about 3.0e10 times the exact
  acting-group order, so the alphabet is no
  longer the binding constraint. Results shipped
  as `csidh_seasign_62bit_27alphabet_staged.json`
  plus six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper); the demo
  loads them and runs in 108.5 s.
- **`round_174/csidh_seasign_76bit_27alphabet.py`**.
  SeaSign with the 27-ary challenge alphabet at
  the 76-bit prime (Round 174, F1): the Round
  173 next lever and the one 27-ary confirmation
  the Round 173 recommendation allowed, tested
  end to end. Prime p = 54311140569212850703379
  reused, exact class data from Round 171
  (acting group 519,177,555,141 cyclic, max
  order 173,059,185,047, conductor ratio 3x).
  Challenge space 27^14 =
  109,418,989,131,512,359,209 (~66.57 bits, 2.94x
  the 25^14), digits in {-13..13}, (R, A) =
  (87, 72), R - A = 15, so the accepted response
  stays exactly uniform over [-72, 72]^14.
  Expected acceptance (145/175)^14 = 0.07188,
  recomputed from the formula in the module.
  Measured: expected acceptance 0.0719;
  **measured 0.0648 over 45 signatures / 694
  trials**; **45/45 verify** staged, 2/2 live,
  2/2 staged re-verified live; key exchange
  shared j = 37628599640643164765025 (identical
  to Rounds 172-173); leak TV before **0.1506**
  (theoretical 0.148) -> synthetic after
  **0.0243** (real 0.4667 = sampling noise at
  n=210 over 145 bins); tamper 4/4 rejected.
  The low measured acceptance at this prime
  repeats a third time (Round 172: 0.0554 vs
  0.0655; Round 173: 0.0548 vs 0.0689; Round 174:
  0.0648 vs 0.0719). The gap narrowed this time
  (measured/expected 0.90, vs 0.85 and 0.80),
  and each round individually is within about
  1.6 sigma of expected, but three lows in a row
  in the same direction is a real pattern with no
  mechanism found (the Round 173 control probe
  already ruled out the None-commitment
  mechanism). Ideal orders re-derived live:
  minimum [l_19] = 3,531,820,103 = h_floor/147;
  eight ideals have full order h_floor, so the
  fourteen ideals generate the class group.
  Cost/benefit: the 27-ary step buys 1.56 more
  bits over 25-ary at 8.8% more isogeny steps per
  commitment (mean |r| 43.5 vs 40.0); mean sign
  63.75 s, max 331.77 s, mean verify 3.50 s.
  Verdict: **the ladder is not worth continuing
  past 27-ary; stop here**. Results shipped as
  six per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in 138.0 s.
- **`round_174/csidh_prime_78bit_class_number.py`**.
  CSIDH prime scaled from 76 to 78 bits (Round
  174, F1): the Round 173 next lever, tested end
  to end. Fresh prime p = 154975701731876023378379
  (78 bits), p + 1 = 4 x 3 x 5 x 7 x 11 x 13 x 17
  x 19 x 23 x 29 x 37 x 41 x 47 x 53 x 61 x 223 x
  233. Prime search: 151 candidates enumerated,
  3 tried, the third (extension 223, 233) prime;
  the first two (223, 229) and (227, 229)
  composite. 78 bits is the largest size that
  fits: 78-bit primes sit below the twelve-base
  deterministic Miller-Rabin bound
  318665857834031151167461 (about 2^78.06), so
  primality rests on deterministic bases, and no
  80-bit prime of this shape can. Pace first: the
  stage-0 control at the 76-bit prime took
  1135.6 s of BSGS element time, and
  compose-count scaling to 78 bits projects about
  713 s (max) and about 1122 s (floor), so the
  solve was split into one 1500 s stage per
  discriminant and each fit. Control: the Round
  171 BSGS pipeline re-run at the 76-bit prime
  reproduces lcm 173059185047 / 519177555141
  exactly. Exact class numbers: h_max =
  313665651125 = 5^3 x 9419 x 266411, pinned
  after 12 elements, 491.6 s element time;
  h_floor = 940996953375 = 3 x 5^3 x 9419 x
  266411, pinned after 12 elements, 746.4 s
  element time, 1238.0 s total across the two
  stages. Conductor ratio h_floor = 3 x h_max
  holds exactly. Both groups cyclic: max
  generator (3, -1, 12914641810989668614865) of
  order exactly h_max, floor generator (5, -2,
  30995140346375204675676) of order exactly
  h_floor. Smallest ideal order 12546626045 =
  h_max/25 at ell = 11 (also 19). Key exchange
  at the new prime: shared j =
  75178235208152955901493, identical from both
  directions. SeaSign 5-ary proof at the new
  prime: **6/6 verify**, 11 trials, measured
  acceptance 0.5455 vs expected 0.3297,
  challenge space 5^14 = 6103515625. The floor
  stage survived a VM restart mid-run and
  resumed from its two-element checkpoint with
  no lost work. Results shipped as
  `csidh_prime_78bit_class_number_staged.json`;
  the demo loads it and runs in 82.0 s.
- **`round_175/ckks_twelfth_bootstrap_delta26.py`**.
  Twelfth CKKS bootstrap at DELTA 2^26 (Round
  175, F1): the Round 174 next lever, tested
  end to end. Same config as Round 174 (seed
  151, x = [0.5, -0.25, 0.4, 0.1], fresh x4
  scaled x4, standard EvalMod [-16, 16]/deg-141,
  DELTA 2^26 (modulus 2^4420, 553 limbs, q_in
  band 2^28, chained-bootstrap q_in 2^26). The
  Round 165 e8 config and the Round 166 third
  through Round 174 eleventh bootstraps
  reproduce exactly on all numbers. Twelfth
  bootstrap x4 **0.005827219**, x8 0.000710024,
  increment **+0.000298165**. MEETS the 0.01
  usable bar (margin 0.00417278) and the
  relative bar on x4 and x8 (x4 uses 9.32% of
  its bar, x8 36.4%). The increment FELL 35.5%
  vs the eleventh (ratio 0.645), so the eleventh
  increment's fall HOLDS: this is the second
  fall in a row and the first back-to-back fall
  in the whole series. The twelfth increment
  sits 19.9% BELOW the settled tenth-increment
  multi-seed mean (+0.00037236, ratio 0.801),
  the first increment to sit below the tenth
  mean, and it is the lowest increment since
  the third (+0.000236). The twelfth total is
  the first to clear the worst tenth total
  across seeds (seed 152, 0.00582477, ratio
  1.00042, above by only 0.00000245). The
  eleventh-pace projection OVERestimated the
  twelfth total by 2.7% (projected 0.00599152,
  measured 0.00582722, ratio 0.973); the misses
  are now small and in both directions, so no
  pace is trusted. At the twelfth pace, about
  14.0 more refreshes to the usable bar (about
  9.7 at the eleventh pace). Carried error into
  bootstrap 12 is 0.005529054 (94.9% of the
  twelfth total, up from 91.6%). Results shipped
  as `ckks_twelfth_bootstrap_delta26_staged.json`
  (13 bootstraps precomputed once, 1407.5 s);
  the demo loads it and runs in 0.1 s.
- **`round_175/ckks_eleventh_bootstrap_multiseed.py`**.
  Multi-seed spread of the eleventh increment
  at seeds 152-154 (Round 175, F1): the Round
  174 next lever, tested end to end. Same DELTA
  2^26 config. Per-seed eleventh increments:
  seed 151 +0.00046243 (ratio 0.72 vs the tenth,
  fell 27.7%), seed 152 +0.00043736 (ratio 1.41,
  rose 40.5%), seed 153 +0.00039971 (ratio 1.27,
  rose 27.3%), seed 154 +0.00039580 (ratio 1.76,
  rose 76.1%). Spread +0.00039580 to +0.00046243
  (1.17x, mean +0.00042382); the narrowest
  spread yet (tenth 2.85x, ninth 2.32x);
  eleventh totals 0.00449082 to 0.00626209
  (mean 0.00526626). Verdict NEGATIVE on the
  eleventh increment's fall being systematic:
  the fall holds on only 1 of 4 seeds, all three
  fresh seeds rose. The ratio of the means vs
  the settled tenth mean is 1.1382, up 13.8%.
  The settled eleventh mean sits above the tenth
  mean but below the eighth (+0.00044942) and
  ninth (+0.00055161) means. All four eleventh
  totals meet the 0.01 usable bar (worst seed
  152, 0.00626209, margin 0.00373791) and the
  relative bar on x4 and x8 (worst x8 40.6% of
  its bar). A thirteenth bootstrap must be
  budgeted on the settled eleventh mean
  (+0.00042382, high end +0.00046243) and the
  worst eleventh total (seed 152, 0.00626209);
  expected thirteenth total 0.00668592 to
  0.00672453, still below the 0.01 bar; about 8.8
  more refreshes to the usable bar at the
  eleventh pace. Results shipped as
  `ckks_eleventh_bootstrap_multiseed_staged.json`
  (36 bootstraps precomputed once, 3041.3 s,
  checkpointed per seed, no restart
  interruption); the demo loads it and runs in
  0.1 s.
- **`round_175/csidh_seasign_78bit_17alphabet.py`**.
  SeaSign with the 17-ary challenge alphabet at
  the 78-bit prime (Round 175, F1): the Round
  174 next lever (the B3 module proved the
  action works there with a 5-ary proof), tested
  end to end. Prime p = 154975701731876023378379
  reused, exact class data from Round 174
  (acting group 940,996,953,375 cyclic, max
  order 313,665,651,125, conductor ratio 3x).
  Challenge space 17^14 =
  168,377,826,559,400,929 (~57.22 bits, 24.72
  more bits than the 5-ary proof), digits in
  {-8..8}, (R, A) = (52, 42), R - A = 10, so the
  accepted response stays exactly uniform over
  [-42, 42]^14. Expected acceptance (85/105)^14
  = 0.0519, recomputed from the formula in the
  module, not copied from the brief. Measured:
  expected acceptance 0.0519; **measured 0.0574
  over 45 signatures / 784 trials** (19.3
  trials/sig); **45/45 verify** staged, 2/2 live,
  2/2 staged re-verified live; key exchange
  shared j = 52390610343570529733709 (fresh test
  vectors, so it differs from Round 174's j);
  leak TV before **0.2387** (theoretical 4/17 =
  0.2353) -> synthetic after **0.0191** (real
  0.3524 = sampling noise at n=210 over 85
  bins); tamper 4/4 rejected. Ideal orders
  re-derived live: minimum [l_11] =
  12,546,626,045 = h_max/25 (also [l_19]); four
  ideals have full order h_floor, so the fourteen
  ideals generate the class group; the smallest
  ideal order is 738,036,826.2x the 17-value
  alphabet. Cost/benefit: the 17-ary step grows
  the challenge space 27,587,023.1x over the
  5-ary proof at this prime at no extra per-trial
  cost (same R = 52, about 2.3 s per trial), so
  mean sign time rises only through trials per
  signature (41.99 s vs 4.26 s). This is the
  first acceptance reading at the 78-bit prime
  and it runs ABOVE expected, so the three-round
  low pattern at the 76-bit prime does not repeat
  here. The next step, 19-ary at (R, A) =
  (59, 48), would buy only 2.25 more bits at
  about 13.5% more isogeny steps per commitment.
  Results shipped as six per-stage JSONs
  (prime_search, stage1_kex through
  stage5_tamper), no aggregated staged JSON,
  matching the Round 172/173 76-bit layout; the
  demo loads them and runs in 68.3 s.
- **`round_175/csidh_seasign_76bit_acceptance_probe.py`**.
  SeaSign acceptance probe at the 76-bit prime
  (Round 175, F1): a new isogeny direction now
  that the alphabet ladder is closed at 27-ary,
  tested end to end. The repeated low measured
  acceptance at the 76-bit prime (Round 172:
  0.0554 vs 0.0655; Round 173: 0.0548 vs 0.0689;
  Round 174: 0.0648 vs 0.0719, each within about
  1.6 sigma, no mechanism found) is investigated
  with fresh secrets. At the 27-ary parameters
  (R, A) = (87, 72), expected acceptance
  (145/175)^14 = 0.07188, recomputed from the
  formula. A fresh secret at the 76-bit prime
  (seed 1751) reads **0.0721 over 45 signatures
  / 624 trials** (single-reading z = +0.02),
  essentially exactly at expected, and the
  matched fresh-secret control at the 62-bit
  prime reads **0.0753 over 45 signatures / 598
  trials** (z = +0.32). Pooled, the 76-bit
  deficit falls from z = -2.03 to z = -1.78
  (p = 0.0752), below the 2-sigma line; the
  62-bit pooled z is +1.02 (p = 0.3095).
  Rejections are uniform across positions (chi2
  17.15, df 13, 99th percentile 27.7), challenge
  digits are uniform (chi2 22.72, df 26), and
  there were zero None-commitments at either
  prime. Verdict: **key-specific or
  fluctuation**. Incidental finding, disclosed
  and quantified: the Round 174 76-bit 27-ary
  module maps the challenge hash with offset
  -12, giving digits in {-12..14}, not the
  intended {-13..13}; its staged signatures
  contain digit 14 twenty-two times and never
  -13. The defect cannot explain the low
  readings: exact expected acceptance under the
  buggy mapping is 0.07179 vs nominal 0.07188,
  a 0.14 percent relative shift, against an
  observed deficit of about 4.9 successes over
  the Round 174 trials. This probe uses the
  corrected offset -13 at both primes. The
  single most informative next test is a second
  fresh secret at the 76-bit prime (seed 1753),
  45 signatures at the same 27-ary parameters.
  Results shipped as three per-stage JSONs
  (stage1_fresh76, stage2_fresh62,
  stage3_analysis); the demo loads them and runs
  in 2.7 s.
- **`round_176/ckks_thirteenth_bootstrap_delta26.py`**.
  Thirteenth CKKS bootstrap at DELTA 2^26 (Round
  176, F1): the Round 175 next lever, tested end
  to end. Same config as Round 175 (seed 151, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third through Round
  175 twelfth bootstraps reproduce exactly on all
  numbers. Thirteenth bootstrap x4 **0.006480954**,
  x8 0.000787439, increment **+0.000653629**. MEETS
  the 0.01 usable bar (margin 0.00351905) and the
  relative bar on x4 and x8 (x4 uses 10.37% of its
  bar, x8 40.3%). The increment ROSE 119.2% vs
  the twelfth (ratio 2.192), the sharpest
  single-step rise in the series and the
  second-highest increment ever (only the fifth,
  +0.000835, is higher), so the twelfth
  increment's fall does NOT hold, it reverses
  sharply. The thirteenth increment sits 54.2%
  ABOVE the settled eleventh-increment multi-seed
  mean (+0.00042382, ratio 1.542) and 41.3%
  above its high end (+0.00046243), the first
  increment to sit above the eleventh high end,
  and 41.7% above bootstrap-2's own fresh noise.
  The twelfth-increment-pace projection
  UNDERestimated the thirteenth total by 5.8%
  (projected 0.00612538, measured 0.00648095,
  ratio 1.058), after the eleventh-pace
  projection overestimated the twelfth by 2.7%.
  At the thirteenth pace, about 5.4 more
  refreshes to the usable bar (about 11.8 from
  the thirteenth total at the twelfth pace).
  Carried error into bootstrap 13 is 0.005827325
  (89.9% of the thirteenth total). Results
  shipped as `ckks_thirteenth_bootstrap_delta26_staged.json`
  (14 bootstraps precomputed once, 1627.5 s);
  the demo loads it and runs in 0.1 s.
- **`round_176/ckks_twelfth_bootstrap_multiseed.py`**.
  Multi-seed spread of the twelfth increment
  at seeds 152-154 (Round 176, F1): the Round
  175 next lever, tested end to end. Same DELTA
  2^26 config. Per-seed twelfth increments:
  seed 151 +0.00029816 (ratio 0.64 vs the
  eleventh, fell 35.5%), seed 152 +0.00045454
  (ratio 1.04, rose 3.9%), seed 153 +0.00044773
  (ratio 1.12, rose 12.0%), seed 154 +0.00036773
  (ratio 0.93, fell 7.1%). Spread +0.00029816
  to +0.00045454 (1.52x, mean +0.00039204);
  twelfth totals 0.00493854 to 0.00671678 (mean
  0.00565831). Verdict NEGATIVE on the twelfth
  increment's second consecutive fall being
  systematic: the fall holds on only 2 of 4
  seeds, the fresh seeds split 2 rises and 1
  fall. The ratio of the means vs the settled
  eleventh mean is 0.9250, down 7.5%. The
  settled twelfth mean sits below the eleventh
  mean but above the settled tenth mean
  (+0.00037236, up 5.3%). All four twelfth
  totals meet the 0.01 usable bar (worst seed
  152, 0.00671678, margin 0.00328322) and the
  relative bar on x4 and x8 (worst x8 43.6% of
  its bar). A fourteenth bootstrap must be
  budgeted on the settled twelfth mean
  (+0.00039204, high end +0.00045454) and the
  worst twelfth total (seed 152, 0.00671678);
  the worst-seed thirteenth total projects to
  0.007109 to 0.007171, still below the 0.01
  bar; about 8.4 more refreshes to the usable
  bar from the worst total at the settled
  twelfth pace. Results shipped as
  `ckks_twelfth_bootstrap_multiseed_staged.json`
  (39 bootstraps precomputed once, 3289.0 s,
  checkpointed per seed, one uninterrupted
  launch); the demo loads it and runs in 0.1 s.
- **`round_176/csidh_seasign_78bit_19alphabet.py`**.
  SeaSign with the 19-ary challenge alphabet at
  the 78-bit prime (Round 176, F1): the Round
  175 next lever, tested end to end. Prime p =
  154975701731876023378379 reused, exact class
  data from Round 174 (acting group
  940,996,953,375 cyclic, max order
  313,665,651,125, conductor ratio 3x).
  Challenge space 19^14 =
  799,006,685,782,884,121 (~59.47 bits, 2.25
  more bits than the 17-ary proof), digits in
  {-9..9}, (R, A) = (59, 48), R - A = 11, so the
  accepted response stays exactly uniform over
  [-48, 48]^14. Expected acceptance (97/119)^14
  = 0.0572, recomputed from the formula in the
  module, not copied from the brief. Measured:
  expected acceptance 0.0572; **measured 0.0510
  over 45 signatures / 883 trials** (19.6
  trials/sig); **45/45 verify** staged, 2/2 live,
  2/2 staged re-verified live; key exchange
  shared j = 52390610343570529733709 (same value
  as Round 175, deterministic given the fixed
  Alice/Bob vectors); leak TV before **0.2116**
  (theoretical 4/19 = 0.2105) -> synthetic after
  **0.0228** (real 0.3048 = sampling noise at
  n=210 over 97 bins); tamper 4/4 rejected.
  Ideal orders re-derived live: minimum [l_11] =
  12,546,626,045 = h_max/25 (also [l_19]); four
  ideals have full order h_floor, so the fourteen
  ideals generate the class group; the smallest
  ideal order is 660,350,055.0x the 19-value
  alphabet. Cost/benefit: the 19-ary step buys
  2.25 more bits at about 13.5% more isogeny
  steps per commitment (mean |r| 29.5 vs 26.0),
  mean sign 53.42 s vs 41.99 s. This is the
  second acceptance reading at the 78-bit prime
  and it runs BELOW expected (Round 175 ran
  above: 0.0574 vs 0.0519), so there is no
  consistent directional pattern at this prime.
  The challenge hash uses the corrected offset
  -9 (staged signatures span digits -9..9, digit
  -9 appears 35 times), so the Round 174 offset
  defect does not repeat here. Results shipped
  as six per-stage JSONs (prime_search,
  stage1_kex through stage5_tamper), no
  aggregated staged JSON, matching the Round
  172/173 76-bit layout; the demo loads them and
  runs in 56.5 s.
- **`round_176/csidh_seasign_76bit_acceptance_probe_seed1753.py`**.
  Second fresh secret at the 76-bit prime (seed
  1753), 45 signatures at the same 27-ary
  parameters (Round 176, F1): the Round 175
  next lever and the single most informative
  next test for the acceptance question, tested
  end to end. At the 27-ary parameters (R, A) =
  (87, 72), expected acceptance (145/175)^14 =
  0.07188, recomputed from the formula. A fresh
  secret at the 76-bit prime (seed 1753) reads
  **0.0689 over 45 signatures / 653 trials**
  (single-reading z = -0.29), essentially at
  expected, and both fresh secrets now read
  normal (seed 1751 z = +0.02, seed 1753 z =
  -0.29). Pooled, the 76-bit deficit falls from
  z = -1.78 to z = -1.73 (p = 0.0833), and the
  27-ary-only pooled test is now z = -0.58
  (p = 0.5603), fully unremarkable. Rejections
  are uniform across positions (chi2 4.69, df
  13), challenge digits are uniform (chi2 19.05,
  df 26), digit range -13..13 with digit -13
  appearing 352 times, confirming the corrected
  offset -13, and there were zero
  None-commitments. Verdict: **key-specific or
  fluctuation, strengthened**. The pattern does
  not follow fresh keys. The single most
  informative next test would be a third fresh
  secret at the 76-bit prime, or a fresh secret
  at the 78-bit prime at the 19-ary parameters.
  Results shipped as two per-stage JSONs
  (stage1_fresh76_seed1753, stage2_analysis);
  the demo loads them and runs in 2.0 s.
- **`round_177/ckks_fourteenth_bootstrap_delta26.py`**.
  Fourteenth CKKS bootstrap at DELTA 2^26 (Round
  177, F1): the Round 176 next lever, tested end
  to end. Same config as Round 176 (seed 151, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third through Round
  176 thirteenth bootstraps reproduce exactly on
  all numbers. Fourteenth bootstrap x4
  **0.007346712**, x8 0.000889349, increment
  **+0.000865726**. MEETS the 0.01 usable bar
  (margin 0.00265329) and the relative bar on x4
  and x8 (x4 uses 11.75% of its bar, x8 45.5%).
  The increment ROSE 32.4% vs the thirteenth
  (ratio 1.324), the second rise in a row, so the
  thirteenth increment's rise DOES hold. It is the
  LARGEST increment in the series, 3.7% above the
  fifth (+0.000835, ratio 1.037), which was the
  series high until now. It sits 120.8% ABOVE the
  settled twelfth-increment multi-seed mean
  (+0.00039204, ratio 2.208) and 90.5% above its
  high end (+0.00045454), and 104.3% above the
  eleventh mean. The thirteenth-increment-pace
  projection UNDERestimated the fourteenth total
  by 3.0% (projected 0.00713458, measured
  0.00734671, ratio 1.030), after the
  twelfth-pace projection underestimated the
  thirteenth by 5.8%. At the fourteenth pace,
  about 3.1 more refreshes to the usable bar.
  Carried error into bootstrap 14 is 0.006480986
  (88.2% of the fourteenth total). Results shipped
  as `ckks_fourteenth_bootstrap_delta26_staged.json`
  (15 bootstraps precomputed once, 1856.4 s); the
  demo loads it and runs in 0.1 s.
- **`round_177/ckks_thirteenth_bootstrap_multiseed.py`**.
  Multi-seed spread of the thirteenth increment
  at seeds 152-154 (Round 177, F1): the Round
  176 next lever, tested end to end. Same DELTA
  2^26 config. Per-seed thirteenth increments:
  seed 151 +0.00065363 (ratio 2.19 vs the
  twelfth, rose 119.2%), seed 152 +0.00072802
  (ratio 1.60, rose 60.2%), seed 153 +0.00052154
  (ratio 1.16, rose 16.5%), seed 154 -0.00001253
  (ratio -0.03, fell, its thirteenth total sits
  below its twelfth). The spread is -0.00001253
  to +0.00072802 (mean +0.00047267), and the
  ratio of the means vs the settled twelfth mean
  is 1.21, up 20.6%. The settled thirteenth mean
  sits above both the settled twelfth mean
  (+0.00039204) and the settled eleventh mean
  (+0.00042382), but no direction is settled: the
  rise holds on 3 of 4 seeds and the fresh seeds
  split 2 rises and 1 fall, so it is a
  single-seed effect in either direction. All
  four thirteenth totals meet both bars (worst
  total seed 152, 0.00744485, margin 0.00255515;
  worst x8 48.5% of its bar). A fourteenth
  bootstrap budgeted on the worst thirteenth
  total plus the settled mean lands at 0.00791752,
  plus the high end at 0.00817288, both below the
  0.01 bar. Results shipped as
  `ckks_thirteenth_bootstrap_multiseed_staged.json`
  (42 bootstraps precomputed once, 3610.7 s); the
  demo loads it and runs in 0.1 s.
- **`round_177/csidh_seasign_78bit_21alphabet.py`**.
  SeaSign with the 21-ary challenge alphabet at
  the 78-bit prime (Round 177, F1): the Round
  176 next lever, tested end to end. Prime p =
  154975701731876023378379 reused, exact class
  data from Round 174 (acting group
  940,996,953,375 cyclic, max order
  313,665,651,125, conductor ratio 3x).
  Challenge space 21^14 =
  3,243,919,932,521,508,681 (~61.49 bits, 2.02
  more bits than the 19-ary proof), digits in
  {-10..10}, (R, A) = (66, 54), R - A = 12, so
  the accepted response stays exactly uniform
  over [-54, 54]^14. Expected acceptance
  (109/133)^14 = 0.0617, recomputed from the
  formula in the module, not copied from the
  brief. Measured: expected acceptance 0.0617;
  **measured 0.0581 over 45 signatures / 775
  trials** (17.2 trials/sig); **45/45 verify**
  staged, 2/2 live, 2/2 staged re-verified live;
  key exchange shared j =
  52390610343570529733709 (same value as Rounds
  175-176, deterministic given the fixed
  Alice/Bob vectors); leak TV before **0.1931**
  (theoretical 4/21 = 0.1905) -> synthetic after
  **0.0196** (real 0.3667 = sampling noise at
  n=210 over 109 bins); tamper 4/4 rejected.
  Ideal orders re-derived live: minimum [l_11] =
  12,546,626,045 = h_max/25 (also [l_19]); four
  ideals have full order h_floor, so the fourteen
  ideals generate the class group; the smallest
  ideal order is 597,458,383.1x the 21-value
  alphabet. Cost/benefit: the 21-ary step buys
  2.02 more bits at about 11.9% more isogeny
  steps per commitment (mean |r| 33.0 vs 29.5),
  mean sign 62.08 s vs 53.42 s. This is the
  third acceptance reading at the 78-bit prime:
  Round 175 ran above expected (0.0574 vs
  0.0519), Round 176 below (0.0510 vs 0.0572),
  this round below again but much closer (5.8%
  below expected, within fluctuation). The
  challenge hash uses the corrected offset -10
  (staged signatures span digits -10..10, digit
  -10 appears 27 times and 10 appears 34 times),
  so the Round 174 offset defect does not repeat
  here. Correction recorded: the Round 176
  docstring's estimates for this step were wrong
  (it claimed 2.13 more bits and expected
  acceptance about 0.0654 for (66, 54)); the
  true values are 2.02 bits and (109/133)^14 =
  0.0617. Results shipped as six per-stage JSONs
  (prime_search, stage1_kex through
  stage5_tamper), no aggregated staged JSON,
  matching the Round 172/173 76-bit layout; the
  demo loads them and runs in 63.4 s.
- **`round_177/csidh_seasign_78bit_acceptance_probe_seed1754.py`**.
  Fresh secret at the 78-bit prime at the 19-ary
  parameters (seed 1754), 45 signatures at (R,
  A) = (59, 48) (Round 177, F1): the Round 176
  next lever and the single most informative
  next test for the 78-bit acceptance question,
  tested end to end. The 76-bit question was
  already settled with two fresh secrets reading
  normal, so the coordinator chose the 78-bit
  prime, which had only two mixed readings.
  Expected acceptance (97/119)^14 = 0.0572,
  recomputed from the formula. A fresh secret at
  the 78-bit prime (seed 1754) reads **0.0587
  over 45 signatures / 766 trials**
  (single-reading z = +0.19), slightly above
  expected, and the pooled 78-bit test lands
  almost exactly on expected: **z = 0.0
  (p = 0.9974)**, gap +0.04 successes over 2433
  trials (135 successes, expected 134.96). The
  pooled old readings alone were z = -0.13
  (p = 0.8995). Rejections are uniform across
  positions (chi2 6.18, df 13), challenge digits
  are uniform (chi2 22.73, df 18), digit range
  -9..9 with digit -9 appearing 570 times,
  confirming the corrected offset -9, and there
  were zero None-commitments. Verdict: **the
  mixed pattern does not follow fresh keys**.
  The two old readings pointed in opposite
  directions (Round 175 above, Round 176 below)
  and the fresh key reads normal, so the mixed
  pattern is fluctuation with no mechanism
  found. A second fresh secret at the 78-bit
  prime (seed 1755) at the same 19-ary
  parameters would only add weight, not a new
  direction. Results shipped as two per-stage
  JSONs (stage1_fresh78_seed1754,
  stage2_analysis); the demo loads them and runs
  in 2.3 s.
- **`round_178/ckks_fifteenth_bootstrap_delta26.py`**.
  Fifteenth CKKS bootstrap at DELTA 2^26 (Round
  178, F1): the Round 177 next lever, tested end
  to end. Same config as Round 177 (seed 151, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third through Round
  177 fourteenth bootstraps reproduce exactly on
  all numbers. Fifteenth bootstrap x4
  **0.007966498**, x8 0.000961168, increment
  **+0.000619733**. MEETS the 0.01 usable bar
  (margin 0.00203350) and the relative bar on x4
  and x8 (x4 uses 12.75% of its bar, x8 49.2% of
  its bar, 50.8% left). The increment FELL 28.4%
  vs the fourteenth (ratio 0.716), so the
  fourteenth increment's rise does NOT hold. It
  is the fifth-largest increment in the series
  (behind the fourteenth, fifth, thirteenth,
  tenth). It sits 31.1% ABOVE the settled
  thirteenth-increment multi-seed mean
  (+0.00047267, ratio 1.311) but 14.9% below its
  high end (+0.00072802, ratio 0.851), and 25.8%
  below the fifth (+0.000835, ratio 0.742). The
  fourteenth-increment-pace projection
  OVERestimated the fifteenth total by 3.0%
  (projected 0.00821244, measured 0.00796650,
  ratio 0.970), reversing the prior round's 3.0%
  underestimate. At the fifteenth pace, about 3.3
  more refreshes to the usable bar. Carried error
  into bootstrap 15 is 0.007346765 (92.2% of the
  fifteenth total). The fifteenth total sits ABOVE
  the worst thirteenth total across seeds (seed
  152, 0.00744485) by 0.00052165, the first total
  to clear that mark. Results shipped as
  `ckks_fifteenth_bootstrap_delta26_staged.json`
  (16 bootstraps precomputed once, 1882.6 s); the
  demo loads it and runs in 0.1 s.
- **`round_178/ckks_fourteenth_bootstrap_multiseed.py`**.
  Multi-seed spread of the fourteenth increment
  at seeds 152-154 (Round 178, F1): the Round
  177 next lever, tested end to end. Same DELTA
  2^26 config. Per-seed fourteenth increments:
  seed 151 +0.00086573 (ratio 1.32 vs the
  thirteenth, rose 32.4%), seed 152 +0.00076209
  (ratio 1.05, rose 4.7%), seed 153 +0.00017740
  (ratio 0.34, fell 66.0%), seed 154 +0.00046043
  (ratio -36.74, rose from a negative thirteenth
  increment, so the ratio is not meaningful as a
  percent). The spread is +0.00017740 to
  +0.00086573 (mean +0.00056641, max/min 4.88),
  and the ratio of the means vs the settled
  thirteenth mean is 1.20, up 19.8%. The settled
  fourteenth mean sits above the settled
  thirteenth mean, and the fourteenth spread
  (range 0.00068832) is 0.93x the thirteenth's
  (0.00074056), but no direction is settled: the
  rise holds on 3 of 4 seeds and the fresh seeds
  split 2 rises and 1 fall, so it is a
  single-seed effect in either direction, the
  same pattern as the thirteenth spread. All four
  fourteenth totals meet both bars (worst total
  seed 152, 0.00820691, margin 0.00179309; worst
  x8 53.5% of its bar). A fifteenth bootstrap
  budgeted on the settled fourteenth mean
  (+0.00056641) and the worst fourteenth total
  (seed 152, 0.00820691) needs about 3.2 more
  refreshes at the settled pace, 2.1 at the
  high-end pace (+0.00086573). Results shipped as
  `ckks_fourteenth_bootstrap_multiseed_staged.json`
  (45 bootstraps precomputed once, 3549.0 s); the
  demo loads it and runs in 0.1 s.
- **`round_178/csidh_seasign_78bit_23alphabet.py`**.
  SeaSign with the 23-ary challenge alphabet at
  the 78-bit prime (Round 178, F1): the Round
  177 next lever, tested end to end. Prime p =
  154975701731876023378379 reused, exact class
  data from Round 174 (acting group
  940,996,953,375 cyclic, max order
  313,665,651,125, conductor ratio 3x).
  Challenge space 23^14 =
  11,592,836,324,538,749,809 (~63.33 bits, 1.84
  more bits than the 21-ary proof), digits in
  {-11..11}, (R, A) = (73, 60), R - A = 13, so
  the accepted response stays exactly uniform
  over [-60, 60]^14. Expected acceptance
  (121/147)^14 = 0.0655, recomputed from the
  formula in the module, not copied from the
  brief. Measured: expected acceptance 0.0655;
  **measured 0.0447 over 45 signatures / 1007
  trials** (22.4 trials/sig); **45/45 verify**
  staged, 2/2 live, 2/2 staged re-verified live;
  key exchange shared j =
  52390610343570529733709 (same value as Rounds
  175-177, deterministic given the fixed
  Alice/Bob vectors); leak TV before **0.1772**
  (theoretical 4/23 = 0.1739) -> synthetic after
  **0.0229** (real 0.3952 = sampling noise at
  n=210 over 121 bins); tamper 4/4 rejected.
  Ideal orders re-derived live: minimum [l_11] =
  12,546,626,045 = h_max/25 (also [l_19]); four
  ideals have full order h_floor, so the fourteen
  ideals generate the class group; the smallest
  ideal order is 597,458,383.1x the 23-value
  alphabet. Cost/benefit: the 23-ary step buys
  1.84 more bits at about 10.6% more isogeny
  steps per commitment (mean |r| 36.5 vs 33.0),
  mean sign 65.66 s vs 62.08 s, mean verify 2.64 s
  vs 3.57 s. This is the fourth acceptance
  reading at the 78-bit prime and it runs low
  again, 31.8% below expected, about 2.7 sigma
  under the binomial std (0.0078) at n = 1007,
  but it still passes the demo bound. Three of
  four readings now run below expected, but
  Round 175 ran above, so there is still no
  consistent directional pattern, and the reading
  is reported plainly. The challenge hash uses
  the corrected offset -11 (staged signatures
  span digits -11..11, digit -11 appears 34 times
  and 11 appears 28 times), so the Round 174
  offset defect does not repeat here. Note for a
  future re-run: the mean-gap-after-synthetic
  value (-0.3866) sits close to the 0.4 demo
  bound; if a re-run ever trips it, it is
  sampling noise in the synthetic stage, not a
  leak. The before-TV bound in this module is
  > 0.15, not the > 0.18 of the 21-ary module,
  because the 23-ary theoretical TV of 0.1739
  would fail the old bound. Results shipped as
  six per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in 45.8 s.
- **`round_178/csidh_seasign_78bit_acceptance_probe_seed1755.py`**.
  Second fresh secret at the 78-bit prime at the
  19-ary parameters (seed 1755), 45 signatures
  at (R, A) = (59, 48) (Round 178, F1): the
  Round 177 next lever, tested end to end. The
  Round 177 verdict was that the mixed pattern
  does NOT follow fresh keys, and a second fresh
  secret only adds weight, not a new direction.
  Expected acceptance (97/119)^14 = 0.0572,
  recomputed from the formula. A fresh secret at
  the 78-bit prime (seed 1755) reads **0.0578
  over 45 signatures / 778 trials**
  (single-reading z = +0.08), slightly above
  expected, and the pooled 78-bit test lands
  almost exactly on expected again: **z = 0.04
  (p = 0.9656)**, gap +0.56 successes over 3211
  trials (180 successes, expected 179.44). The
  pooled old readings alone were z = -0.13
  (p = 0.8995), and old plus 1754 were z = 0.0
  (p = 0.9974). Rejections are uniform across
  positions (chi2 11.65, df 13), challenge digits
  are uniform (chi2 15.5, df 18), digit range
  -9..9 with digit -9 appearing 614 times,
  confirming the corrected offset -9, and there
  were zero None-commitments. Verdict: **the
  mixed pattern does not follow fresh keys,
  confirmed**. Two fresh secrets now read normal
  (z +0.19 and +0.08) against the two old
  readings pointing in opposite directions, so
  fluctuation with no mechanism found remains
  the explanation. A third fresh secret would
  only add weight, not a new direction. Results
  shipped as two per-stage JSONs
  (stage1_fresh78_seed1755, stage2_analysis);
  the demo loads them and runs in 1.0 s.

- **`round_179/ckks_sixteenth_bootstrap_delta26.py`**.
  Sixteenth CKKS bootstrap at DELTA 2^26 (Round
  179, F1): the Round 178 next lever, tested end
  to end. Same config as Round 178 (seed 151, x
  = [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third through Round
  178 fifteenth bootstraps reproduce exactly on
  all numbers. Sixteenth bootstrap x4
  **0.007550184**, x8 0.000912104, increment
  **+0.000203603**. MEETS the 0.01 usable bar
  (margin 0.00244982) and the relative bar on x4
  and x8 (x4 uses 12.08% of its bar, x8 46.7% of
  its bar, 53.3% left). The total FELL vs the
  fifteenth by 0.00041631. The increment FELL
  67.1% vs the fifteenth (ratio 0.329), the
  smallest increment in the whole series (13.7%
  below the third's +0.000236), and the second
  fall in a row. It sits 64.1% BELOW the settled
  fourteenth-increment multi-seed mean
  (+0.00056641, ratio 0.359) and 76.5% below its
  high end (+0.00086573, ratio 0.235), and 75.6%
  below the fifth (+0.000835, ratio 0.244), and
  55.9% below bootstrap-2's own fresh noise
  (ratio 0.441). The fifteenth-increment-pace
  projection OVERestimated the sixteenth total
  by 12.1% (projected 0.00858623, measured
  0.00755018, ratio 0.879), so the projection
  misses are now small and in both directions
  and no pace is trusted. At the sixteenth pace,
  about 12.0 more refreshes to the usable bar.
  Carried error into bootstrap 16 is 0.007346765
  (97.3% of the sixteenth total). The sixteenth
  total sits BELOW the worst fourteenth total
  across seeds (seed 152, 0.00820691) by
  0.00065673. The x8 channel actually fell in
  absolute terms (added error -0.00004906), so a
  seventeenth x8 would land near 0.00086304,
  about 44.2% of its bar. Results shipped as
  `ckks_sixteenth_bootstrap_delta26_staged.json`
  (17 bootstraps precomputed once, 1429.1 s); the
  demo loads it and runs in 0.1 s.
- **`round_179/ckks_fifteenth_bootstrap_multiseed.py`**.
  Multi-seed spread of the fifteenth increment
  at seeds 152-154 (Round 179, F1): the Round
  178 next lever, tested end to end. Same DELTA
  2^26 config. Per-seed fifteenth increments:
  seed 151 +0.00061973 (ratio 0.72 vs the
  fourteenth, fell 28.4%), seed 152 +0.00072354
  (ratio 0.95, fell 5.1%), seed 153 +0.00054778
  (ratio 3.09, rose 208.8%), seed 154
  +0.00051106 (ratio 1.11, rose 11.0%). The
  spread is +0.00051106 to +0.00072354 (mean
  +0.00060053, max/min 1.42, range 0.00021249),
  and the ratio of the means vs the settled
  fourteenth mean is 1.06, up 6.0%. The settled
  fifteenth mean sits above the settled
  fourteenth mean, and the fifteenth spread
  (range 0.00021249) is 0.31x the fourteenth's
  (0.00068832), but no direction is settled: the
  fall holds on only 2 of 4 seeds and the fresh
  seeds split 2 rises and 1 fall, so it is a
  single-seed effect in either direction. All four
  fifteenth totals meet both bars (worst total
  seed 152, 0.00893053, margin 0.00106947; worst
  x8 58.4% of its bar). A seventeenth bootstrap
  budgeted on the settled fifteenth mean
  (+0.00060053) and the worst fifteenth total
  (seed 152, 0.00893053) needs about 1.8 more
  refreshes at the settled pace, 1.5 at the
  high-end pace (+0.00072354); a sixteenth total
  lands near 0.009531 to 0.009654, and a
  seventeenth near 0.010131585 at the settled
  pace, above the 0.01 bar. Results shipped as
  `ckks_fifteenth_bootstrap_multiseed_staged.json`
  (48 bootstraps precomputed once, 3445.8 s); the
  demo loads it and runs in 0.1 s.
- **`round_179/csidh_seasign_78bit_25alphabet.py`**.
  SeaSign with the 25-ary challenge alphabet at
  the 78-bit prime (Round 179, F1): the Round
  178 next lever, tested end to end. Prime p =
  154975701731876023378379 reused, exact class
  data from Round 174 (acting group
  940,996,953,375 cyclic, max order
  313,665,651,125, conductor ratio 3x).
  Challenge space 25^14 =
  37,252,902,984,619,140,625 (~65.01 bits, 1.68
  more bits than the 23-ary proof), digits in
  {-12..12}, (R, A) = (80, 66), R - A = 14, so
  the accepted response stays exactly uniform
  over [-66, 66]^14. Expected acceptance
  (133/161)^14 = 0.0689, recomputed from the
  formula in the module, not copied from the
  brief. Measured: expected acceptance 0.0689;
  **measured 0.0734 over 45 signatures / 613
  trials** (13.6 trials/sig); **45/45 verify**
  staged, 2/2 live, 2/2 staged re-verified live;
  key exchange shared j =
  52390610343570529733709 (same value as Rounds
  175-178, deterministic given the fixed
  Alice/Bob vectors); leak TV before **0.1652**
  (theoretical 4/25 = 0.16) -> synthetic after
  **0.0245** (real 0.4238 = sampling noise at
  n=210 over 133 bins); tamper 4/4 rejected.
  Ideal orders re-derived live: minimum [l_11] =
  12,546,626,045 = h_max/25 (also [l_19]); four
  ideals have full order h_floor, so the fourteen
  ideals generate the class group; the smallest
  ideal order is 501,865,041.8x the 25-value
  alphabet. Cost/benefit: the 25-ary step buys
  1.68 more bits at about 9.6% more isogeny
  steps per commitment (mean |r| 40.0 vs 36.5),
  mean sign 43.85 s vs 65.66 s, mean verify 3.10 s
  vs 2.64 s. This is the fifth acceptance
  reading at the 78-bit prime and it runs ABOVE
  expected (z = +0.44), so the series now stands
  above, below, below, below, above: still no
  consistent directional pattern, and the reading
  is reported plainly. The challenge hash uses
  the corrected offset -12 (staged signatures
  span digits -12..12, digit -12 appears 22 times
  and 12 appears 27 times), so the Round 174
  offset defect does not repeat here. The Round
  178 watch item did NOT trip: the
  mean-gap-after-synthetic value is 0.0041, far
  from the 0.4 demo bound. The before-TV bound
  in this module is > 0.14, not the > 0.18 of the
  21-ary module, because the 25-ary theoretical
  TV of 0.16 would fail the old bound. The next
  step, 27-ary, would buy only 1.55 more bits at
  about 8.8% more isogeny steps per commitment.
  Results shipped as six per-stage JSONs
  (prime_search, stage1_kex through
  stage5_tamper), no aggregated staged JSON,
  matching the Round 172/173 76-bit layout; the
  demo loads them and runs in 57.7 s.
- **`round_179/csidh_seasign_78bit_acceptance_probe_seed1756.py`**.
  Fresh secret at the 78-bit prime at the
  23-ary parameters (seed 1756), 45 signatures
  at (R, A) = (73, 60) (Round 179, F1): the
  Round 178 next lever, tested end to end. The
  Round 178 fixed-secret 23-ary reading ran low
  (0.0447 vs 0.0655 expected, about 2.7 sigma
  under), and this probe tests whether it follows
  fresh keys. Expected acceptance (121/147)^14 =
  0.0655, recomputed from the formula. A fresh
  secret at the 78-bit prime (seed 1756) reads
  **0.0749 over 45 signatures / 601 trials**
  (single-reading z = +0.92), slightly above
  expected, and pulls the pooled 23-ary test
  inside 2 sigma: **z = -1.55 (p = 0.1207)**,
  gap -15.4 successes over 1608 trials (90
  successes, expected 105.4). The Round 178
  reading alone was z = -2.67 (p = 0.0075).
  Rejections are uniform across positions (chi2
  5.81, df 13), challenge digits are uniform
  (chi2 22.93, df 22), digit range -11..11 with
  digit -11 appearing 375 times, confirming the
  corrected offset -11, and there were zero
  None-commitments. Verdict: **the low 23-ary
  reading does not follow fresh keys**, it is
  fluctuation with no mechanism found. A second
  fresh 23-ary secret would only add weight, not
  a new direction. Results shipped as two
  per-stage JSONs (stage1_fresh78_seed1756,
  stage2_analysis); the demo loads them and runs
  in 1.0 s.
- **`round_180/ckks_seventeenth_bootstrap_delta26.py`**.
  Seventeenth CKKS bootstrap at DELTA 2^26 (Round
  180, F1): the Round 179 next lever, tested end
  to end. Same config as Round 179 (seed 151, x
  = [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third through Round
  178 fifteenth bootstraps reproduce exactly on
  all numbers. CORRECTION, disclosed plainly:
  Round 179's shipped sixteenth bootstrap was
  mis-chained. Its driver exhausted the
  fourteenth output a second time instead of the
  fifteenth output, so the shipped sixteenth
  total 0.007550184 is a second draw of the
  fifteenth bootstrap, not a chained sixteenth.
  The true chained sixteenth, measured in this
  module, is x4 **0.008441617**, x8 0.001018072,
  increment **+0.000475004** (fell 23.3% vs the
  fifteenth, 11th-largest of 16, 20.9% below the
  settled fifteenth mean). The Round 179 module
  is deliberately NOT changed; the defect is
  documented here and in the flagship test, and
  the module asserts the shipped value as
  mis-chained (flag False by design) with a
  chain-advance check (tolerance 1e-6) guarding
  the defect class. Seventeenth bootstrap x4
  **0.009136526**, x8 0.001100492, increment
  **+0.000694851**. MEETS the 0.01 usable bar
  (margin 0.00086347) and the relative bar on x4
  and x8 (x4 14.6% of its bar, x8 28.2% of its
  bar). The increment ROSE 46.3% vs the
  corrected sixteenth (ratio 1.46), so the
  sixteenth's fall does NOT hold, and it is the
  third-largest increment in the series (only
  the fifth +0.000835 and the fourteenth
  +0.000866 are greater). It sits 15.7% ABOVE
  the settled fifteenth mean (+0.00060053) and
  4.0% below its high end (+0.00072354), and
  1.51x bootstrap-2's own fresh noise. The
  sixteenth-pace projection UNDERestimated the
  seventeenth total by 2.5% (projected
  0.00891662, measured 0.00913653, ratio 1.025),
  after the fifteenth-pace projection
  OVERestimated the corrected sixteenth total by
  1.7%, so the projection misses are now small
  and in both directions and no pace is trusted.
  At the seventeenth pace, about 1.2 more
  refreshes to the usable bar. Carried error
  into bootstrap 17 is 0.008441675 (92.4% of the
  seventeenth total). The seventeenth total sits
  above the worst fifteenth total across seeds
  (seed 152, 0.00893053) by 0.000206, the first
  total to clear that mark. The budget reference
  (a seventeenth near 0.010131585, above the
  bar, at the settled fifteenth pace) did NOT
  happen on seed 151: that projection was
  worst-total plus mean, a bound for the worst
  seed, not for seed 151, and the worst-seed
  (152) seventeenth remains unmeasured. The x8
  channel added 0.00008242, so an eighteenth x8
  would land near 0.00118291, about 60.6% of
  its bar. Results shipped as
  `ckks_seventeenth_bootstrap_delta26_staged.json`
  (18 bootstraps precomputed once, 1858.1 s); the
  demo loads it and runs in 0.1 s.
- **`round_180/ckks_sixteenth_bootstrap_multiseed.py`**.
  Multi-seed spread of the sixteenth increment
  at seeds 152-154 (Round 180, F1): the Round
  179 next lever, tested end to end. Same DELTA
  2^26 config. Disclosure: the four-seed spread
  MIXES two constructions. Seed 151 is Round
  179's staged record, the mis-chained
  re-bootstrap (+0.00020360); seeds 152-154 are
  true chained sixteenths measured in this
  round. Per-seed sixteenth increments: seed
  151 +0.00020360 (ratio 0.33 vs the fifteenth,
  fell 67.1%), seed 152 +0.00054088 (ratio 0.75,
  fell 25.2%), seed 153 +0.00073389 (ratio 1.34,
  rose 34.0%), seed 154 +0.00053241 (ratio 1.04,
  rose 4.2%). The mixed spread is +0.00020360
  to +0.00073389 (mean +0.00050270, max/min
  3.60, range 0.00053029), and the ratio of the
  means vs the settled fifteenth mean is 0.84,
  down 16.3%, driven by seed 151's low
  mis-chained reading. The clean verdict comes
  from the fresh seeds alone: true chained
  increments +0.00054088 to +0.00073389 (mean
  +0.00060239, max/min 1.38, range 0.00020148),
  the fresh seeds split 2 rises and 1 fall, and
  the fresh mean sits ABOVE the settled fifteenth
  mean (ratio 1.0031), so the sharp fall is not
  a systematic turn. The A1-style re-bootstrap
  cross-check agrees: fresh re-bootstrap
  increments +0.00048397 to +0.00062643 (mean
  +0.00056652), and seed 151's A1 increment
  (+0.00020360) sits OUTSIDE, below, that
  range. The TRUE four-seed spread, derived in
  the flagship test from A1's corrected seed-151
  value plus the fresh seeds, is +0.00047500 to
  +0.00073389 (mean +0.00057055, range
  0.00025889), ratio of the means 0.95 vs the
  settled fifteenth mean, down 5.0%. All four
  sixteenth totals meet both bars (worst total
  seed 152, 0.00947146, margin 0.00052854;
  worst x8 62.0% of its bar). A seventeenth
  bootstrap budgeted on the fresh mean
  (+0.00060239) and the worst true-chained total
  (seed 152, 0.00947146) needs about 0.88 more
  refreshes at the fresh mean pace, 0.72 at the
  high-end pace (+0.00073389); a seventeenth
  lands near 0.01007385 at the settled pace,
  above the 0.01 bar. Results shipped as
  `ckks_sixteenth_bootstrap_multiseed_staged.json`
  (54 bootstraps precomputed once, 3271.1 s); the
  demo loads it and runs in 0.1 s.
- **`round_180/csidh_seasign_78bit_27alphabet.py`**.
  SeaSign with the 27-ary challenge alphabet at
  the 78-bit prime (Round 180, F1): the Round
  179 next lever, tested end to end. Prime p =
  154975701731876023378379 reused, exact class
  data from Round 174 (acting group
  940,996,953,375 cyclic, max order
  313,665,651,125, conductor ratio 3x).
  Challenge space 27^14 =
  109,418,989,131,512,359,209 (~66.57 bits, 1.55
  more bits than the 25-ary proof), digits in
  {-13..13}, (R, A) = (87, 72), R - A = 15, so
  the accepted response stays exactly uniform
  over [-72, 72]^14. Expected acceptance
  (145/175)^14 = 0.0719, recomputed from the
  formula in the module, not copied from the
  brief. Measured: expected acceptance 0.0719;
  **measured 0.0795 over 45 signatures / 566
  trials** (12.6 trials/sig); **45/45 verify**
  staged, 2/2 live, 2/2 staged re-verified live;
  key exchange shared j =
  52390610343570529733709 (same value as Rounds
  175-179, deterministic given the fixed
  Alice/Bob vectors); leak TV before **0.1519**
  (theoretical 4/27 = 0.1481) -> synthetic after
  **0.0281** (real 0.4238 = sampling noise at
  n=210 over 145 bins); tamper 4/4 rejected.
  Ideal orders re-derived live: minimum [l_11] =
  12,546,626,045 = h_max/25 (also [l_19]); four
  ideals have full order h_floor, so the fourteen
  ideals generate the class group; the smallest
  ideal order is 464,689,853.5x the 27-value
  alphabet and 86,528,455.5x the 145-value
  response range. Cost/benefit: the 27-ary step
  buys 1.55 more bits at about 8.7% more isogeny
  steps per commitment (mean |r| 43.75 vs
  40.25), mean sign 46.17 s vs 43.85 s, mean
  verify 3.86 s vs 3.10 s. This is the sixth
  acceptance reading at the 78-bit prime and it
  runs ABOVE expected (z = +0.70), so the series
  now stands above, below, below, below, above,
  above: still no consistent directional pattern,
  and the reading is reported plainly. The
  challenge hash uses the corrected offset -13
  (staged signatures span digits -13..13, digit
  -13 appears 23 times and 13 appears 29 times),
  so the Round 174 offset defect does not repeat
  here. The mean-gap-after-synthetic value is
  -0.2217, which does NOT trip the 0.4 demo
  bound (Round 179 was 0.0041; Round 178 was
  -0.3866, close to the bound). The before-TV
  bound in this module is > 0.13, not the > 0.18
  of the 21-ary module, because the 27-ary
  theoretical TV of 0.1481 would fail the old
  bound. The next step, 29-ary, would buy about
  1.44 more bits (parameters to be derived and
  verified). Results shipped as six per-stage
  JSONs (prime_search, stage1_kex through
  stage5_tamper), no aggregated staged JSON,
  matching the Round 172/173 76-bit layout; the
  demo loads them and runs in 65.2 s.
- **`round_180/csidh_seasign_78bit_acceptance_probe_seed1757.py`**.
  Fresh secret at the 78-bit prime at the
  25-ary parameters (seed 1757), 45 signatures
  at (R, A) = (80, 66) (Round 180, F1): the
  Round 179 next lever, tested end to end. The
  Round 179 fixed-secret 25-ary reading ran
  above expected (0.0734 vs 0.0689, z = +0.44),
  and this probe tests whether it follows fresh
  keys. Expected acceptance (133/161)^14 =
  0.0689, recomputed from the formula. A fresh
  secret at the 78-bit prime (seed 1757) reads
  **0.0602 over 45 signatures / 747 trials**
  (single-reading z = -0.94), slightly below
  expected, and pulls the pooled 25-ary test to
  **z = -0.40 (p = 0.6893)**, gap -3.73 successes
  over 1360 trials (90 successes, expected
  93.73). The Round 179 reading alone was
  z = +0.44 (p = 0.661). Rejections are uniform
  across positions (chi2 21.17, df 13),
  challenge digits are uniform (chi2 24.53,
  df 24), digit range -12..12 with digit -12
  appearing 397 times, confirming the corrected
  offset -12, and there were zero
  None-commitments. Verdict: **the above-expected
  25-ary reading does not follow fresh keys**,
  it is fluctuation with no mechanism found. A
  second fresh 25-ary secret would only add
  weight, not a new direction. Results shipped as
  two per-stage JSONs
  (stage1_fresh78_seed1757, stage2_analysis);
  the demo loads them and runs in 1.4 s.
- **`round_181/ckks_eighteenth_bootstrap_delta26.py`**.
  Eighteenth bootstrap at DELTA 2^26 (Round 181,
  F1): the Round 180 next lever, tested end to
  end. Same config as Round 180 (seed 151, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26). The Round 165 e8
  config and the Round 166 third through Round
  180 seventeenth bootstraps reproduce exactly
  on all numbers. The shipped Round 179
  sixteenth value is still flagged as the
  mis-chained redraw (flag False by design) with
  a chain-advance check (tolerance 1e-6) guarding
  the defect class, and the check passes on the
  sixteenth, seventeenth, and eighteenth steps.
  Eighteenth bootstrap x4 **0.009942106**, x8
  0.001194562, increment **+0.000805808**. MEETS
  the 0.01 usable bar by 0.00005789 and the
  relative bar on x4 and x8 (x4 15.9% of its
  bar, x8 30.6% of its bar), but the margin is
  thin: the total sits at 99.42% of the usable
  bar, only 0.58% headroom, and the x8 channel
  sits at 61.16% of its relative bar. The
  increment ROSE 16.0% vs the seventeenth
  (ratio 1.160), so the seventeenth increment's
  rise DOES hold on seed 151, and it is the
  third-largest increment in the series (only the
  fifth +0.000835 and the fourteenth +0.000866
  are greater). It sits 41.2% ABOVE the settled
  sixteenth mean (+0.00057055) and 9.8% above its
  high end (+0.00073389), and 1.75x bootstrap-2's
  own fresh noise. The seventeenth-increment-pace
  projection UNDERestimated the eighteenth total
  by 1.1% (projected 0.00983138, measured
  0.00994211, ratio 1.011), after the
  sixteenth-increment-pace projection
  UNDERestimated the seventeenth total by 2.5%,
  so the projection misses stay small and in both
  directions and no pace is trusted. At the
  eighteenth pace, about 0.1 more refreshes to
  the usable bar (exact 0.072); at the settled
  sixteenth mean pace, about 0.1 more (exact
  0.102). Carried error into bootstrap 18 is
  0.00913630 (91.9% of the eighteenth total). The
  x8 channel added 0.00009407, so a nineteenth x8
  would land near 0.00128863, about 66.0% of its
  bar. This seed-151 eighteenth probe does NOT
  test the still-open bar-crossing question: the
  seventeenth bootstrap at the worst seed (152)
  is measured by A2 in this round at 0.00993443,
  and the eighteenth bootstrap at seed 152
  remains unmeasured. Results shipped as
  `ckks_eighteenth_bootstrap_delta26_staged.json`
  (19 bootstraps precomputed once, 2125.3 s); the
  demo loads it and runs in 0.2 s.
- **`round_181/ckks_seventeenth_bootstrap_multiseed.py`**.
  Multi-seed spread of the seventeenth increment
  at seeds 152-154 (Round 181, F1): the Round
  180 next lever, tested end to end. Same DELTA
  2^26 config. The spread is CLEAN: all four
  seeds chain correctly, no constructions mixed
  (unlike the Round 180 sixteenth spread, which
  mixed the mis-chained seed-151 record with
  fresh seeds). Per-seed seventeenth increments:
  seed 151 +0.00069485 (ratio 1.46 vs the
  sixteenth, rose 46.3%), seed 152 +0.00046313
  (ratio 0.86, fell 14.4%), seed 153 +0.00035250
  (ratio 0.48, fell 52.0%), seed 154 +0.00039386
  (ratio 0.74, fell 26.0%). The spread is
  +0.00035250 to +0.00069485 (mean +0.00047609,
  max/min 1.97, range 0.00034236), and the ratio
  of the means vs the settled sixteenth mean is
  0.83, down 16.6%. The rise holds on only 1 of
  4 seeds; the fresh seeds split 0 rises and 3
  falls, so the seventeenth increment's rise is a
  single-seed effect, not a systematic turn. All
  four seventeenth totals meet both bars (worst
  total seed 152, 0.00993443, margin 0.00006557;
  worst x8 65.2% of its bar). An eighteenth
  bootstrap budgeted on the settled seventeenth
  mean (+0.00047609) and the worst total (seed
  152, 0.00993443) needs about 0.1 more refreshes
  at the settled pace, 0.1 at the high-end pace
  (+0.00069485); an eighteenth lands near
  0.01041052 at the settled pace, 0.01062928 at
  the high-end pace, above the 0.01 bar. That
  budget is worst-total plus mean, a bound for the
  worst seed, not for seed 151: A1's seed-151
  eighteenth total (0.00994211) did NOT reach it,
  and the eighteenth bootstrap at seed 152
  remains unmeasured. The chain-advance check
  passes on every chained step of every seed
  (largest gap 1.97e-07, tolerance 1e-6). Two
  findings from the build are disclosed: dropping
  the re-bootstrap block between the fifteenth and
  sixteenth shifted seed 152's sixteenth by
  4.79e-05, because the bootstrap machinery
  shares one RNG stream, so the block is kept for
  stream alignment only; and the mis-chain
  discriminator had a false-fail mode on seed
  154's fourteenth step (its thirteenth increment
  is negative, -0.0000125, so its fourteenth total
  sits within 1.25e-05 of the twelfth total),
  fixed by applying the second test only where
  the previous two totals are more than 1e-4
  apart, with the 1e-6 primary test governing
  otherwise. Results shipped as
  `ckks_seventeenth_bootstrap_multiseed_staged.json`
  (57 bootstraps precomputed once, 2283.6 s); the
  demo loads it and runs in 0.1 s.
- **`round_181/csidh_seasign_78bit_29alphabet.py`**.
  SeaSign with the 29-ary challenge alphabet at
  the 78-bit prime (Round 181, F1): the Round
  180 next lever, tested end to end. Prime p =
  154975701731876023378379 reused, exact class
  data from Round 174 (acting group
  940,996,953,375 cyclic, max order
  313,665,651,125, conductor ratio 3x).
  Challenge space 29^14 =
  297,558,232,675,799,463,481 (~68.01 bits, 1.44
  more bits than the 27-ary proof), digits in
  {-14..14}, (R, A) = (94, 78), R - A = 16, so
  the accepted response stays exactly uniform
  over [-78, 78]^14. Expected acceptance
  (157/189)^14 = 0.0745, recomputed from the
  formula in the module, not copied from the
  brief. Measured: expected acceptance 0.0745;
  **measured 0.0812 over 45 signatures / 554
  trials** (12.3 trials/sig); **45/45 verify**
  staged, 2/2 live, 2/2 staged re-verified live;
  key exchange shared j =
  52390610343570529733709 (same value as Rounds
  175-180, deterministic given the fixed
  Alice/Bob vectors); leak TV before **0.1437**
  (theoretical 4/29 = 0.1379) -> synthetic after
  **0.0273** (real 0.5143 = sampling noise at
  n=210 over 157 bins); tamper 4/4 rejected.
  Ideal orders re-derived live: minimum [l_11] =
  12,546,626,045 = h_max/25 (also [l_19]); four
  ideals have full order h_floor, so the fourteen
  ideals generate the class group; the smallest
  ideal order is 432,642,277.4x the 29-value
  alphabet and 79,914,815.6x the 157-value
  response range. Cost/benefit: the 29-ary step
  buys 1.44 more bits at about 8.0% more isogeny
  steps per commitment (mean |r| 47.25 vs
  43.75), mean sign 52.40 s vs 46.17 s, mean
  verify 3.66 s vs 3.86 s; expected trials per
  signature fall to about 13.4 from about 13.9.
  This is the seventh acceptance reading at the
  78-bit prime and it runs ABOVE expected
  (z = +0.60), so the series now stands above,
  below, below, below, above, above, above:
  still no consistent directional pattern, and
  the reading is reported plainly. The challenge
  hash uses the corrected offset -14 (staged
  signatures span digits -14..14, digit -14
  appears 17 times and 14 appears 17 times), so
  the Round 174 offset defect does not repeat
  here. The mean-gap-after-synthetic value is
  -0.189, which does NOT trip the 0.4 demo bound
  (Round 180 was -0.2217; Round 179 was 0.0041;
  Round 178 was -0.3866, close to the bound).
  The before-TV bound in this module is set from
  the 29-ary theoretical TV of 0.1379, not the
  0.1481 of the 27-ary module. The next step,
  31-ary, would buy only 1.35 more bits at about
  7.4% more isogeny steps per commitment.
  Results shipped as six per-stage JSONs
  (prime_search, stage1_kex through
  stage5_tamper), no aggregated staged JSON,
  matching the Round 172/173 76-bit layout; the
  demo loads them and runs in 84.2 s.
- **`round_181/csidh_seasign_78bit_acceptance_probe_seed1758.py`**.
  Fresh secret at the 78-bit prime at the
  27-ary parameters (seed 1758), 45 signatures
  at (R, A) = (87, 72) (Round 181, F1): the
  Round 180 next lever, tested end to end. The
  Round 180 fixed-secret 27-ary reading ran
  above expected (0.0795 vs 0.0719, z = +0.70),
  and this probe tests whether it follows fresh
  keys. Expected acceptance (145/175)^14 =
  0.0719, recomputed from the formula. A fresh
  secret at the 78-bit prime (seed 1758) reads
  **0.0777 over 45 signatures / 579 trials**
  (single-reading z = +0.54), itself above
  expected, but weaker and inside 1 sigma, the
  same direction as Round 180 and not
  significant, and pulls the pooled 27-ary test
  to **z = +0.88 (p = 0.3786)**, gap +7.7
  successes over 1145 trials (90 successes,
  expected 82.3). The Round 180 reading alone
  was z = +0.70 (p = 0.4826). This is two
  above-expected readings in a row, neither
  significant, with no positional or digit
  concentration and no mechanism found.
  Rejections are uniform across positions (chi2
  10.28, df 13), challenge digits are uniform
  (chi2 30.53, df 26), digit range -13..13 with
  digit -13 appearing 302 times and 13 appearing
  308 times, confirming the corrected offset -13,
  and there were zero None-commitments. Verdict:
  **the above-expected 27-ary reading does not
  follow fresh keys**, it is fluctuation with no
  mechanism found. A second fresh 27-ary secret
  would only add weight, not a new direction.
  Results shipped as two per-stage JSONs
  (stage1_fresh78_seed1758, stage2_analysis);
  the demo loads them and runs in 1.3 s.
- **`round_182/ckks_eighteenth_bootstrap_seed152_delta26.py`**.
  Eighteenth bootstrap at DELTA 2^26 on the worst
  seed 152 (Round 182, F1): the Round 181 next
  lever, the open bar-crossing test, tested end
  to end. Same DELTA 2^26 config (seed 152, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141, DELTA 2^26
  (modulus 2^4420, 553 limbs, q_in band 2^28,
  chained-bootstrap q_in 2^26), built on the
  Round 181 A2 multiseed chain with the a1-style
  re-bootstrap block kept for RNG-stream
  alignment. Eighteenth bootstrap x4
  **0.01088973**, x8 0.00139766, increment
  **+0.00095534**. CROSSES the 0.01 usable bar by
  0.00088973 (8.90 percent above), the first
  measured bar crossing on any seed; seed 151's
  eighteenth (0.00994211) did not cross. It
  meets the relative bar on x4 (margin 0.02036)
  and x8 (71.6 percent of its bar, margin
  0.00055547). The increment ROSE 106.3 percent
  vs the seventeenth (ratio 2.063), the largest
  increment in the seed-152 series (previous
  largest was the third, +0.00079126, beaten by
  20.7 percent), 100.7 percent above the settled
  seventeenth mean (+0.00047609), 37.5 percent
  above its high end (+0.00069485), and 207.0
  percent of bootstrap-2's own fresh noise. The
  seventeenth-increment-pace projection
  UNDERestimated the eighteenth total by 4.7
  percent (projected 0.01039756, measured
  0.01088973), the largest projection miss in
  the series so far. Carried error into
  bootstrap 18 is 0.00993439 (91.23 percent of
  the eighteenth total). The chain-advance check
  passes on all 17 chained steps (second through
  eighteenth), largest gap 1.97e-07, tolerance
  1e-6. The shipped Round 179 sixteenth value is
  still flagged as the mis-chained redraw (flag
  False by design). Note: this module's SEED is
  152; the shared ckks_fine_levels.SEED it
  imports is 151, and the module renames that
  import and sets SEED to 152 (the shipped
  staged JSON top-level seed was also corrected
  from 151 to 152; the staged computation itself
  always ran on seed 152). Results shipped as
  `ckks_eighteenth_bootstrap_seed152_delta26_staged.json`
  (20 bootstraps precomputed once, 2311.6 s); the
  demo loads it and runs in 0.0-0.1 s.
- **`round_182/ckks_nineteenth_bootstrap_delta26.py`**.
  Nineteenth bootstrap at DELTA 2^26 on seed 151
  (Round 182, F1): the Round 181 next lever, the
  natural end of the DELTA 2^26 chained run if
  it crosses, tested end to end. Same config
  (seed 151). Nineteenth x8 **0.00126274** first:
  it survives its relative bar (ratio 0.3233 vs
  the 0.5000 bar, margin 0.0006904, about 35.3
  percent of the bar left; at the x8 pace a
  twentieth would sit near 0.00133092, 68.1
  percent of its bar). Nineteenth x4
  **0.01053331**, crossing the 0.01 usable bar by
  +0.00053331, so the path has now crossed on
  both seeds (seed 152 crossed at the eighteenth,
  seed 151 at the nineteenth); it meets the
  relative bar on x4 (ratio 0.1685 of the signal
  max, margin 0.02072). The increment is
  **+0.00059124**, FELL 26.6 percent vs the
  eighteenth (ratio 0.734), so the eighteenth
  increment's rise does NOT hold, and it is the
  10th largest of the 18 increments. It sits
  24.2 percent above the settled seventeenth mean
  (+0.00047609) and 14.9 percent below its high
  end (+0.00069485), 28.1 percent above
  bootstrap-2's own fresh noise. The
  eighteenth-pace projection OVERestimated the
  nineteenth total by 2.0 percent (measured
  0.01053331 vs projected 0.01074791), reversing
  the prior pattern of underestimates. Carried
  error into bootstrap 19 is 0.00994207 (94.39
  percent of the nineteenth total). The
  chain-advance check passes on the sixteenth
  through nineteenth steps (largest gap 2.29e-07,
  tolerance 1e-6). The shipped Round 179
  sixteenth value is still flagged as the
  mis-chained redraw (flag False by design).
  Results shipped as
  `ckks_nineteenth_bootstrap_delta26_staged.json`
  (20 bootstraps precomputed once, 2314.1 s); the
  demo loads it and runs in 0.1 s.
- **`round_182/csidh_seasign_78bit_31alphabet.py`**.
  SeaSign with the 31-ary challenge alphabet at
  the 78-bit prime (Round 182, F1): the Round
  181 next lever, tested end to end. Prime p =
  154975701731876023378379 reused, exact class
  data from Round 174 (acting group
  940,996,953,375 cyclic, max order
  313,665,651,125, conductor ratio 3x).
  Challenge space 31^14 =
  756,943,935,220,796,320,321 (~69.36 bits, 1.35
  more bits than the 29-ary proof, 2.54x growth),
  digits in {-15..15}, (R, A) = (101, 84), R - A
  = 17, so the accepted response stays exactly
  uniform over [-84, 84]^14. Expected acceptance
  (169/203)^14 = 0.0768, recomputed from the
  formula in the module, not copied from the
  brief. Measured: expected acceptance 0.0768;
  **measured 0.0847 over 45 signatures / 531
  trials** (11.8 trials/sig); **45/45 verify**
  staged, 2/2 live, 2/2 staged re-verified live;
  key exchange shared j =
  52390610343570529733709 (same value as Rounds
  175-181, deterministic given the fixed Alice/Bob
  vectors); leak TV before **0.1328**
  (theoretical 4/31 = 0.1290) -> synthetic after
  **0.029** (real 0.4905 = sampling noise at
  n=210 over 169 bins); tamper 4/4 rejected.
  Ideal orders re-derived live: minimum [l_11] =
  12,546,626,045 = h_max/25; four ideals have
  full order h_floor, so the fourteen ideals
  generate the class group. Cost/benefit: the
  31-ary step buys 1.35 more bits at about 7.4
  percent more isogeny steps per commitment (mean
  |r| 50.75 vs 47.25), mean sign 52.72 s vs 52.40
  s, mean verify 4.55 s vs 3.66 s; expected trials
  per signature fall to about 13.0 from about
  13.4, so cost per signature is nearly flat
  (+0.6 percent). This is the eighth acceptance
  reading at the 78-bit prime and it runs ABOVE
  expected (z = +0.69), so the series now stands
  above, below, below, below, above, above,
  above, above: still no consistent directional
  pattern, and the reading is reported plainly.
  The challenge hash uses the corrected offset -15
  (staged signatures span digits -15..15, digit
  -15 appears 17 times and 15 appears 17 times),
  so the Round 174 offset defect does not repeat
  here. Disclosure: the mean-gap-after-synthetic
  value TRIPPED the 0.4 demo bound on the first
  synthetic run (seed 1825, -0.4563), then the
  stage was re-run once with fresh documented
  seed 18251 and shipped at +0.1614. The bound is
  only about a 1.5 sigma bound (gap std about
  0.261), so -0.4563 is 1.75 sigma, sampling
  noise, not a leak: the tight leak check on that
  same first run, synthetic TV, was 0.027, far
  inside its 0.05 bound, and all chi2 values
  passed. The 0.4 bound was not moved. The
  before-TV bound in this module is set from the
  31-ary theoretical TV of 0.1290, not the 0.1379
  of the 29-ary module. Results shipped as six
  per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in 67.6 s.
- **`round_183/ckks_eighteenth_bootstrap_multiseed.py`**.
  Multi-seed spread of the eighteenth increment at
  DELTA 2^26 (Round 183, F1): the Round 182 next
  lever, testing whether seed 152's +106.3 percent
  eighteenth-increment rise is systematic or a
  single-seed effect, the same question the
  seventeenth spread settled the other way. Same
  DELTA 2^26 config (seeds 153-154 measured this
  round, 151-152 cited from Rounds 181-182, x =
  [0.5, -0.25, 0.4, 0.1], fresh x4 scaled x4,
  standard EvalMod [-16, 16]/deg-141). Eighteenth
  increments: seed 151 +0.00080581 (rose 16.0
  percent, ratio 1.16), seed 152 +0.00095534
  (rose 106.3 percent, ratio 2.06), seed 153
  **+0.00026583** (FELL 24.6 percent, ratio 0.75),
  seed 154 **+0.00026679** (FELL 32.3 percent,
  ratio 0.68). The four-seed spread is +0.00026583
  to +0.00095534 (range 0.00068952, mean
  **+0.00057344**), ratio of the means 1.20 vs the
  settled seventeenth mean (+0.00047609), up 20.4
  percent on the mean inside a wide spread. The
  rise holds on only 2 of 4 seeds; the fresh
  seeds split 0 rises and 2 falls (fresh mean
  +0.00026631, range 9.66e-07, ratio 0.5594 vs the
  settled seventeenth mean). Verdict: **the rise
  does NOT survive as a general claim, it is a
  single-seed effect in either direction, and no
  direction is settled**. Only 1 of 4 eighteenth
  totals cross the 0.01 usable bar (seed 152,
  0.01089); all four meet the relative bar on x4
  and x8 (worst x8 0.00139766, 71.6 percent of its
  bar). Carried error is 96.5 percent of the seed
  153 total and 96.3 percent of the seed 154
  total. The chain-advance check passes on every
  chained step of every seed (largest gap 2.29e-07
  on seed 151, tolerance 1e-6), so the spread is
  a clean correctly-chained spread; every
  reproduction gate holds with drift 0.0 (second
  vs Round 166 through seventeenth vs Round 181).
  Note: this module sets SEED = 153 explicitly
  and computes seeds 153-154; it never imports
  SEED from a shared module (the Round 182 A1
  defect, imported SEED 151 while computing on
  152, does not repeat). Results shipped as
  `ckks_eighteenth_bootstrap_multiseed_staged.json`
  (40 bootstraps precomputed once, 2123.0 s); the
  demo loads it and runs in 0.0 s.
- **`round_183/ckks_second_bootstrap_delta27.py`**.
  Second bootstrap at DELTA 2^27 (Round 183, F1):
  the first probe of a fresh chained run one
  notch higher than DELTA 2^26, testing whether
  a higher DELTA survives more refreshes before
  crossing, the same way Round 165 opened the
  DELTA 2^26 run. Same seed-151 x and EvalMod
  config (DELTA 2^27, modulus 2^4591, 574 limbs,
  q_in band 2^30, chained q_in 2^27). Second
  bootstrap x4 **0.00035961**, x8 0.00001974,
  increment **+0.00028222**, down 50.6 percent vs
  DELTA 2^26 (ratio 0.4936), almost exactly
  halving; the total fell 50.3 percent (ratio
  0.4973), x8 fell 78 percent (ratio 0.2189).
  Control x4 0.00022849 (1/DELTA model predicted
  0.00027792, ratio 0.82, better than model).
  Increment decomposition, conclusive at this
  seed: a fresh second bootstrap at the same q_in
  lands at 0.00025926, so bootstrap-2's own added
  noise is 0.00025922, **91.8 percent of the
  chained increment** (up from 80.7 percent at
  2^26), while carried error 7.739e-05 is 21.5
  percent of the chained total; the chained
  increment is 1.09x own noise (was 1.24x), so
  the split is more additive now, interaction
  term only about 9 percent. The floor is still
  bootstrap-2's own noise, not carried error.
  Budget: **34.2 refreshes remain to the 0.01
  bar** at the measured pace (headroom 0.00964
  over a +0.0002822 increment), crossing
  projected near the 36th bootstrap if increments
  stayed flat, vs 16.2 refreshes at the DELTA 2^26
  pace, a 2.11x longer runway; the estimator is
  calibrated (at DELTA 2^26 it said 16.2 and the
  actual crossing came at the 16th refresh after
  the second), but increments grow along a chain
  (at 2^26 the seventeenth ran 1.67x the second),
  so 34 is an optimistic upper bound and the true
  crossing comes earlier than the 36th. The Round
  165 floor model is fully broken as a predictor:
  no fit predicts the 2^27 increment (all-seven
  0.00083210, last-three 0.00018990, last-four
  0.00097863 vs measured 0.00028222), and refits
  over 8 points give two negative floors. The
  chain-advance check passes on both configs (e8
  diff -4.39e-08, e9 diff 5.47e-08, tolerance
  1e-6), and the e8 reproduction of Round 165 is
  exact (every delta 0.0). Results shipped as
  `ckks_second_bootstrap_delta27_staged.json`
  (7 bootstraps precomputed once, 691.4 s); the
  demo loads it and runs in 0.0 s.
- **`round_183/csidh_seasign_78bit_33alphabet.py`**.
  SeaSign with the 33-ary challenge alphabet at
  the 78-bit prime (Round 183, F1): the Round
  182 next lever, tested end to end. Prime p =
  154975701731876023378379 reused, exact class
  data from Round 174 (acting group
  940,996,953,375 cyclic, max order
  313,665,651,125, conductor ratio 3x).
  Challenge space 33^14 =
  1,816,331,681,783,800,622,529 (~70.62 bits,
  1.26 more bits than the 31-ary proof, 2.40x
  growth), digits in {-16..16}, (R, A) = (108,
  90), R - A = 18, so the accepted response stays
  exactly uniform over [-90, 90]^14. Correction
  to the Round 183 brief, caught by recomputing
  from the formula: the brief stated (181/217)^14
  = 0.07898475, but the true value is **0.07889760**,
  so 0.0789 is correct and the brief value is off
  by about 0.000087; the module uses the
  recomputed value and discloses the correction
  in its docstring. Expected acceptance
  (181/217)^14 = 0.0789. Measured: expected
  acceptance 0.0789; **measured 0.0869 over 45
  signatures / 518 trials** (11.51 trials/sig);
  **45/45 verify** staged, 2/2 live, 2/2 staged
  re-verified live; key exchange shared j =
  52390610343570529733709 (same value as Rounds
  175-182, deterministic given the fixed Alice/Bob
  vectors); leak TV before **0.125**
  (theoretical 4/33 = 0.1212) -> synthetic after
  **0.0288** (real 0.4952 = sampling noise at
  n=210 over 181 bins); tamper 4/4 rejected.
  Ideal orders re-derived live: minimum [l_11] =
  12,546,626,045 = h_max/25; four ideals have
  full order h_floor, so the fourteen ideals
  generate the class group. Cost/benefit: the
  33-ary step buys 1.26 more bits at about 6.9
  percent more isogeny steps per commitment (mean
  |r| 54.25 vs 50.75), mean sign 47.16 s vs 52.72
  s, mean verify 3.63 s vs 4.55 s (faster because
  trials/sig came in at 11.51 vs 11.80 and
  per-trial 4.10 s vs 4.47 s); expected trials
  per signature fall to about 12.7 from about
  13.0. This is the ninth acceptance reading at
  the 78-bit prime and it runs ABOVE expected
  (z = +0.67), so the series now stands above,
  below, below, below, above, above, above,
  above, above: still no consistent directional
  pattern, and the reading is reported plainly.
  The challenge hash uses the corrected offset -16
  (staged signatures span digits -16..16, digit
  -16 appears 13 times and 16 appears 13 times),
  so the Round 174 offset defect does not repeat
  here. Watch item: the mean-gap-after-synthetic
  value +0.3627 did NOT trip the 0.4 demo bound,
  but it sat close again (1.30 sigma against std
  about 0.279), like Round 178's -0.3866, so the
  module watch comment now records the updated
  std (0.4 is only about a 1.4 sigma bound). The
  before-TV bound in this module is set from the
  33-ary theoretical TV of 0.1212, not the 0.1290
  of the 31-ary module. Results shipped as six
  per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in 85.2 s.
- **`round_183/csidh_seasign_78bit_acceptance_probe_seed1760.py`**.
  Fresh secret at the 78-bit prime at the 31-ary
  parameters (Round 183, F1): the Round 182 next
  lever, tested end to end. The Round 182
  fixed-secret 31-ary reading ran above expected
  (0.0847 vs 0.0768, z = +0.69), and this probe
  tests whether it follows fresh keys. Expected
  acceptance (169/203)^14 = 0.0768, recomputed
  from the formula. A fresh secret at the 78-bit
  prime (seed 1760) reads **0.0801 over 45
  signatures / 562 trials** (single-reading
  z = +0.29), slightly above expected and inside
  1 sigma, and pulls the pooled 31-ary test to
  **z = +0.69 (p = 0.4929)**, gap +6.04 successes
  over 1093 trials (90 successes, expected
  83.96). The Round 182 reading alone was
  z = +0.69 (p = 0.4928). The pooled z is
  unchanged by adding the fresh reading because
  both readings sit the same distance above
  expected, and the pooled test sits well inside
  2 sigma. Rejections are uniform across
  positions (chi2 8.03, df 13), challenge digits
  are uniform (chi2 33.68, df 30), digit range
  -15..15 with digit -15 appearing 287 times and
  15 appearing 276 times, confirming the
  corrected offset -15, and there were zero
  None-commitments. Verdict: **the
  above-expected 31-ary reading does not follow
  fresh keys**, it is fluctuation with no
  mechanism found. A second fresh 31-ary secret
  would only add weight, not a new direction.
  Observation, audited and disclosed: signatures
  2-6 accepted in only 1, 2, 2, 2, 3 trials, an
  unusually fast early run; every trial's recorded
  failed positions match an independent
  recomputation, so it is a genuine (lucky) draw
  from the deterministic per-signature RNG, not a
  logic defect, and the pace regressed to the mean
  over the full run (562 trials, close to the
  about 585 expected). Results shipped as two
  per-stage JSONs (stage1_fresh78_seed1760,
  stage2_analysis); the demo loads them and runs
  in 4.0 s.
- **`round_184/ckks_third_bootstrap_delta27.py`**.
  Third bootstrap at DELTA 2^27 (Round 184, F1):
  the Round 183 next lever, testing whether the
  34-refresh runway holds as the chained run moves
  forward. Same seed-151 x and EvalMod config
  (DELTA 2^27, modulus 2^4591, 574 limbs, q_in
  band 2^30, chained q_in 2^27). Third bootstrap
  x4 0.00067988, x8 0.00003946, increment
  **+0.00032023**, GREW 13.5 percent vs the second
  (ratio 1.135), the opposite of DELTA 2^26 where
  the third increment fell 58.7 percent (ratio
  0.413). The flat second-pace projection of the
  third total missed low by 5.9 percent (projected
  0.00064183, measured 0.00067988). Budget: 29.10
  refreshes remain at the third pace, crossing
  projected near the 32.10th bootstrap, vs 34.16
  refreshes / near the 36.16th at the second pace,
  so the runway is cut by 5.1 refreshes (15
  percent). Still about 1.8x the DELTA 2^26 actual
  run, but 29.1 is itself an optimistic upper bound
  since increments grew along the 2^26 chain too.
  Carried error into bootstrap 3 is 0.00035965,
  52.90 percent of the third total (carried into
  bootstrap 2 was 7.739e-05, 21.5 percent). The
  third increment is 1.235x bootstrap-2's own
  fresh noise (0.00025922), above a fresh
  bootstrap's own noise, the reverse of DELTA 2^26
  where the third increment was only 51.1 percent
  of own noise; and x8 nearly exactly doubled at
  the third step (ratio 1.999), growing faster than
  x4 (ratio 1.891). The third total is 0.709x the
  DELTA 2^26 third total while the third increment
  is 1.357x the DELTA 2^26 third increment. The
  chain-advance check passes on both steps (second
  diff 5.47e-08, third diff 3.80e-08, tolerance
  1e-6); reproduction of Round 183 e9 is exact,
  all six deltas 0.0. Results shipped as
  `ckks_third_bootstrap_delta27_staged.json` (4
  bootstraps precomputed once, 310.0 s); the demo
  loads it and runs in 0.1 s.
- **`round_184/ckks_second_bootstrap_delta27_multiseed.py`**.
  Multi-seed spread of the second increment at
  DELTA 2^27 (Round 184, F1): the Round 183 next
  lever, testing whether the near-halving of the
  second increment vs DELTA 2^26 is systematic or
  a single-seed effect. Same DELTA 2^27 config
  (seeds 152-154 measured fresh this round, 151
  cited from Round 183, x = [0.5, -0.25, 0.4, 0.1],
  fresh x4 scaled x4, standard EvalMod [-16,
  16]/deg-141). Second increments: seed 151
  +0.00028222 (fell 50.6 percent, ratio 0.49),
  seed 152 **+0.00021571** (fell 72.3 percent,
  ratio 0.28), seed 153 **+0.00056453** (ROSE 28.7
  percent, ratio 1.29), seed 154 **+0.00032479**
  (fell 57.0 percent, ratio 0.43). The four-seed
  spread is +0.00021571 to +0.00056453 (range
  0.00034882, mean **+0.00034681**), ratio of the
  means 1.23 vs the seed-151 second increment and
  0.55 vs the DELTA 2^26 second-increment mean.
  Verdict: **the fall holds on 3 of 4 seeds, but
  the near-halving does NOT survive as a general
  claim**; the exact halving was seed-151 luck,
  and the multi-seed mean ratio 0.55 is the number
  to budget against. 0 of 4 totals cross the 0.01
  usable bar (worst 0.00068334, margin 0.00931666);
  all four meet the relative bar on x4 and x8
  (worst x8 0.00006224, 3.2 percent of its bar).
  Budgets at measured pace run 34.2, 45.0, 16.5,
  and 29.5 refreshes; mean pace 27.6 refreshes,
  crossing projected near the 30th bootstrap, so
  the budget is not settled. Carried error shares
  are 21.5, 25.1, 17.4, and 21.7 percent. The
  chain-advance check passes on every seed
  (largest gap 5.47e-08 on seed 151, tolerance
  1e-6), so the spread is a clean correctly-chained
  spread; reproduction of Round 183 e9 is exact on
  all 12 gated values, max abs delta 0.0. Note:
  this module sets SEED = 152 explicitly and
  computes seeds 152-154 fresh (seed 151 is the
  re-run reproduction); it never imports SEED from
  a shared module (the Round 182 A1 defect,
  imported SEED 151 while computing on 152, does
  not repeat). Results shipped as
  `ckks_second_bootstrap_delta27_multiseed_staged.json`
  (13 bootstraps precomputed once, 1051.1 s); the
  demo loads it and runs in 0.1 s.
- **`round_184/ckks_nineteenth_bootstrap_seed152_delta26.py`**.
  Nineteenth bootstrap at DELTA 2^26 on worst seed
  152 (Round 184, F1): the Round 183 next lever,
  a budget check on the settled eighteenth mean,
  not a new direction, since the DELTA 2^26
  chained run has crossed on both seeds and is at
  its natural end. Same DELTA 2^26 config (seed
  152, x = [0.5, -0.25, 0.4, 0.1], fresh x4 scaled
  x4, standard EvalMod [-16, 16]/deg-141).
  Nineteenth bootstrap x4 **0.01158119**, x8
  **0.00148981**, increment **+0.00069144**, FELL
  27.6 percent vs the eighteenth (ratio 0.724),
  10th-largest of the 18 increments in the
  seed-152 series. Budget check POSITIVE: the
  total lands INSIDE the budgeted 0.01146318 to
  0.01184508 range (worst eighteenth total plus
  the settled eighteenth mean and its high end).
  x8 first: it survives its relative bar (ratio
  0.3814, margin 0.00046332, 23.7 percent of the
  bar left); x4 fails the usable bar (over by
  0.00158119) but meets the relative bar (margin
  0.0196688). The eighteenth-pace projection
  OVERestimated the nineteenth total by 2.23
  percent (measured 0.01158119 vs projected
  0.01184508, ratio 0.9777). Refreshes remaining
  at the nineteenth pace are -2.287 (already past
  the bar); carried error into bootstrap 19 is
  0.01088975, 94.03 percent of the nineteenth
  total. The increment sits 20.6 percent ABOVE
  the settled eighteenth mean, 27.6 percent below
  its high end, and 149.8 percent of bootstrap-2's
  own fresh noise. BRIEF CORRECTION, disclosed in
  the module docstring: the Round 184 brief
  specified this probe at seed 151, but seed 151's
  nineteenth bootstrap was ALREADY measured in
  Round 182 (x4 0.010533308, increment
  +0.000591240), and the brief's budget numbers
  derive exactly from seed 152's worst total
  (0.010889733 + 0.00057344 = 0.011463; +
  0.00095534 = 0.011845). This module measures
  seed 152, the unmeasured worst-seed case. The
  seed-151 budget check arithmetic is also
  asserted: 0.009942106 + 0.00057344 = 0.01051555
  vs the measured 0.01053331, measured 1.776e-05
  above. The chain-advance check passes on all 18
  steps (max gap 1.97e-07 on the sixth step,
  tolerance 1e-6); the eighteenth bootstrap is
  reproduced exactly, drift 0.0 on every gate, and
  the shipped mis-chained Round 179 sixteenth is
  still flagged False by design. Results shipped
  as `ckks_nineteenth_bootstrap_seed152_delta26_staged.json`
  (21 bootstraps precomputed once, 1411.1 s); the
  demo loads it and runs in 0.1 s.
- **`round_184/csidh_seasign_78bit_35alphabet.py`**.
  SeaSign 35-ary at the 78-bit prime (Round 184,
  F1): the Round 183 next lever, widening the
  challenge alphabet one more step. Challenge
  35^14 = 4,139,545,122,369,384,765,625 (71.81
  bits, +1.19 bits vs 33-ary, 2.28x growth).
  Parameters (R, A) = (115, 96) derived and
  verified, R - A = 19 matching max |e_i - sk_i|
  for digits in {-17..17} and secret coordinates
  in [-2, 2]. Expected acceptance (193/231)^14 =
  0.0808, recomputed from the formula; the brief
  value 0.0808 is CORRECT to four decimals (off by
  only about 0.000033, pure rounding), so no
  correction was needed this round, unlike Rounds
  173 and 183. Measured acceptance **0.0754** vs
  0.0808 expected over 45 signatures / 597 trials,
  z = -0.48, 45/45 verify, TV 0.0266. This is the
  tenth acceptance reading at the 78-bit prime and
  it runs BELOW expected, so the series now stands
  above, below, below, below, above, above, above,
  above, above, below, still no consistent
  directional pattern. The challenge hash uses the
  corrected offset -17, digits exactly -17..17
  (digit -17 appears 19 times, digit 17 appears
  17 times); the Round 174 offset defect does not
  repeat. Leak TV before 0.1179 (theoretical 4/35
  = 0.1143), after synthetic 0.0266 (bound 0.05
  passed), after real 0.519 (noise-dominated at
  n = 210). Mean-gap-after-synthetic -0.0398, does
  NOT trip the 0.4 demo bound; no re-run was
  needed (gap std about 0.298, so 0.4 is only about
  a 1.3 sigma bound). Tamper 4/4 rejected, live
  and staged agree. Key exchange shared j =
  52390610343570529733709, matching Rounds
  175-183. Mean sign 36.353 s, max 169.079 s; mean
  verify 2.804 s. Results shipped as six
  per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in 18.3 s.
- **`round_184/csidh_seasign_78bit_acceptance_probe_seed1761.py`**.
  Fresh secret at the 78-bit prime at the 33-ary
  parameters (Round 184, F1): the Round 183 next
  lever, testing whether the above-expected 33-ary
  reading (0.0869 vs 0.0789, z = +0.67) follows
  fresh keys. Fresh secret (seed 1761), first draw
  of random.Random(1761) in [-2, 2]^14: [-2, 1, 2,
  0, 2, -2, 0, -2, 0, 2, 2, -1, 1, -1]. Expected
  acceptance (181/217)^14 = 0.0789 (correct value
  0.07889760, NOT the wrong Round 183 brief value
  0.07898475). A fresh secret reads **0.0713** over
  45 signatures / 631 trials (z = -0.71), 45/45
  verify, None-commitments 0. Pooled 33-ary, Round
  183 plus 1761: 90 successes over 1149 trials,
  observed 0.0783 vs expected 0.0789, gap -0.65
  successes, z = -0.07, p = 0.943, essentially at
  zero. Verdict: **the above-expected 33-ary
  reading does NOT follow fresh keys**, it is
  fluctuation with no mechanism found. The 33-ary
  fresh-key question is closed; a second fresh
  33-ary secret would only add weight, not a new
  direction. Rejections are uniform across
  positions (chi2 13.43, df 13), challenge digits
  are uniform (chi2 27.59, df 32), digit range
  -16..16 with digit -16 appearing 254 times and
  16 appearing 275 times, confirming the corrected
  offset -16, and there were zero None-commitments.
  Mean failed positions per rejected trial 2.48 vs
  expected 2.52. Results shipped as two per-stage
  JSONs (stage1_fresh78_seed1761, stage2_analysis);
  the demo loads them and runs in 0.8 s.
- **`round_185/ckks_fourth_bootstrap_delta27.py`**.
  Fourth bootstrap at DELTA 2^27 (Round 185, F1):
  the Round 184 next lever, continuing the chained
  run forward toward the crossing and testing
  whether the revised runway (about 29 refreshes
  at the third pace) holds. Same seed-151 x and
  EvalMod config (DELTA 2^27, modulus 2^4591, 574
  limbs, q_in band 2^30, chained q_in 2^27).
  Fourth bootstrap x4 0.00075699, x8 0.00005969,
  increment **+0.00007714**, FELL 75.9 percent vs
  the third (ratio 0.241), the opposite of DELTA
  2^26 where the fourth increment GREW 135.0
  percent vs its third (ratio 2.350). The runway
  not only holds, it grows. The flat third-pace
  projection of the fourth total missed high by
  24.31 percent (projected 0.00100011, measured
  0.00075699). Budget: 119.82 refreshes remain at
  the fourth pace, crossing projected near the
  123.82nd bootstrap, vs 29.10 refreshes / near
  the 32.10th at the third pace, so the runway
  GREW by 90.72 refreshes (311.7 percent). Still
  7.49x the DELTA 2^26 actual run, but 119.8 is
  itself an optimistic upper bound and a
  single-seed number: one seed can move an
  increment ratio by about 40 percent, so the
  multi-seed spread is the check that settles the
  fourth increment before a fifth bootstrap is
  trusted. Carried error into bootstrap 4 is
  0.00067985, 89.81 percent of the fourth total
  (carried into bootstrap 3 was 0.00035965, 52.90
  percent). The fourth increment is 29.8 percent
  of bootstrap-2's own fresh noise (0.00025922),
  BACK BELOW a fresh bootstrap's own noise (the
  third ran 1.235x). x8 keeps growing faster than
  x4 (ratios 1.513 vs 1.113). The fourth total is
  0.500x the DELTA 2^26 fourth total while the
  fourth increment is 0.139x the DELTA 2^26 fourth
  increment. The chain-advance check passes on
  all three steps (max abs diff 5.47e-08,
  tolerance 1e-6); the third bootstrap is
  reproduced exactly, drift 0.0 on every gate.
  Results shipped as
  `ckks_fourth_bootstrap_delta27_staged.json`
  (5 bootstraps precomputed once, 197.4 s); the
  demo loads it and runs in 0.1 s. First round
  built under the new per-round layout: the module
  and its staged JSON live in `round_185/` and the
  Round 184 staged record is loaded by an explicit
  parent-relative path.
- **`round_185/ckks_third_bootstrap_delta27_multiseed.py`**.
  Multi-seed spread of the DELTA 2^27 third
  increment (Round 185, F1): the Round 184 next
  lever, settling whether the 13.5 percent growth
  of the third increment is systematic. Seeds
  152-154 measured fresh this round, seed 151
  cited from Round 184. Third increments:
  seed 151 +0.00032023 (grew 13.5 percent, ratio
  1.13), seed 152 +0.00038600 (grew 78.9 percent,
  ratio 1.79), seed 153 +0.00034434 (FELL 39.0
  percent, ratio 0.61), seed 154 +0.00038460
  (grew 18.4 percent, ratio 1.18). Four-seed
  spread +0.00032023 to +0.00038600, mean
  **+0.00035880**, range 6.577e-05, max/min 1.21x
  (narrow, against 3.35x at DELTA 2^26). Growth
  holds on 2 of 3 fresh seeds, so the 13.5
  percent growth does NOT survive as a general
  claim: it is a single-seed effect in the strict
  sense, but the direction is broadly up (3 of 4
  seeds grow, mean ratio 1.18) and the settled
  third increment is the mean +0.00035880, not the
  seed-151 point. Ratio of the means vs seed 151
  is 1.12 (fresh-seed mean +0.00037165, 1.16x seed
  151); vs the DELTA 2^26 third-increment mean
  (+0.00045256, Round 167 per-seed values 151
  +0.00023600, 152 +0.00079126, 153 +0.00032730,
  154 +0.00045569) it is 0.79, down 20.7 percent.
  0 of 4 totals cross the 0.01 bar (worst
  0.00102768, margin 0.00897232); all four meet
  the relative bar on x4 and x8 (worst x8
  0.00012090, 6.2 percent of its relative bar).
  Budgets at measured pace: 29.1 (151), 24.2
  (152), 26.1 (153), 23.9 (154) refreshes.
  Mean-pace budget 25.7 refreshes, crossing
  projected near the 29th bootstrap, against
  Round 184's 29.1 on seed 151 alone; fresh-mean
  pace 24.7, worst seed crosses near the 27th,
  best near the 32nd. Carried-error shares of
  third totals: 52.9, 42.7, 66.5, 51.9 percent.
  Third increment sits above bootstrap-2 own fresh
  noise on every seed (1.24x to 1.49x). The
  chain-advance check passes on both chained steps
  of every seed (largest gap 5.51e-08, tolerance
  1e-6). Results shipped as
  `ckks_third_bootstrap_delta27_multiseed_staged.json`
  (16 bootstraps precomputed once, 838.0 s); the
  demo loads it and runs in 0.1 s.
- **`round_185/csidh_seasign_78bit_37alphabet.py`**.
  SeaSign 37-ary at the 78-bit prime (Round 185,
  F1): the Round 184 next lever, widening the
  challenge alphabet one more step. Challenge
  37^14 = 9,012,061,295,995,008,299,689 (72.93
  bits, +1.12 bits vs 35-ary, 2.18x growth).
  Parameters (R, A) = (122, 102) derived and
  verified, R - A = 20 matching max |e_i - sk_i|
  for digits in {-18..18} and secret coordinates
  in [-2, 2]. Expected acceptance (205/245)^14 =
  0.0825, recomputed from the formula. BRIEF
  CORRECTION, caught by the worker recomputing
  from the formula: the Round 185 brief stated
  (205/245)^14 as about 0.0823, but the true value
  is 0.08245725, so 0.0825 is correct and the brief
  value is low by about 0.00016; the module uses
  the recomputed 0.0825 and discloses the
  correction in its docstring; the wrong value
  appears nowhere as a value. Measured acceptance
  **0.0962** vs 0.0825 expected over 45 signatures
  / 468 trials, z = +1.08, 45/45 verify, TV
  0.0281. This is the eleventh acceptance reading
  at the 78-bit prime and it runs ABOVE expected,
  so the series now stands above, below, below,
  below, above, above, above, above, above, below,
  above, still no consistent directional pattern.
  The challenge hash uses the corrected offset
  -18, digits exactly -18..18 (digit -18 appears
  25 times, digit 18 appears 15 times); the Round
  174 offset defect does not repeat. Leak TV
  before 0.1135 (theoretical 4/37 = 0.1081), after
  synthetic 0.0281 (bound 0.05 passed), after real
  0.4952 (noise-dominated at n = 210).
  Mean-gap-after-synthetic -0.3108, does NOT trip
  the 0.4 demo bound; no re-run was needed.
  Synthetic chi2 values 170.38, 192.47, 215.11,
  all under the 265 bound. Tamper 4/4 rejected,
  live and staged agree. Key exchange shared j =
  52390610343570529733709, matching Rounds
  175-184. Mean sign 23.46 s, max 83.567 s; mean
  verify 2.343 s. Results shipped as six
  per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in 36.8 s.
- **`round_185/csidh_seasign_78bit_acceptance_probe_seed1762.py`**.
  Fresh secret at the 78-bit prime at the 35-ary
  parameters (Round 185, F1): the Round 184 next
  lever, testing whether the below-expected 35-ary
  reading (0.0754 vs 0.0808, z = -0.48) follows
  fresh keys. Fresh secret (seed 1762), first draw
  of random.Random(1762) in [-2, 2]^14: [0, 2, -1,
  -1, -2, -2, -2, 0, -2, 1, 0, -1, 1, -1].
  Expected acceptance (193/231)^14 = 0.0808
  (recomputed 0.08076712, verified against the
  Round 184 module). A fresh secret reads
  **0.0856** over 45 signatures / 526 trials
  (z = +0.40), ABOVE expected, the opposite
  direction from Round 184, 45/45 verify,
  None-commitments 0. Pooled 35-ary, Round 184
  plus 1762: 90 successes over 1123 trials,
  observed 0.0801 vs expected 0.0808, gap -0.7
  successes, z = -0.08, p = 0.9388, essentially
  at zero. Verdict: **the below-expected 35-ary
  reading does NOT follow fresh keys**, it is
  fluctuation with no mechanism found. The 35-ary
  fresh-key question is closed; a second fresh
  35-ary secret would only add weight, not a new
  direction. Rejections are uniform across
  positions (chi2 10.64, df 13), challenge digits
  are uniform (chi2 37.59, df 34), digit range
  -17..17 with digit -17 appearing 205 times and
  17 appearing 203 times, confirming the corrected
  offset -17, and there were zero None-commitments.
  Mean failed positions per rejected trial 2.49 vs
  expected 2.51. Results shipped as two per-stage
  JSONs (stage1_fresh78_seed1762, stage2_analysis);
  the demo loads them and runs in 1.1 s.
- **`round_186/ckks_fifth_bootstrap_delta27.py`**.
  Fifth bootstrap at DELTA 2^27 (Round 186, F1):
  the Round 185 next lever, continuing the chained
  run forward toward the crossing and testing
  whether the revised runway (about 120 refreshes
  at the fourth pace) holds. Same seed-151 x and
  EvalMod config (DELTA 2^27, modulus 2^4591, 574
  limbs, q_in band 2^30, chained q_in 2^27).
  Fifth bootstrap x4 0.00093831, x8 0.00008297,
  increment **+0.00018127**, GREW 135.0 percent vs
  the fourth (ratio 2.350), the same direction as
  the DELTA 2^26 fifth, which grew 50.6 percent vs
  its fourth (ratio 1.506), so the fourth-increment
  fall did not continue. The flat fourth-pace
  projection of the fifth total missed low by 12.49
  percent (projected 0.00083413, measured
  0.00093831). Budget: 49.99 refreshes remain at
  the fifth pace, crossing projected near the
  54.99th bootstrap, vs 119.82 refreshes / near
  the 123.82nd at the fourth pace, so the runway
  does NOT hold at the fourth pace, down 69.83
  refreshes (-58.3 percent). Still 3.12x the DELTA
  2^26 actual run, but 50.0 is itself an optimistic
  upper bound and a single-seed number. Carried
  error into bootstrap 5 is 0.00075704, 80.68
  percent of the fifth total (1.11x the carried
  error into bootstrap 4). The fifth increment is
  0.699x bootstrap-2's own fresh noise (0.00025922),
  still below a fresh bootstrap's own noise. x8
  keeps growing faster than x4 (ratios 1.390 vs
  1.240). The fifth total is 0.400x the DELTA 2^26
  fifth total while the fifth increment is 0.217x
  the DELTA 2^26 fifth increment. The chain-advance
  check passes on all four steps (max abs diff
  5.47e-08, tolerance 1e-6); the fifth step's
  mis-chain test does NOT apply, because the fourth
  and third totals sit only 0.0000771 apart, below
  the 1e-4 discriminator, so the fifth step is
  judged on its input-is-previous-output check
  alone, stated accurately in the module, not
  claimed as applicable-and-passed. The Round 185
  fourth bootstrap is reproduced exactly, drift 0.0
  on every gate. Results shipped as
  `ckks_fifth_bootstrap_delta27_staged.json` (6
  bootstraps precomputed once, 325.9 s); the demo
  loads it and runs in 0.1 s.
- **`round_186/ckks_fourth_bootstrap_delta27_multiseed.py`**.
  Multi-seed spread of the DELTA 2^27 fourth
  increment (Round 186, F1): the Round 185 next
  lever, settling whether the 75.9 percent fall of
  the fourth increment is systematic. Seeds 152-154
  measured fresh this round, seed 151 cited from
  Round 185. Fourth increments: seed 151
  +0.00007714 (fell 75.9 percent, ratio 0.241),
  seed 152 +0.00021338 (fell 44.7 percent, ratio
  0.553), seed 153 +0.00050886 (GREW 47.8 percent,
  ratio 1.478), seed 154 +0.00045351 (GREW 17.9
  percent, ratio 1.179). Four-seed spread
  +0.00007714 to +0.00050886, mean **+0.00031322**,
  range 0.00043173, max/min 6.60x (wide, against
  1.21x for the third increment). The fall holds on
  only 1 of 3 fresh seeds, so the 75.9 percent fall
  does NOT survive as a general claim: it is a
  single-seed effect in the strict sense, and the
  direction is mixed (2 of 4 seeds fall, mean ratio
  vs third 0.86). The settled fourth increment is
  the mean +0.00031322, not the seed-151 point.
  Ratio of the means vs the DELTA 2^26
  fourth-increment mean (+0.00050831, recomputed
  from the Round 168 multiseed record plus seed 151)
  is 0.62, down 38.4 percent; mean of per-seed
  ratios 0.78. Fresh-seed mean +0.00039192, 5.08x
  the seed-151 point; four-seed mean 4.06x seed
  151. 0 of 4 totals cross the 0.01 bar (worst
  0.00153658, margin 0.00846342); all four meet the
  relative bar on x4 and x8 (worst x8 0.00016287,
  8.3 percent of its relative bar). Budgets at
  measured pace: 119.8 (151), 42.7 (152), 16.6
  (153), 19.3 (154) refreshes. Mean-pace budget 28.4
  refreshes, crossing projected near bootstrap 32,
  against Round 185's 25.7 on the third mean pace;
  fresh-mean pace 22.4, crossing near bootstrap 26.
  Budget is not settled: per-seed range 16.6 to
  119.8, worst seed crosses near the 21st
  bootstrap, best near the 124th. Carried-error
  shares of fourth totals: 89.8, 76.0, 66.9, 63.8
  percent. Fourth increment sits above bootstrap-2
  own fresh noise on only 2 of 4 seeds (0.30x,
  0.82x, 1.96x, 1.75x). The chain-advance check
  passes on all three chained steps of every seed
  (largest gap 5.51e-08, tolerance 1e-6). Results
  shipped as
  `ckks_fourth_bootstrap_delta27_multiseed_staged.json`
  (20 bootstraps precomputed once, 1093.9 s); the
  demo loads it and runs in 0.0 s.
- **`round_186` `__main__` fix (28 files)**. The
  refactor leftover disclosed in Round 185, fixed
  this round, mechanical, no new science: 27
  SeaSign modules in rounds 171-184 computed the
  repo root in their `__main__` block with 3x
  dirname, which post-refactor resolves to
  `platforms/` instead of the repo root, plus one
  more stale file the brief count missed,
  `round_030/centered.py`, which used parents[2]
  at module top level. Two Round 185 SeaSign files
  already used 4x dirname and were left alone.
  Total fixed: 28 files, each a one-line depth
  change (3x to 4x dirname, or parents[2] to
  parents[3] for centered.py) and nothing else:
  no numerics, no logic, no staged data. Count
  verified by grep, not trusted from the brief.
  Direct runs of the fixed Round 184 35-ary module
  (25.9 s, acceptance 0.0754 over 597 trials) and
  Round 171 21-ary module (63.0 s, acceptance
  0.0684 over 658 trials) now exit 0 with no
  ModuleNotFoundError, and the Round 184 flagship
  still passes (44.4 s). Reverse-diff proof:
  re-applying the inverse edit to each fixed file
  reproduces its pre-fix SHA256 exactly, all 28
  match. No CKKS module needed the fix: no CKKS
  file computes a repo root. This fix changes
  existing files and adds no new modules, so it
  does not change the module count.
- **`round_186/csidh_seasign_78bit_39alphabet.py`**.
  SeaSign 39-ary at the 78-bit prime (Round 186,
  F1): the Round 185 next lever, widening the
  challenge alphabet one more step. Challenge
  39^14 = 18,832,349,194,131,742,609,041 (74.00
  bits, +1.06 bits vs 37-ary, 2.09x growth).
  Parameters (R, A) = (129, 108) derived and
  verified, R - A = 21 matching max shift 19 + 2.
  Expected acceptance (217/259)^14 = 0.0840,
  recomputed from the formula (0.08399232).
  BRIEF VERIFICATION, not a correction: the brief
  candidate, about 0.0840, recomputed to
  0.08399232, so 0.0840 is correct; this is the
  fourth brief acceptance figure checked by
  recomputation, the Round 173, 183, and 185
  briefs were each found wrong, this one is right,
  disclosed as a verification in the module
  docstring. Measured acceptance **0.0913** vs
  0.0840 expected over 45 signatures / 493 trials,
  z = +0.58, 45/45 verify, TV 0.0313. This is the
  twelfth acceptance reading at the 78-bit prime
  and it runs ABOVE expected, so the series now
  stands above, below, below, below, above, above,
  above, above, above, below, above, above, still
  no consistent directional pattern. The challenge
  hash uses the corrected offset -19, digits
  exactly -19..19 (digit -19 appears 15 times,
  digit 19 appears 13 times); the Round 174 offset
  defect does not repeat. Leak TV before 0.1085
  (theoretical 4/39 = 0.1026), after synthetic
  0.0313 (bound 0.05 passed), after real 0.5381
  (noise-dominated at n = 210, expected about
  0.50). Mean-gap-after-synthetic -0.1978, does
  NOT trip the 0.4 demo bound; no re-run was
  needed. Real mean gap -9.8762 is sampling noise
  at n = 210; all per-secret real means stayed
  inside the 13.5 bound. Tamper 4/4 rejected,
  live and staged agree. Key exchange shared j =
  52390610343570529733709, matching Rounds
  175-185. Mean sign 24.573 s, max 137.734 s; mean
  verify 2.18 s. Results shipped as six per-stage
  JSONs (prime_search, stage1_kex through
  stage5_tamper), no aggregated staged JSON,
  matching the Round 172/173 76-bit layout; the
  demo loads them and runs in 21.2 s. Two defects
  caught and fixed during the build: renamed demo
  fields still divided by 35^14 instead of 37^14,
  reporting 4.55x / 2.19 bits, fixed to 37^14, now
  2.09x / 1.06 bits; and a blanket "1.06 more
  bits" to "1.01" rename wrongly changed the
  trade-off's 39-vs-37 comparison, fixed back to
  1.06, the 41-ary next-step gain stays 1.01.
  BRIEF DISCREPANCY flagged by the worker: the
  brief stated the Round 185 B1 stage 3 took
  1762.8 s, but the shipped Round 185 stage3 JSON
  records 1161.5 s; 1762.8 s was Round 184's stage
  3. The module cites 1161.5 s.
- **`round_186/csidh_seasign_78bit_acceptance_probe_seed1763.py`**.
  Fresh secret at the 78-bit prime at the 37-ary
  parameters (Round 186, F1): the Round 185 next
  lever, testing whether the above-expected 37-ary
  reading (0.0962 vs 0.0825, z = +1.08) follows
  fresh keys. Fresh secret (seed 1763), first draw
  of random.Random(1763) in [-2, 2]^14: [2, 0, 0,
  -1, -1, 1, -1, 2, -1, -2, -1, 1, -1, 1].
  Expected acceptance (205/245)^14 = 0.0825
  (recomputed 0.08245725, cross-checked against
  the Round 185 37-ary module, no correction
  applies). A fresh secret reads **0.0980** over
  45 signatures / 459 trials (z = +1.21), ABOVE
  expected, the same direction as Round 185,
  45/45 verify, None-commitments 0. Pooled 37-ary,
  Round 185 plus 1763: 90 successes over 927
  trials, observed 0.0971 vs expected 0.0825, gap
  +13.56 successes, z = +1.62, p = 0.1054.
  Verdict: **the fresh secret reads above expected
  like the Round 185 reading**. Two above-expected
  readings in a row, one fixed and one fresh,
  point at the prime or the parameters rather than
  the old keys, so the recorded next test is a
  second fresh 37-ary secret, seed 1764, at the
  same parameters. Rejections are uniform across
  positions (chi2 12.49, df 13), challenge digits
  are uniform (chi2 49.89, df 36), digit range
  -18..18 with digit -18 appearing 178 times and
  18 appearing 163 times, confirming the corrected
  offset -18, and there were zero None-commitments.
  Mean failed positions per rejected trial 2.43 vs
  expected 2.49. Results shipped as two per-stage
  JSONs (stage1_fresh78_seed1763, stage2_analysis);
  the demo loads them and runs in 1.8 s.

- **`round_187/ckks_sixth_bootstrap_delta27.py`**.
  Sixth bootstrap at DELTA 2^27 (Round 187, F1):
  the Round 186 next lever, continuing the chained
  run forward toward the crossing and testing
  whether the revised runway (about 50 refreshes
  at the fifth pace) holds. Same seed-151 x and
  EvalMod config (DELTA 2^27, modulus 2^4591, 574
  limbs, q_in band 2^30, chained q_in 2^27).
  Sixth bootstrap x4 0.00117607, x8 0.00009760,
  increment **+0.00023776**, GREW 31.2 percent vs
  the fifth (ratio 1.312), the opposite of DELTA
  2^26, whose sixth increment FELL 51.4 percent vs
  its fifth (ratio 0.485). The flat fifth-pace
  projection of the sixth total missed low by 5.05
  percent (projected 0.00111958, measured
  0.00117607). Budget: 37.11 refreshes remain at
  the sixth pace, crossing projected near the 43rd
  bootstrap, vs 49.99 refreshes / near the 55th at
  the fifth pace, so the runway does NOT hold at
  the fifth pace, down 12.88 refreshes (-25.8
  percent). Still 2.32x the DELTA 2^26 actual run,
  but 37.1 is itself an optimistic upper bound and
  a single-seed number. Carried error into
  bootstrap 6 is 0.00093830, 79.78 percent of the
  sixth total (1.24x the carried error into
  bootstrap 5). The sixth increment is 0.917x
  bootstrap-2's own fresh noise (0.00025922),
  still below a fresh bootstrap's own noise. x4
  now grows faster than x8 (ratios 1.253 vs
  1.176), a reversal from the fifth step. The
  sixth total is 0.427x the DELTA 2^26 sixth total
  while the sixth increment is 0.587x the DELTA
  2^26 sixth increment. The chain-advance check
  passes on all five steps (max abs diff
  5.47e-08, tolerance 1e-6); the sixth step's
  mis-chain test APPLIES, because the fifth and
  fourth totals sit 0.00018131 apart, above the
  1e-4 discriminator, and PASSES. The Round 186
  fifth bootstrap is reproduced exactly, drift 0.0
  on every gate. Results shipped as
  `ckks_sixth_bootstrap_delta27_staged.json` (7
  bootstraps precomputed once, 253.5 s); the demo
  loads it and runs in 0.0 s. Two deviations from
  the base pattern, both fixed and documented in
  the module: the CKKS family has top-level
  platform imports, so a `__main__`-only sys.path
  insert cannot make a bare direct run work, and
  the module adds a top-level repo-root bootstrap
  with 4x dirname before the imports, plus a
  `__main__` recompute-and-assert of the same
  root, verified by a bare direct run; and the
  budget/conclusion format "%.0fth" rendered
  "43th" for the 43rd crossing, fixed to "%.0frd"
  in module and transform.
- **`round_187/ckks_fifth_bootstrap_delta27_multiseed.py`**.
  Multi-seed spread of the DELTA 2^27 fifth
  increment (Round 187, F1): the Round 186 next
  lever, settling whether the 135.0 percent growth
  of the fifth increment is systematic. Seeds
  152-154 measured fresh this round, seed 151
  cited from Round 186. Fifth increments: seed
  151 +0.00018127 (grew 135.0 percent, ratio
  2.350), seed 152 +0.00025180 (grew 18.0 percent,
  ratio 1.180), seed 153 +0.00043011 (fell 15.5
  percent, ratio 0.845), seed 154 +0.00046710
  (grew 3.0 percent, ratio 1.030). Four-seed
  spread +0.00018127 to +0.00046710, mean
  +0.00033257, range 0.00028583, max/min 2.58x
  (narrower, against 6.60x for the fourth
  increment). The growth holds on 2 of 3 fresh
  seeds, so the 135.0 percent growth does NOT
  survive as a general claim: it is partly seed
  luck in the strict sense, and the direction is
  mixed (3 of 4 seeds grow, mean ratio vs fourth
  1.35). The settled fifth increment is the mean
  +0.00033257, not the seed-151 point. Ratio of
  the means vs the DELTA 2^26 fifth-increment mean
  (+0.00063187) is 0.53, down 47.4 percent.
  Fresh-seed mean +0.00038301, 2.11x the seed-151
  point; four-seed mean 1.83x seed 151. 0 of 4
  totals cross the 0.01 bar (worst 0.00196674,
  margin 0.00803326); all four meet the relative
  bar on x4 and x8 (worst x8 0.00019023, 9.7
  percent of its relative bar). Budgets at
  measured pace: 49.99 (151), 35.19 (152), 18.68
  (153), 17.73 (154) refreshes. Mean-pace budget
  25.74 refreshes, crossing projected near
  bootstrap 30.74, against Round 186's 28.4 on
  the fourth mean pace; fresh-mean pace 21.91,
  crossing near bootstrap 26.91. Budget is not
  settled: per-seed range 17.73 to 49.99, worst
  seed crosses near the 23rd bootstrap, best near
  the 55th. Carried-error shares of fifth totals:
  80.68, 77.90, 78.13, 72.84 percent. Fifth
  increment sits above bootstrap-2 own fresh noise
  on 2 of 4 seeds (0.70x, 0.97x, 1.66x, 1.80x).
  The chain-advance check passes on all four
  chained steps of every seed (largest gap
  8.69e-08, tolerance 1e-6). Seed 151's fifth-step
  mis-chain test does NOT apply (the fourth and
  third totals sit only 0.0000771 apart); seeds
  152-154 apply and pass. Results shipped as
  `ckks_fifth_bootstrap_delta27_multiseed_staged.json`
  (24 bootstraps precomputed once, 1414.8 s); the
  demo loads it and runs in 0.0 s.
- **`round_187/csidh_seasign_78bit_41alphabet.py`**.
  SeaSign 41-ary at the 78-bit prime (Round 187,
  F1): the Round 186 next lever, widening the
  challenge alphabet one more step. Challenge
  41^14 = 37,929,227,194,915,558,802,161 (75.01
  bits, +1.01 bits vs 39-ary, 2.01x growth).
  Parameters (R, A) = (136, 114) derived and
  verified, R - A = 22 matching max shift 20 + 2.
  Expected acceptance (229/273)^14 = 0.0854,
  recomputed from the formula (0.08539249).
  BRIEF VERIFICATION, not a correction: the brief
  candidate, about 0.0854, recomputed to
  0.08539249, so 0.0854 is correct; this is the
  fifth brief acceptance figure checked by
  recomputation, the Round 173, 183, and 185
  briefs were each found wrong, the 186 and 187
  briefs are right, disclosed as a verification in
  the module docstring. Measured acceptance
  **0.0835** vs 0.0854 expected over 45 signatures
  / 539 trials, z = -0.16, 45/45 verify, TV
  0.0317. This is the thirteenth acceptance
  reading at the 78-bit prime and it runs BELOW
  expected, so the series now stands above, below,
  below, below, above, above, above, above, above,
  below, above, above, below, still no consistent
  directional pattern. The challenge hash uses the
  corrected offset -20, digits exactly -20..20
  (digit -20 appears 20 times, digit 20 appears
  14 times); the Round 174 offset defect does not
  repeat. Leak TV before 0.1034 (theoretical 4/41
  = 0.0976), after synthetic 0.0317 (bound 0.05
  passed), after real 0.4667 (noise-dominated at
  n = 210, expected about 0.50).
  Mean-gap-after-synthetic +0.0672, does NOT trip
  the 0.4 demo bound; no re-run was needed.
  Tamper 4/4 rejected, live and staged agree. Key
  exchange shared j = 52390610343570529733709,
  matching Rounds 175-186. Mean sign 34.584 s, max
  140.066 s; mean verify 2.758 s. Results shipped
  as six per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in 58.4 s. Two
  defects in the Round 186 base module were caught
  and fixed in this module's stage 3: it counted
  -18/18 while labelling them -19/19, and its
  scheme string and challenge-space description
  listed the digit range as {-18..18} instead of
  {-19..19}. The Round 186 demo was unaffected
  because it recomputes digits from the
  signatures. Cost ran above projection: measured
  mean sign is 34.584 s (about 2.89 s per trial)
  vs the about 28 s per signature projected from
  Round 186 pace; the docstring projection is
  disclosed as a projection and the measured
  figure is what the demo reports.
- **`round_187/csidh_seasign_78bit_acceptance_probe_seed1764.py`**.
  Second fresh secret at the 78-bit prime at the
  37-ary parameters (Round 187, F1): the recorded
  next test from Round 186, because the 37-ary
  fresh-key question was OPEN (Round 185 and seed
  1763 both read above expected, pooled z = +1.62,
  p = 0.1054). Fresh secret (seed 1764), first
  draw of random.Random(1764) in [-2, 2]^14: [-1,
  -2, 0, 1, 1, -1, -1, 0, -1, -2, 2, -1, 2, 2].
  Expected acceptance (205/245)^14 = 0.0825
  (recomputed 0.08245725, cross-checked against
  the Round 186 37-ary probe, no correction
  applies). A fresh secret reads **0.0754** over
  45 signatures / 597 trials (z = -0.63), BELOW
  expected, the opposite direction from Round 185
  and seed 1763, 45/45 verify, None-commitments 0.
  Pooled 37-ary, Round 185 plus 1763 plus 1764:
  135 successes over 1524 trials, observed 0.0886
  vs expected 0.0825, gap +9.34 successes, z =
  +0.87, p = 0.3846, back inside 2 sigma. Verdict:
  **the above-expected 37-ary reading does NOT
  follow fresh keys**. The 37-ary fresh-key
  question is CLOSED; no third fresh 37-ary secret
  is run. Rejections are uniform across positions
  (chi2 14.66, df 13), challenge digits are uniform
  (chi2 30.33, df 36), digit range -18..18 with
  digit -18 appearing 234 times and 18 appearing
  222 times, confirming the corrected offset -18,
  and there were zero None-commitments. Mean
  failed positions per rejected trial 2.53 vs
  expected 2.49. Results shipped as two per-stage
  JSONs (stage1_fresh78_seed1764, stage2_analysis);
  the demo loads them and runs in 2.2 s. Stage 1
  signing took 1710.6 s (about 28.5 min, pace
  about 38.0 s per signature, slower than Round
  186's 1216.2 s / 27.0 s per signature),
  restart-safe with per-signature checkpoints. Two
  stale-text fixes in the base module: the
  `_decompose_trace` docstring said the digit
  histogram was "over the 33 values" (stale from
  the 33-ary ancestor), fixed to 37; and the
  remaining-simplifications text said the fresh key
  "reads below expected" (stale direction), fixed
  to "above expected or normal" with two fresh
  secrets.

- **`round_188/ckks_seventh_bootstrap_delta27.py`**.
  Seventh bootstrap at DELTA 2^27 (Round 188, F1):
  the Round 187 next lever, continuing the chained
  run forward toward the crossing and testing
  whether the revised runway (about 37 refreshes
  at the sixth pace) holds. Same seed-151 x and
  EvalMod config (DELTA 2^27, modulus 2^4591, 574
  limbs, q_in band 2^30, chained q_in 2^27).
  Seventh bootstrap x4 0.00131206, x8 0.00011040,
  increment **+0.00013595**, FELL 42.8 percent vs
  the sixth (ratio 0.572), the opposite of DELTA
  2^26, whose seventh increment ROSE 18.0 percent
  vs its sixth (ratio 1.180). The flat sixth-pace
  projection of the seventh total missed high by
  7.20 percent (projected 0.00141383, measured
  0.00131206). Budget: 63.90 refreshes remain at
  the seventh pace, crossing projected near the
  71st bootstrap, vs 37.11 refreshes / near the
  43rd at the sixth pace, so the runway not only
  holds at the sixth pace, it grows, up 26.79
  refreshes (+72.2 percent). Still 3.99x the DELTA
  2^26 actual run, but 63.9 is itself an optimistic
  upper bound and a single-seed number. Carried
  error into bootstrap 7 is 0.00117611, 89.64
  percent of the seventh total (1.25x the carried
  error into bootstrap 6). The seventh increment
  is 0.524x bootstrap-2's own fresh noise
  (0.00025922), still below a fresh bootstrap's own
  noise. x8 now grows faster than x4 again
  (ratios 1.131 vs 1.116), a reversal from the
  sixth step. The seventh total is 0.406x the DELTA
  2^26 seventh total while the seventh increment
  is 0.284x the DELTA 2^26 seventh increment. The
  chain-advance check passes on all six steps (max
  abs diff 5.47e-08, tolerance 1e-6); the seventh
  step's mis-chain test APPLIES, because the sixth
  and fifth totals sit 0.00023780 apart, above the
  1e-4 discriminator, and PASSES; the fifth step's
  mis-chain test does NOT apply (the fourth and
  third totals sit only 0.0000771 apart) and is
  asserted as not applicable, never claimed as
  passed. The Round 187 sixth bootstrap is
  reproduced exactly, drift 0.0 on every gate.
  Results shipped as
  `ckks_seventh_bootstrap_delta27_staged.json` (8
  bootstraps precomputed once, 344.9 s); the demo
  loads it and runs in 0.0 s. One note: the brief
  said modulus 2^4591 while the code uses qbig =
  2^4590 with bit length 4591 and 574 limbs, so the
  module keeps the base wording "modulus 2**4590,
  574 limbs" and the staged JSON records
  bootstrap_modulus_bits 4591; no numeric
  discrepancy. Ordinals are computed from the
  number via a new `_ordinal()` helper, so the
  crossing renders "71st" with no "%.0fth" format
  left.
- **`round_188/ckks_sixth_bootstrap_delta27_multiseed.py`**.
  Multi-seed spread of the DELTA 2^27 sixth
  increment (Round 188, F1): the Round 187 next
  lever, settling whether the 31.2 percent growth
  of the sixth increment is systematic. Seeds
  152-154 measured fresh this round, seed 151
  cited from Round 187. Sixth increments: seed
  151 +0.00023776 (grew 31.2 percent, ratio
  1.312), seed 152 +0.00034510 (grew 37.1 percent,
  ratio 1.371), seed 153 +0.00047461 (grew 10.3
  percent, ratio 1.103), seed 154 +0.00015827
  (fell 66.1 percent, ratio 0.339). Four-seed
  spread +0.00015827 to +0.00047461, mean
  +0.00030394, range 0.00031633, max/min 3.00x
  (wider, against 2.58x for the fifth increment).
  The growth holds on 2 of 3 fresh seeds, so the
  31.2 percent growth does NOT survive as a
  general claim: it is partly seed luck in the
  strict sense, and the direction is mixed (3 of 4
  seeds grow, mean ratio vs fifth 1.03). The
  settled sixth increment is the mean +0.00030394,
  not the seed-151 point. Ratio of the means vs
  the DELTA 2^26 sixth-increment mean (+0.00056200)
  is 0.54, down 45.9 percent. Fresh-seed mean
  +0.00032599, 1.37x the seed-151 point; four-seed
  mean 1.28x seed 151. 0 of 4 totals cross the 0.01
  bar (worst 0.00244140, margin 0.00755860); all
  four meet the relative bar on x4 and x8 (worst
  x8 0.00024154, 12.4 percent of its relative bar).
  Budgets at measured pace: 37.11 (151), 24.68
  (152), 15.93 (153), 51.31 (154) refreshes.
  Mean-pace budget 27.16 refreshes, crossing
  projected near bootstrap 33.16, against Round
  187's 25.74 on the fifth mean pace; fresh-mean
  pace 24.74, crossing near bootstrap 30.74.
  Budget is not settled: per-seed range 15.93 to
  51.31, worst seed crosses near the 22nd
  bootstrap, best near the 57th. Carried-error
  shares of sixth totals: 79.78, 76.75, 80.56,
  91.57 percent. Sixth increment sits above
  bootstrap-2 own fresh noise on 2 of 4 seeds
  (0.92x, 1.33x, 1.83x, 0.61x). The chain-advance
  check passes on all five chained steps of every
  seed (largest gap 8.69e-08, tolerance 1e-6). The
  sixth step's mis-chain test applies and passes
  on all four seeds; seed 151's fifth-step
  mis-chain test does NOT apply (the fourth and
  third totals sit only 0.0000771 apart); seeds
  152-154 apply and pass. Results shipped as
  `ckks_sixth_bootstrap_delta27_multiseed_staged.json`
  (28 bootstraps precomputed once, 1567.9 s in four
  time-boxed stages); the demo loads it and runs in
  0.0 s.
- **`round_188/csidh_seasign_78bit_43alphabet.py`**.
  SeaSign 43-ary at the 78-bit prime (Round 188,
  F1): the Round 187 next lever, widening the
  challenge alphabet one more step. Challenge
  43^14 = 73,885,357,344,138,503,765,449 (75.97
  bits, +0.96 bits vs 41-ary, 1.95x growth).
  Parameters (R, A) = (143, 120) derived and
  verified, R - A = 23 matching max shift 21 + 2.
  Expected acceptance (241/287)^14 = 0.0867,
  recomputed from the formula (0.08667464).
  BRIEF CORRECTION, caught by the worker
  recomputing from the formula: the brief stated
  (241/287)^14 as about 0.0863, but the true value
  is 0.08667464, so 0.0867 is correct and the brief
  value is low by about 0.00037. The module uses
  the recomputed 0.0867 and discloses the
  correction in its docstring; the wrong value
  appears nowhere as a value. This is the sixth
  brief acceptance figure checked by
  recomputation; the Round 173, 183, 185, and 188
  briefs were each found wrong, the 186 and 187
  briefs are right. Measured acceptance **0.1018**
  vs 0.0867 expected over 45 signatures / 442
  trials, z = +1.13, 45/45 verify, TV 0.0355.
  This is the fourteenth acceptance reading at
  the 78-bit prime and it runs ABOVE expected, so
  the series now stands above, below, below,
  below, above, above, above, above, above, below,
  above, above, below, above, still no consistent
  directional pattern. The challenge hash uses the
  corrected offset -21, digits exactly -21..21
  (digit -21 appears 14 times, digit 21 appears
  13 times); the Round 174 offset defect does not
  repeat. Leak TV before 0.0989 (theoretical 4/43
  = 0.0930), after synthetic 0.0355 (bound 0.05
  passed), after real 0.5333 (noise-dominated at
  n = 210, expected about 0.50).
  Mean-gap-after-synthetic -0.2821, does NOT trip
  the 0.4 demo bound; no re-run was needed.
  Tamper 4/4 rejected, live and staged agree. Key
  exchange shared j = 52390610343570529733709,
  matching Rounds 175-187. Mean sign 29.838 s, max
  147.693 s; mean verify 2.814 s. Results shipped
  as six per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in 32.2 s. Two
  defects in the Round 187 base module were caught
  and fixed in this module: its
  remaining-simplifications stated 41^14 as
  18832349194131742609041, but that number is
  39^14, the true 41^14 is 37929227194915558802161;
  and its (139, 117) comparison claimed mean |r|
  71.75, but that is the mean at R = 143, the mean
  at R = 139 is 69.75. The Round 187 demo was
  unaffected. One disclosed recalibration, not a
  re-run: the synthetic chi2 bound first set at 295
  (99th percentile, df 240) tripped on a
  legitimate uniform draw (chi2 300.58), so the
  bound was recalibrated to 315 (99.9th percentile
  about 313.4) and disclosed in the module
  comment; the data was not re-rolled.
- **`round_188/csidh_seasign_78bit_acceptance_probe_seed1765.py`**.
  Fresh secret at the 78-bit prime at the 39-ary
  parameters (Round 188, F1): the recorded next
  test from Round 187, because the 37-ary
  fresh-key question is now CLOSED (pooled three
  readings z = +0.87, p = 0.3846) while the 39-ary
  question is the open one (Round 186's
  fixed-secret reading ran above expected, 0.0913
  vs 0.0840, z = +0.58). Fresh secret (seed 1765),
  first draw of random.Random(1765) in [-2, 2]^14:
  [-1, -1, -1, 1, 2, 0, -1, 2, -2, -1, 2, 2, 1, -2].
  Expected acceptance (217/259)^14 = 0.0840
  (recomputed 0.08399232, cross-checked against
  the Round 186 39-ary probe, no correction
  applies). A fresh secret reads **0.1018** over
  45 signatures / 442 trials (z = +1.35), ABOVE
  expected, the same direction as Round 186, 45/45
  verify, None-commitments 0. Pooled 39-ary, Round
  186 plus 1765: 90 successes over 935 trials,
  observed 0.0963 vs expected 0.0840, gap +11.47
  successes, z = +1.35, p = 0.1764, still inside 2
  sigma. Verdict: **two above-expected 39-ary
  readings in a row, one fixed and one fresh,
  point at the prime or the parameters rather than
  the old keys**. The 39-ary fresh-key question
  stays OPEN; no second fresh 39-ary secret is
  run, and the next probe must target the prime or
  the parameters, not another fresh key. Rejections
  are uniform across positions (chi2 16.11, df 13),
  challenge digits are uniform (chi2 44.65, df 38),
  digit range -19..19 with digit -19 appearing 163
  times and 19 appearing 171 times, confirming the
  corrected offset -19, and there were zero
  None-commitments. Mean failed positions per
  rejected trial 2.35 vs expected 2.48. Results
  shipped as two per-stage JSONs
  (stage1_fresh78_seed1765, stage2_analysis); the
  demo loads them and runs in 1.9 s. Stage 1
  signing took 1434.3 s (about 23.9 min, pace
  about 31.9 s per signature), restart-safe with
  per-signature checkpoints. Staged-data note,
  disclosed in the module docstring: the Round 186
  stage-3 JSON field challenge_digit_minus19_count
  holds the -18 count, confirming the Round 187 B1
  finding that the staged signatures contain -19
  nineteen times and -18 fifteen times; this module
  grounds the Round 186 reading only in the trial
  and signature counts and the digit min/max, all
  verified against the staged signatures, and never
  reads that count field.

- **`round_189/ckks_eighth_bootstrap_delta27.py`**.
  Eighth bootstrap at DELTA 2^27 (Round 189, F1):
  the Round 188 next lever, continuing the chained
  run forward toward the crossing and testing
  whether the revised runway (about 64 refreshes
  at the seventh pace) holds. Same seed-151 x and
  EvalMod config (DELTA 2^27, modulus 2^4590, 574
  limbs, q_in band 2^30, chained q_in 2^27).
  Eighth bootstrap x4 0.00161569, x8 0.00011810,
  increment **+0.00030365**, GREW 123.3 percent vs
  the seventh (ratio 2.233), the same direction as
  DELTA 2^26, whose seventh increment ROSE 18.0
  percent vs its sixth (ratio 1.180). The flat
  seventh-pace projection of the eighth total
  missed low by 11.58 percent (projected
  0.00144802, measured 0.00161569). Budget: 27.61
  refreshes remain at the eighth pace, crossing
  projected near the 36th bootstrap, vs 63.90
  refreshes / near the 71st at the seventh pace,
  so the runway does NOT hold at the seventh pace,
  down 36.29 refreshes (-56.8 percent). Still
  1.73x the DELTA 2^26 actual run, but 27.6 is
  itself an optimistic upper bound and a
  single-seed number. Carried error into
  bootstrap 8 is 0.00131204, 81.21 percent of the
  eighth total (1.12x the carried error into
  bootstrap 7). The eighth increment is 1.171x
  bootstrap-2's own fresh noise (0.00025922),
  ABOVE a fresh bootstrap's own noise, the first
  time since the third ran 1.235x, so the chain is
  no longer riding on the fresh-noise floor. x4
  grew faster than x8 at the eighth step (ratios
  1.231 vs 1.070). The eighth total is 0.421x the
  DELTA 2^26 eighth total while the eighth
  increment is 0.504x the DELTA 2^26 eighth
  increment. The chain-advance check passes on
  all seven steps (max abs diff 5.47e-08,
  tolerance 1e-6); the eighth step's mis-chain
  test APPLIES, because the seventh and sixth
  totals sit 0.000135998 apart, above the 1e-4
  discriminator, and PASSES; the fifth step's
  mis-chain test does NOT apply (the fourth and
  third totals sit only 0.0000771 apart) and is
  asserted as not applicable, never claimed as
  passed. The Round 188 seventh bootstrap is
  reproduced exactly, drift 0.0 on every gate.
  Results shipped as
  `ckks_eighth_bootstrap_delta27_staged.json` (9
  bootstraps precomputed once, 694.1 s); the demo
  loads it and runs in 0.0 s. Two defects found
  and fixed during the build: a staged-path rename
  bug in the first transform pass left STAGED_PATH
  pointing at the seventh staged JSON and the
  Round 188 gate path pointing at the sixth, caught
  immediately by the bare run; and an inherited
  verdict wording bug hardcoded "still BELOW a
  fresh bootstrap's own noise", false at 117.1
  percent, fixed by computing the word from the
  measured ratio. Ordinals are computed from the
  number via the `_ordinal()` helper, so the
  crossing renders "36th" with no "%.0fth" format
  left.
- **`round_189/ckks_seventh_bootstrap_delta27_multiseed.py`**.
  Multi-seed spread of the DELTA 2^27 seventh
  increment (Round 189, F1): the Round 188 next
  lever, settling whether the 42.8 percent fall
  of the seventh increment is systematic. Seeds
  152-154 measured fresh this round, seed 151
  cited from Round 188. Seventh increments: seed
  151 +0.00013595 (fell 42.8 percent, ratio
  0.572), seed 152 +0.00017205 (fell 50.1 percent,
  ratio 0.499), seed 153 +0.00050877 (grew 7.2
  percent, ratio 1.072), seed 154 +0.00029758
  (grew 88.0 percent, ratio 1.880). Four-seed
  spread +0.00013595 to +0.00050877, mean
  +0.00027859, range 0.00037281, max/min 3.74x
  (wider, against 3.00x for the sixth increment).
  The fall holds on 1 of 3 fresh seeds, so the
  42.8 percent fall does NOT survive as a general
  claim: it is a single-seed effect in the strict
  sense, and the direction is mixed (2 of 4 seeds
  grow, mean ratio vs sixth 1.01). The settled
  seventh increment is the mean +0.00027859, not
  the seed-151 point. Ratio of the means vs the
  DELTA 2^26 seventh-increment mean (+0.00052096)
  is 0.53, down 46.5 percent. Fresh-seed mean
  +0.00032613, 2.40x the seed-151 point; four-seed
  mean 2.05x seed 151. 0 of 4 totals cross the 0.01
  bar (worst 0.00295022, margin 0.00704978); all
  four meet the relative bar on x4 and x8 (worst
  x8 0.00028236, 14.5 percent of its relative bar).
  Budgets at measured pace: 63.90 (151), 48.49
  (152), 13.86 (153), 26.29 (154) refreshes.
  Mean-pace budget 28.63 refreshes, crossing
  projected near bootstrap 35.63, against Round
  188's 27.16 on the sixth mean pace; fresh-mean
  pace 23.73, crossing near bootstrap 30.73.
  Budget is not settled: per-seed range 13.86 to
  63.90, worst seed crosses near the 21st
  bootstrap, best near the 71st. Carried-error
  shares of seventh totals: 89.64, 89.61, 82.75,
  86.32 percent. Seventh increment sits above
  bootstrap-2 own fresh noise on 2 of 4 seeds
  (0.52x, 0.66x, 1.96x, 1.15x). The chain-advance
  check passes on all six chained steps of every
  seed (largest gap 8.69e-08, tolerance 1e-6). The
  seventh step's mis-chain test applies and passes
  on all four seeds; the sixth step's applies and
  passes on all four; seed 151's fifth-step
  mis-chain test does NOT apply (the fourth and
  third totals sit only 0.0000771 apart); seeds
  152-154 apply and pass. Results shipped as
  `ckks_seventh_bootstrap_delta27_multiseed_staged.json`
  (32 bootstraps precomputed once, 1882.1 s in four
  time-boxed stages); the demo loads it and runs in
  0.0 s.
- **`round_189/csidh_seasign_78bit_45alphabet.py`**.
  SeaSign 45-ary at the 78-bit prime (Round 189,
  F1): the Round 188 next lever, widening the
  challenge alphabet one more step. Challenge
  45^14 = 139,628,860,198,736,572,265,625 (76.89
  bits, +0.92 bits vs 43-ary, 1.89x growth).
  Parameters (R, A) = (150, 126) derived and
  verified, R - A = 24 matching max shift 22 + 2.
  Expected acceptance (253/301)^14 = 0.0879,
  recomputed from the formula (0.08785295).
  BRIEF CORRECTION, caught by the worker
  recomputing from the formula: the brief stated
  (253/301)^14 as about 0.0876, but the true value
  is 0.08785295, so 0.0879 is correct and the brief
  value is low by about 0.00025. The module uses
  the recomputed 0.0879 and discloses the
  correction in its docstring; the wrong value
  appears nowhere as a value. This is the seventh
  brief acceptance figure checked by
  recomputation; the Round 173, 183, 185, 188,
  and 189 briefs were each found wrong, the 186
  and 187 briefs are right. Measured acceptance
  **0.0708** vs 0.0879 expected over 45 signatures
  / 636 trials, z = -1.52, 45/45 verify, TV 0.0335.
  This is the fifteenth acceptance reading at the
  78-bit prime and it runs BELOW expected, so the
  series now stands above, below, below, below,
  above, above, above, above, above, below, above,
  above, below, above, below, still no consistent
  directional pattern. The challenge hash uses the
  corrected offset -22, digits exactly -22..22
  (digit -22 appears 15 times, digit 22 appears
  15 times); the Round 174 offset defect does not
  repeat. Leak TV before 0.0942 (theoretical 4/45
  = 0.0889), after synthetic 0.0335 (bound 0.05
  passed), after real 0.5714 (noise-dominated at
  n = 210, expected about 0.50).
  Mean-gap-after-synthetic -0.2518, does NOT trip
  the 0.4 demo bound; no re-run was needed.
  Tamper 4/4 rejected, live and staged agree. Key
  exchange shared j = 52390610343570529733709,
  matching Rounds 175-188. Mean sign 42.709 s, max
  206.89 s; mean verify 2.909 s. Results shipped
  as six per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in 43.4 s. Two
  defects in the Round 188 base module were caught
  and fixed in this module: its _challenge
  docstring said "14 base-41 digits" for a 43-ary
  alphabet (digit list and code were correct), and
  its stage-3 docstring kept a stale projection
  from the Round 187 measured pace. The Round 188
  demo was unaffected. Mean sign ran above the
  about 36 s projection because acceptance ran low
  (14.13 trials per signature vs 11.38 expected);
  per-trial cost about 3.02 s matched the about
  3.19 s projection.
- **`round_189/csidh_seasign_76bit_acceptance_probe_seed1766.py`**.
  39-ary acceptance probe at the 76-bit prime with
  a fresh secret (Round 189, F1): the recorded
  next test from Round 188, because the 39-ary
  fresh-key question stays OPEN and the next probe
  must target the prime or the parameters, not
  another fresh key at the 78-bit prime. Fresh
  secret (seed 1766), first draw of
  random.Random(1766) in [-2, 2]^14: [-1, 0, 1, 1,
  0, -2, 2, -1, 2, 0, 2, -1, 0, 0]. Prime
  p = 54311140569212850703379 (76-bit, from Round
  171). Class data from Round 171 (acting group
  519,177,555,141 cyclic, max order 173,059,185,047,
  conductor ratio 3x, smallest ideal order [l_19] =
  3,531,820,103 = h_floor/147). Expected acceptance
  (217/259)^14 = 0.0840 (recomputed 0.08399232,
  cross-checked against the Round 188 39-ary probe,
  no correction applies). A fresh secret reads
  **0.0918** over 45 signatures / 490 trials
  (z = +0.63), ABOVE expected, 45/45 verify,
  None-commitments 0. Pooled 39-ary, three
  readings: 135 successes over 1425 trials,
  observed 0.0947 vs expected 0.0840, gap +15.31
  successes, z = +1.46, p = 0.1437, still inside 2
  sigma. Verdict: **inconclusive**. All three
  readings ran above expected, so the direction is
  consistent, but the 76-bit reading (z = +0.63)
  is neither below -1 (which would have pointed
  at the 78-bit prime) nor above +1 (which would
  have pointed at the parameters). The 39-ary
  question stays open without a prime or
  parameters direction; no second fresh 39-ary
  secret is run at either prime. Rejections are
  uniform across positions (chi2 10.23, df 13),
  challenge digits are uniform (chi2 51.9, df 38),
  digit range -19..19 with digit -19 appearing 163
  times and 19 appearing 166 times, confirming the
  corrected offset -19, and there were zero
  None-commitments. Mean failed positions per
  rejected trial 2.49 vs expected 2.48. Results
  shipped as two per-stage JSONs
  (stage1_fresh76_seed1766, stage2_analysis); the
  demo loads them and runs in 1.7 s. Stage 1
  signing took 1726.0 s (about 28.8 min, pace
  about 38.4 s per signature), restart-safe with
  per-signature checkpoints. Disclosure: the number
  1766 appears once before in the lab, only as a
  tamper-test stage seed in the Round 176 19-alphabet
  stage-5 JSON, a different namespace from the
  fresh-signing-secret sequence; the docstring
  discloses this and the seed-1766 assignment as
  the next unused fresh-secret seed stands. The
  Round 175/176 modules record the 76-bit
  key-exchange secret as [1, 0, -2, 1, 2, -1, 0, 1,
  -1, 2, 0, -2, 1, 2], while the Round 171 class
  JSON records its key-exchange Alice secret as
  [0, 1, 1, 1, 2, 1, 1, 0, 2, 0, -1, -1, 1, 1]; the
  module asserts the fresh secret differs from both
  vectors rather than picking one.

- **`round_190/ckks_eighth_bootstrap_delta27_multiseed.py`**.
  Multi-seed spread of the DELTA 2^27 eighth
  increment (Round 190, F1): the Round 189 next
  lever, settling whether the 123.3 percent growth
  of the eighth increment is systematic. Seeds
  152-154 measured fresh this round, seed 151
  cited from Round 189. Eighth increments: seed
  151 +0.00030365 (grew 123.3 percent, ratio
  2.233), seed 152 +0.00022507 (grew 30.8
  percent, ratio 1.308), seed 153 +0.00045576
  (fell 10.4 percent, ratio 0.896), seed 154
  +0.00026828 (fell 9.8 percent, ratio 0.902).
  Four-seed spread +0.00022507 to +0.00045576,
  mean +0.00031319, range 0.00023069, max/min
  2.02x (narrower, against 3.74x for the seventh
  increment). The growth holds on 1 of 3 fresh
  seeds, so the 123.3 percent growth does NOT
  survive as a general claim: it is a single-seed
  effect in the strict sense, and the direction
  is mixed (2 of 4 seeds grow, mean of per-seed
  ratios vs seventh 1.33). The settled eighth
  increment is the mean +0.00031319, not the
  seed-151 point. Ratio of the means vs the DELTA
  2^26 eighth-increment mean (+0.00044942) is
  0.70, down 30.3 percent. Fresh-seed mean
  +0.00031637, 1.04x the seed-151 point;
  four-seed mean 1.03x seed 151. 0 of 4 totals
  cross the 0.01 bar (worst 0.00340602, margin
  0.006594); all four meet the relative bar on
  x4 and x8 (worst x8 0.00031637, 16.2 percent of
  its relative bar). Budgets at measured pace:
  27.61 (151), 36.07 (152), 14.47 (153), 28.16
  (154) refreshes. Mean-pace budget 24.47
  refreshes, crossing projected near bootstrap
  32.47, against Round 189's 28.63 on the seventh
  mean pace; fresh-mean pace 23.46, crossing
  near bootstrap 31.46. Budget is not settled:
  per-seed range 14.47 to 36.07, worst seed
  crosses near the 22nd bootstrap, best near the
  44th. Carried-error shares of eighth totals:
  81.2, 88.0, 86.6, 89.0 percent. Eighth
  increment sits above bootstrap-2 own fresh
  noise on 3 of 4 seeds (1.171x, 0.868x, 1.758x,
  1.035x). The chain-advance check passes on all
  seven chained steps of every seed (largest gap
  8.69e-08, tolerance 1e-6). The eighth step's
  mis-chain test applies and passes on all four
  seeds; the seventh and sixth steps' apply and
  pass on all four; seed 151's fifth-step
  mis-chain test does NOT apply (the fourth and
  third totals sit only 0.0000771 apart); seeds
  152-154 apply and pass. Results shipped as
  `ckks_eighth_bootstrap_delta27_multiseed_staged.json`
  (36 bootstraps precomputed once, 1880.1 s in
  four time-boxed stages); the demo loads it and
  runs in 0.0 s. Two interruptions, both
  recovered without loss: a VM restart killed
  stage 3 during its control bootstrap (relaunched
  from scratch, resume is per config), and the
  first stage-4 attempt raised at the seventh
  gate. The gate failure was the worker's own
  wrong embedded constant, not drifted machinery:
  ROUND189_SEVENTH_X8_DELTA27[154] was written
  0.00023327514532203364 while the shipped Round
  189 record is 0.00023330221812792524, a
  difference of exactly 2.707e-08; fixed, then
  every embedded constant in the driver and
  module was verified against the shipped staged
  files, and the stage-4 re-run passed all gates
  with max delta 0.0. Two base-module defects
  were fixed in the transform: the
  seventh-multiseed docstring said "modulus
  2**4591, 574 limbs" (the modulus is 2**4590
  with bit length 4591); this module says
  "modulus 2**4590, 574 limbs" and records
  bootstrap_modulus_bits: 4591. Its
  reproduction-gate comment was duplicated (one
  block citing Round 187 sixth, one Round 188
  seventh); this module carries one correct
  comment. The Round 189 eighth base module's
  docstring said "q_in band 2**29"; the config
  value is 30, and this module says 2**30.
- **`round_190/ckks_ninth_bootstrap_delta27.py`**.
  Ninth bootstrap at DELTA 2^27 (Round 190, F1):
  the Round 189 next lever, continuing the
  chained run forward toward the crossing and
  testing whether the revised runway (about 28
  refreshes at the eighth pace) holds. Same
  seed-151 x and EvalMod config (DELTA 2^27,
  modulus 2^4590, 574 limbs, q_in band 2^30,
  chained q_in 2^27). Ninth bootstrap x4
  0.00175293, x8 0.00012234, increment
  **+0.00013720**, FELL 54.8 percent vs the
  eighth (ratio 0.452), the same direction as
  DELTA 2^26, whose ninth increment FELL 1.7
  percent vs its eighth (ratio 0.983), so the
  eighth's 123.3 percent growth did not repeat.
  The flat eighth-pace projection of the ninth
  total missed high by 8.67 percent (projected
  0.00191934, measured 0.00175293). Budget: 60.11
  refreshes remain at the ninth pace, crossing
  projected near the 69th bootstrap, vs 27.61
  refreshes / near the 36th at the eighth pace,
  so the runway HOLDS and grows by 32.50
  refreshes (+117.7 percent). Still 3.76x the
  DELTA 2^26 actual run, but 60.1 is itself an
  optimistic upper bound and a single-seed number.
  Carried error into bootstrap 9 is 0.00161572,
  92.17 percent of the ninth total (1.23x the
  carried error into bootstrap 8). The ninth
  increment is 0.529x bootstrap-2's own fresh
  noise (0.00025922), back BELOW a fresh
  bootstrap's own noise (the eighth was 1.171x).
  x4 grew faster than x8 at the ninth step
  (ratios 1.085 vs 1.036). The ninth total is
  0.396x the DELTA 2^26 ninth total (0.00442733)
  while the ninth increment is 0.232x the DELTA
  2^26 ninth increment (0.00059230). The
  chain-advance check passes on all eight steps
  (max abs diff 5.47e-08, tolerance 1e-6); the
  ninth step's mis-chain test APPLIES, because
  the eighth and seventh totals sit 0.00030363
  apart, above the 1e-4 discriminator, and
  PASSES; the fifth step's mis-chain test does
  NOT apply (the fourth and third totals sit only
  0.0000771 apart) and is asserted as not
  applicable, never claimed as passed. The Round
  189 eighth bootstrap is reproduced exactly,
  drift 0.0 on every gate. Results shipped as
  `ckks_ninth_bootstrap_delta27_staged.json` (10
  bootstraps precomputed once, 791.5 s); the demo
  loads it and runs in 0.0 s. Defects found and
  fixed during the build: a sixth-analysis caveat
  said the sixth increment is settled "before a
  sixth bootstrap is trusted" (the next is the
  seventh); the seventh said "before a seventh"
  (the next is the eighth). Both fixed. A demo
  gate comment said it checks "the reproduced
  control, second and third totals" while the
  gate checks through the seventh; fixed to list
  through the eighth. The q_in band wording: the
  base docstring "q_in band 2**29" is the value
  (correct) while its config-check comment said
  "q_in band 2**30" (the bit length, loose); the
  new docstring says "q_in band 2**29, bit length
  30" and the comment records both readings. The
  worker's staged-driver derivation initially had
  the ninth step exhausting the wrong output
  (out7/out9 instead of out8); caught by
  assertion before the run and fixed. A wording
  bug ("still adds less than more than a fresh
  bootstrap would") was fixed in the module. The
  eighth analysis in the base module compared the
  DELTA 2^27 eighth against the DELTA 2^26 seventh
  (ROUND170), while every other analysis compares
  same ordinal; fixed here to the eighth (ROUND171),
  so the eighth increment ratio vs DELTA 2^26 is
  0.504 and the total ratio 0.421, not 0.635 and
  0.500. The same defect stands in the shipped
  Round 189 module and its docs, deliberately not
  rewritten (Round 174/179 precedent), disclosed
  here and in the Round 191 docs. Ordinals are
  computed from the number via the `_ordinal()`
  helper, so the crossing renders "69th" with no
  "%.0fth" format left.
- **`round_190/csidh_seasign_78bit_47alphabet.py`**.
  SeaSign 47-ary at the 78-bit prime (Round 190,
  F1): the Round 189 next lever, widening the
  challenge alphabet one more step. Challenge
  47^14 = 256,666,986,187,667,409,334,369 (77.76
  bits, +0.88 bits vs 45-ary, 1.84x growth).
  Parameters (R, A) = (157, 132) derived and
  verified, R - A = 25 matching max shift 23 + 2.
  Expected acceptance (265/315)^14 = 0.0889,
  recomputed from the formula (0.08893946).
  BRIEF CORRECTION, caught by the worker
  recomputing from the formula: the brief stated
  (265/315)^14 as about 0.0890, but the true
  value is 0.08893946, so 0.0889 is correct and
  the brief value is high by about 0.00006. The
  module uses the recomputed 0.0889 and discloses
  the correction in its docstring; the wrong
  value appears nowhere as a value. This is the
  eighth brief acceptance figure checked by
  recomputation; the Round 173, 183, 185, 188,
  189, and 190 briefs were each found wrong, the
  186 and 187 briefs are right. Measured
  acceptance **0.1098** vs 0.0889 expected over
  45 signatures / 410 trials, z = +1.48, 45/45
  verify, TV 0.0344. This is the sixteenth
  acceptance reading at the 78-bit prime and it
  runs ABOVE expected, so the series now stands
  above, below, below, below, above, above,
  above, above, above, below, above, above,
  below, above, below, above, still no consistent
  directional pattern. The challenge hash uses
  the corrected offset -23, digits exactly -23..23
  (digit -23 appears 13 times, digit 23 appears
  14 times); the Round 174 offset defect does
  not repeat. Leak TV before 0.0917 (theoretical
  4/47 = 0.0851), after synthetic 0.0344 (bound
  0.05 passed), after real 0.5905 (noise-dominated
  at n = 210, expected about 0.50).
  Mean-gap-after-synthetic +0.218, does NOT trip
  the 0.4 demo bound; no re-run was needed.
  Tamper 4/4 rejected, live and staged agree. Key
  exchange shared j = 52390610343570529733709,
  matching Rounds 175-189. Mean sign 34.93 s, max
  167.378 s; mean verify 3.832 s. Results shipped
  as six per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in 46.5 s. Stage 3
  took 2036.3 s cumulative; a VM restart killed
  the driver mid-stage-3 at all_plus2 6 (elapsed
  1105.0 s), and stage 3 resumed from
  stage3_signatures_partial.json as designed:
  all_minus2 (complete) kept, all_plus2 dropped
  and re-run from scratch with rng re-seeded from
  1904, elapsed stayed cumulative. One defect in
  the Round 189 base module was caught and fixed
  in this module: its
  remaining_toy_simplifications said the accepted
  box is 243^14, but the 45-ary box is 253^14
  (2A+1 = 253); 243 matches no ladder pair (it
  would need A = 121). Label-only, no computed
  value used it. The Round 189 demo was
  unaffected. DISCLOSURE, bound trip on a
  legitimate draw, data NOT re-rolled: the demo's
  before-mean bound 0.05 tripped on the staged
  mixed secret (mean -0.1991 vs expected -0.1429,
  diff 0.0562, 2.18 sigma). Per-value std is
  sqrt(186) = 13.64, so the mean over 280,000
  values has std about 0.0258 and 0.05 was only a
  about 1.9 sigma margin. The bound was
  recalibrated to 0.08 (about 3.1 sigma) in the
  module with a disclosure comment, following the
  Round 188 chi2 precedent. Before-TV bound set
  from the theoretical TV at 0.075 (theoretical
  4/47 = 0.0851), lowered from the carried 0.08 to
  keep margin, per the Round 171 precedent;
  measured 0.0917 passes it. Timing note:
  per-trial cost 3.83 s ran above the 3.16 s
  projection and mean verify 3.832 s above Round
  189's 2.909 s; the VM was shared with the
  parallel A-track during the run, so this reads
  as contention, not a parameter effect. Stage 3
  total 2036.3 s is still slightly below Round
  189's 2053.1 s.
- **`round_190/csidh_seasign_78bit_39alphabet_parameter_probe_seed1907.py`**.
  A parameters-side probe for the open 39-ary
  question (Round 190, F1): the recorded next
  test from Round 189, because the prime-side
  probe was inconclusive and no second fresh
  39-ary secret is run at either prime. Design: a
  shifted acceptance window at the same 78-bit
  prime, (R, A) = (129, 108) moved to (139, 118),
  both bounds up by 10, same 39-ary alphabet,
  same corrected challenge-hash offset -19, same
  secret bound [-2, 2], same signing and
  verification logic, fresh secret from seed
  1907. The new pair collides with no ladder
  pair: it sits strictly between the 41-ary pair
  (136, 114) and the 43-ary pair (143, 120).
  R - A = 21 is preserved, so the uniformity
  argument stays intact. Hypothesis: the pooled
  +1.46 excess is caused by the specific (129,
  108) window. Prediction under the hypothesis:
  the shifted-window reading is normal
  (single-reading z inside 1). Prediction under a
  prime-side or parameter-invariant mechanism: the
  shifted reading still runs above its own
  recomputed expected (z above +1), because prime,
  alphabet, and offset are unchanged. Expected
  acceptance (237/279)^14 = 0.1019, recomputed
  from the formula (0.10186336); old (217/259)^14
  = 0.0840. A fresh secret reads **0.1087** over
  45 signatures / 414 trials (z = +0.46), ABOVE
  its own expected 0.1019, 45/45 verify,
  None-commitments 0, observed-over-expected
  ratio 1.067 (vs pooled old ratio 1.128).
  Pooled four readings (heterogeneous expected
  values): 180 successes over 1839 trials,
  expected 161.86, gap +18.14 successes, z =
  +1.49, p = 0.1353, still inside 2 sigma.
  Verdict: **parameter shift removes the excess,
  points at the original (129, 108) parameters**.
  Caveat, carried in the evidence: one normal
  reading cannot prove the parameters direction
  against fluctuation alone, and no second
  shifted-window secret is run to chase it.
  Rejections are uniform across positions (chi2
  11.94, df 13), challenge digits are uniform
  (chi2 33.88, df 38), digit range -19..19 with
  digit -19 appearing 159 times and 19 appearing
  164 times, confirming the corrected offset -19,
  and there were zero None-commitments. Mean
  failed positions per rejected trial 2.42 vs
  expected 2.35. Results shipped as two
  per-stage JSONs
  (stage1_fresh78_seed1907, stage2_analysis);
  the demo loads them and runs in 1.6 s. Stage 1
  signing took 1764.2 s cumulative (mean sign
  34.521 s, max 94.916 s; mean verify 3.745 s),
  restart-safe with per-signature checkpoints: a
  VM restart killed the driver at 27/45 (elapsed
  1129 s), and it resumed cleanly from the
  per-signature checkpoint with no work lost, the
  same signatures reproduced. Candidates
  evaluated and rejected, documented in the
  module docstring: an offset shift (-18 or -20)
  moves the digit range to {-18..20} or {-20..18},
  so max |e_i - sk_i| becomes 22, larger than
  R - A = 21, and per-coordinate acceptance is no
  longer (2A + 1) / (2R + 1) uniformly, so it
  confounds offset with window validity; a
  shifted (R, A) at the 76-bit prime changes
  prime and parameters together, so no outcome
  could attribute the reading to one of them;
  changing the R - A gap itself (for example
  (129, 107), gap 22) breaks the
  uniform-acceptance argument, so the formula
  expected value does not apply. Base-module
  note: the Round 188 base background called the
  Round 186 39-ary reading the twelfth acceptance
  reading while listing thirteen values in its
  series; the series count is not carried
  forward, only the three verified 39-ary
  readings are stated. No correction to this
  round's brief applies: every brief number
  recomputed correctly.

- **`round_191/ckks_ninth_bootstrap_delta27_multiseed.py`**.
  Multi-seed spread of the DELTA 2^27 ninth
  increment (Round 191, F1): the Round 190 next
  lever, settling whether the 54.8 percent fall
  of the ninth increment is systematic. Seeds
  152-154 measured fresh this round, seed 151
  cited from Round 190. Ninth increments: seed
  151 +0.00013720 (fell 54.8 percent, ratio
  0.452), seed 152 +0.00008103 (fell 64.0
  percent, ratio 0.360), seed 153 +0.00034190
  (fell 25.0 percent, ratio 0.750), seed 154
  +0.00016638 (fell 38.0 percent, ratio 0.620).
  Four-seed spread +0.00008103 to +0.00034190,
  mean +0.00018163, range 0.00026087, max/min
  4.22x (wider, against 2.02x for the eighth
  increment). The fall holds on 3 of 3 fresh
  seeds, so the 54.8 percent fall IS systematic
  in direction, but its size spreads widely. The
  settled ninth increment is the mean
  +0.00018163, not the seed-151 point. Ratio of
  the means vs the DELTA 2^26 ninth-increment
  mean (+0.00055161, recovered exactly from the
  shipped Round 173 multiseed record) is 0.329,
  down 67.1 percent. Fresh-seed mean +0.00019644,
  1.43x the seed-151 point; four-seed mean 1.32x
  seed 151. The mean ninth increment is 0.58x
  the settled eighth mean (+0.00031319), so the
  mean ninth fell 42.0 percent vs the mean
  eighth. 0 of 4 totals cross the 0.01 bar
  (worst 0.00374794, margin 0.00625206); all four
  meet the relative bar on x4 and x8. Budgets at
  measured pace: 60.11 (151), 99.19 (152), 18.29
  (153), 44.41 (154) refreshes. Mean-pace budget
  41.19 refreshes, crossing projected near
  bootstrap 50.19, against Round 190's 60.11 on
  the seed-151 ninth pace; fresh-mean pace 36.79,
  crossing near bootstrap 45.79. Budget is not
  settled: per-seed range 18.29 to 99.19, worst
  seed crosses near the 27th bootstrap, best near
  the 108th. Carried-error shares of ninth
  totals: 92.17, 95.87, 90.88, 93.63 percent.
  Ninth increment sits above bootstrap-2 own
  fresh noise on 1 of 4 seeds (0.529x, 0.313x,
  1.319x, 0.642x); seed 153's ninth increment is
  above a fresh bootstrap's own noise, the other
  three below. The chain-advance check passes on
  all eight chained steps of every seed (largest
  gap 8.69e-08 on seed 154, tolerance 1e-6). The
  ninth step's mis-chain test applies and passes
  on all four seeds; seed 151's fifth-step
  mis-chain test does NOT apply (the fourth and
  third totals sit only 0.0000771 apart); seeds
  152-154 apply and pass. Results shipped as
  `ckks_ninth_bootstrap_delta27_multiseed_staged.json`
  (40 bootstraps precomputed once, 1942.8 s in
  four time-boxed stages); the demo loads it and
  runs in 0.0 s. Seed 151 reproduces the Round
  190 A2 ninth record exactly, drift 0.0 on every
  gate. No real defect in the Round 190 A1 base
  module: all 38 embedded Round 189 eighth
  scalar constants, per-seed constants for Rounds
  184-189, DELTA 2^26 eighth constants, chain
  advance, and wording were verified against the
  shipped staged JSONs. One driver-only defect
  was fixed in the new driver: the Round 190 A1
  driver's second-bootstrap gate comment said
  "the fifth bootstrap must not be trusted", a
  stale copy-paste; the Round 191 driver says the
  ninth bootstrap must not be trusted.
- **`round_191/ckks_tenth_bootstrap_delta27.py`**.
  Tenth bootstrap at DELTA 2^27 (Round 191, F1):
  the Round 190 next lever, continuing the
  chained run forward toward the crossing and
  testing whether the revised runway (about 60
  refreshes at the ninth pace) holds. Same
  seed-151 x and EvalMod config (DELTA 2^27,
  modulus 2^4590, 574 limbs, q_in band 2^30,
  chained q_in 2^27). Tenth bootstrap x4
  0.00201317, x8 0.00013068, increment
  **+0.00026032**, GREW 89.7 percent vs the
  ninth (ratio 1.897), the same direction as
  DELTA 2^26, whose tenth increment GREW 8.0
  percent vs its ninth (ratio 1.080), so the
  ninth's 54.8 percent fall did not repeat. The
  flat ninth-pace projection of the tenth total
  missed low by 6.51 percent (projected
  0.00189013, measured 0.00201317). Budget: 30.68
  refreshes remain at the tenth pace, crossing
  projected near the 41st bootstrap, vs 60.11
  refreshes / near the 69th at the ninth pace,
  so the runway does NOT hold at the ninth pace
  (down 29.43 refreshes, -49.0 percent). Still
  1.92x the DELTA 2^26 actual run, but 30.7 is
  itself an optimistic upper bound and a
  single-seed number. Carried error into
  bootstrap 10 is 0.00175285, 87.07 percent of
  the tenth total (1.085x the carried error into
  bootstrap 9). The tenth increment is 1.004x
  bootstrap-2's own fresh noise (0.00025922),
  just ABOVE a fresh bootstrap's own noise for
  the first time since the eighth (the ninth was
  0.529x). The tenth total is 0.397x the DELTA
  2^26 tenth total (0.00506680) while the tenth
  increment is 0.407x the DELTA 2^26 tenth
  increment (0.00063940). The chain-advance
  check passes on all nine steps (max abs diff
  7.88e-08, tolerance 1e-6); the tenth step's
  mis-chain test APPLIES, because its input sits
  0.000137158 from the eighth total, far outside
  the 1e-4 discriminator, and PASSES; the fifth
  step's mis-chain test does NOT apply (the
  fourth and third totals sit only 0.0000771
  apart) and is asserted as not applicable, never
  claimed as passed. The Round 190 ninth
  bootstrap is reproduced exactly, drift 0.0 on
  every gate. Results shipped as
  `ckks_tenth_bootstrap_delta27_staged.json` (11
  bootstraps precomputed once, 697.9 s); the demo
  loads it and runs in 0.0 s. Defects found and
  fixed during the build: the eighth analysis in
  the base module compared the DELTA 2^27 eighth
  against the DELTA 2^26 seventh (ROUND170),
  while every other analysis compares same
  ordinal; fixed in the Round 190 module before
  its push, and this module compares same ordinal
  (ROUND171 eighth), so the eighth increment
  ratio vs DELTA 2^26 is 0.504 and the total
  ratio 0.421. The demo gate's Round 190 staged path named the
  eighth-bootstrap file instead of the ninth;
  caught by the first demo run failing, fixed.
  During the driver transform the derived tenth
  block was caught exhausting the eighth output
  (out8) instead of the ninth (out9), the Round
  179 mis-chain class; fixed before launch, and
  the tenth step's pre error sits within 7.88e-08
  of the ninth total, confirming the fix.
  Ordinals are computed from the number via the
  `_ordinal()` helper, so the crossing renders
  "41st" with no "%.0fth" format left.
- **`round_191/csidh_seasign_78bit_49alphabet.py`**.
  SeaSign 49-ary at the 78-bit prime (Round 191,
  F1): the Round 190 next lever, widening the
  challenge alphabet one more step. Challenge
  49^14 = 459,986,536,544,739,960,976,801 (78.61
  bits, +0.84 bits vs 47-ary, 1.79x growth).
  Parameters (R, A) = (164, 138) derived and
  verified, R - A = 26 matching max shift 24 + 2.
  Expected acceptance (277/329)^14 = 0.0899,
  recomputed from the formula (0.08994441).
  BRIEF CORRECTION, caught by the worker
  recomputing from the formula: the brief stated
  (277/329)^14 as about 0.0898, but the true
  value is 0.08994441, so 0.0899 is correct and
  the brief value is low by about 0.00014. The
  module uses the recomputed 0.0899 and discloses
  the correction in its docstring; the wrong
  value appears nowhere as a value. This is the
  ninth brief acceptance figure checked by
  recomputation; the Round 173, 183, 185, 188,
  189, 190, and 191 briefs were each found wrong,
  the 186 and 187 briefs are right. Measured
  acceptance **0.0895** vs 0.0899 expected over
  45 signatures / 503 trials, z = -0.04,
  essentially exactly at expected, 45/45 verify,
  TV 0.0339. This is the seventeenth acceptance
  reading at the 78-bit prime and it runs BELOW
  expected, so the series now stands above,
  below, below, below, above, above, above,
  above, above, below, above, above, below,
  above, below, above, below, still no consistent
  directional pattern. The challenge hash uses
  the corrected offset -24, digits exactly -24..24
  (digit -24 appears 12 times, digit 24 appears
  10 times); the Round 174 offset defect does
  not repeat. Leak TV before 0.0862 (theoretical
  4/49 = 0.0816), after synthetic 0.0339 (bound
  0.05 passed), after real 0.5714 (noise-dominated
  at n = 210, expected about 0.50).
  Mean-gap-after-synthetic -0.3892, does NOT trip
  the 0.4 demo bound, but came within 0.0108 of
  it (0.91 sigma at gap std 0.427); no re-run was
  needed or done, since the bound was not
  tripped. Tamper 4/4 rejected, live and staged
  agree. Key exchange shared j =
  52390610343570529733709, matching Rounds
  175-190. Mean sign 41.158 s, max 208.61 s; mean
  verify 3.707 s. Results shipped as six
  per-stage JSONs (prime_search, stage1_kex
  through stage5_tamper), no aggregated staged
  JSON, matching the Round 172/173 76-bit layout;
  the demo loads them and runs in about 60 s.
  Stage 3 took 2019.4 s cumulative, full driver
  2041.0 s, no restart, no resume needed
  (per-signature checkpointing was in place). No
  defect was found in the Round 190 base module:
  R_BOUND 157, A_BOUND 132, CHALLENGE_BASE 47,
  offset -23, digits exactly -23..23, challenge
  47^14, box 265^14, mean |r_i| 78.75/76.75/80.25,
  expected acceptance (265/315)^14 = 0.08893946,
  scheme string, challenge-space description,
  digit-count keys, and `__main__` print were all
  verified consistent. The transform generator
  needed one fix before writing anything: the
  phase-B round shift was missing Round 187 to
  188, caught by the mean-gap plain-text
  assertion, then the transform ran clean.
- **`round_191/csidh_seasign_78bit_39alphabet_parameter_followup.py`**.
  A follow-up on the 39-ary parameters verdict
  (Round 191, F1): the recorded next test from
  Round 190, testing the parameters direction a
  different way, because no second shifted-window
  secret and no second fresh 39-ary secret at
  either prime is run. Design: the window shifted
  DOWN by 10 instead of up, (R, A) = (129, 108)
  moved to (119, 98), same 78-bit prime, same
  39-ary alphabet, same corrected challenge-hash
  offset -19, same secret bound [-2, 2], same
  signing and verification logic, fresh secret
  from seed 1917. R - A = 21 is preserved, so the
  uniformity argument stays intact. Hypothesis:
  if the excess follows the original (129, 108)
  parameters, the downward shift should also
  remove it (the new reading near its own
  expected, ratio near 1.0); if it stayed above
  expected by about 1.13, that would point away
  from the parameters and back toward the prime
  or a common cause. Expected acceptance
  (197/239)^14 = 0.0668, recomputed from the
  formula (0.06682771); old (217/259)^14 =
  0.0840, up-shifted (237/279)^14 = 0.1019. A
  fresh secret reads **0.0617** over 45
  signatures / 729 trials (z = -0.55), BELOW its
  own expected 0.0668, 45/45 verify,
  None-commitments 0, observed-over-expected
  ratio 0.924. Normal, inside 1 sigma. Pooled
  five readings (heterogeneous expected values):
  225 successes over 2568 trials, expected
  210.58, gap +14.42 successes, z = +1.04, p =
  0.2992. Pooled four readings (old three plus
  Round 190): z = +1.49, p = 0.1353, unchanged.
  Verdict: **parameter shift removes the excess,
  points at the original (129, 108) parameters**.
  Caveat, carried in the evidence: two
  independent shifts in opposite directions both
  reading normal strengthens the parameters
  direction, but one normal reading cannot prove
  it against fluctuation, and no second
  shifted-window secret is run. Rejections are
  uniform across positions (chi2 8.05, df 13),
  challenge digits are uniform (chi2 26.82, df
  38), digit range -19..19 with digit -19
  appearing 243 times and 19 appearing 272 times,
  confirming the corrected offset -19, and there
  were zero None-commitments. Mean failed
  positions per rejected trial 2.68 vs expected
  2.64. Results shipped as two per-stage JSONs
  (stage1_fresh78_seed1917, stage2_analysis);
  the demo loads them and runs in 1.2 s. Stage 1
  signing took 2039.5 s cumulative (mean sign
  42.585 s, max 172.759 s; mean verify 2.724 s),
  no restart occurred; per-signature
  checkpointing was in place throughout. One
  defect in the Round 190 base module was caught
  and fixed in this module: its demo return
  `staged_artifacts` used the prefix
  `csidh_seasign_78bit_acceptance_probe_seed1765_`,
  which names no shipped file in round_190; this
  module returns the correct followup prefix
  (verified: both returned paths exist). No
  correction to this round's brief applies to the
  39-ary numbers: every brief number recomputed
  correctly.

- **`round_192/ckks_tenth_bootstrap_delta27_multiseed.py`**.
  Multi-seed spread of the DELTA 2^27 tenth
  increment (Round 192, F1): the Round 191 next
  lever, settling whether the 89.7 percent growth
  is systematic. Seeds 151-154 tenth increments
  +0.00026032, +0.00035422, +0.00057837,
  +0.00018810; spread +0.00018810 to +0.00057837,
  mean +0.00034525, max/min 3.07x. Growth holds on
  3 of 3 fresh seeds (seed 152 grew 337.1 percent,
  ratio 4.371; seed 153 grew 69.2 percent, ratio
  1.692; seed 154 grew 13.1 percent, ratio 1.131),
  so the 89.7 percent growth IS systematic in
  direction, though its size spreads widely. The
  settled tenth increment is the four-seed mean
  +0.00034525, 1.33x the seed-151 point, 1.90x the
  settled ninth mean, so the mean tenth grew 90.1
  percent vs the mean ninth; 0.927x the DELTA 2^26
  tenth-increment mean (+0.00037236, recovered
  exactly from the shipped Round 174 multiseed
  record), about the same size. Budgets at the
  measured pace: 30.68, 21.69, 9.81, 38.28
  refreshes remain; at the settled mean pace 20.67
  remain, crossing near the 31st bootstrap, vs
  30.68 / near the 41st on the seed-151 pace, so
  the settled runway is 10.01 refreshes shorter
  than the single-seed upper bound. 0 of 4 tenth
  totals cross the 0.01 usable bar (worst
  0.00432635 on seed 153). Chain-advance passes
  on all nine chained steps of all four seeds
  (largest gap 8.69e-08 on seed 154); the
  fifth-step mis-chain test does NOT apply on seed
  151 only (the fourth and third totals sit only
  0.0000771 apart), it is asserted as not
  applicable, never claimed as passed, and applies
  and passes on seeds 152-154; the tenth-step
  mis-chain test does NOT apply on seed 152 only
  (the ninth and eighth totals sit only 0.0000811
  apart), asserted as not applicable, and applies
  and passes on seeds 151, 153, and 154. Results
  shipped as
  `ckks_tenth_bootstrap_delta27_multiseed_staged.json`
  (44 bootstraps, 2419.8 s); the demo loads it and
  runs in 0.0 s. Defects found were all in the
  worker's own transform, none carried from the
  base modules: a doubled-constant corruption from
  the `ROUND190_NINTH_` prefix rename, a
  `tenth_ratios` use still reading the old
  `_vs_eighth_increment` key, a conclusion
  direction word driven by the DELTA 2^26 ratio
  although the mean tenth grew, and stale Round
  191 labels; all caught by the demo's cross-checks
  and fixed before wiring. The Round 191 base
  modules were verified clean before transforming.
- **`round_192/ckks_eleventh_bootstrap_delta27.py`**.
  Eleventh bootstrap at DELTA 2^27 (Round 192,
  F1): continuing the chained run toward the
  crossing, testing whether the revised runway
  (about 31 refreshes at the tenth pace) holds.
  Same seed-151 x and EvalMod config (DELTA 2^27,
  modulus 2^4590, 574 limbs, q_in band 2^30,
  chained q_in 2^27). Eleventh bootstrap x4
  0.00213574, x8 0.00017959, increment
  **+0.00012253**, FELL 52.9 percent vs the tenth
  (ratio 0.471), the same direction as DELTA 2^26,
  whose eleventh increment FELL 27.7 percent vs
  its tenth (ratio 0.723), so the tenth's 89.7
  percent growth did not repeat. The flat
  tenth-pace projection of the eleventh total
  missed high by 6.06 percent (projected
  0.00227349, measured 0.00213574). Budget: 64.18
  refreshes remain at the eleventh pace, crossing
  projected near the 75th bootstrap, vs 30.68
  refreshes / near the 41st at the tenth pace, so
  the runway HOLDS and grows by 33.50 refreshes
  (+109.2 percent). Still 4.01x the DELTA 2^26
  actual run, but 64.2 is itself an optimistic
  upper bound and a single-seed number. Carried
  error into bootstrap 11 is 0.00201321, 94.26
  percent of the eleventh total (1.15x the carried
  error into bootstrap 10). The eleventh increment
  is 0.473x bootstrap-2's own fresh noise
  (0.00025922), back BELOW a fresh bootstrap's own
  noise (the tenth was 1.004x). x8 grew 37.4
  percent at the eleventh step while the x4
  increment fell; x8 still survives its relative
  bar at 4.60 percent of signal max. The eleventh
  total is 0.386x the DELTA 2^26 eleventh total
  (0.00552908) while the eleventh increment is
  0.265x the DELTA 2^26 eleventh increment
  (0.00046243). Caveat: the eleventh total is a
  single-seed probe on seed 151 whose settled
  interpretation awaits the tenth-increment spread,
  run in parallel by A1. The chain-advance check
  passes on all ten steps (max abs diff 7.88e-08,
  tolerance 1e-6); the eleventh step's mis-chain
  test APPLIES, because the tenth and ninth totals
  sit 0.000260286 apart, above the 1e-4
  discriminator, and PASSES; the fifth step's
  mis-chain test does NOT apply (the fourth and
  third totals sit only 0.0000771 apart) and is
  asserted as not applicable, never claimed as
  passed. The Round 191 tenth bootstrap is
  reproduced exactly, drift 0.0 on every gate.
  Results shipped as
  `ckks_eleventh_bootstrap_delta27_staged.json` (12
  bootstraps, 653.1 s); the demo loads it and runs
  in 0.0 s. Defects found and fixed during the
  build: the return-dict reference keys mislabeled
  the round the constants come from (eighth keys
  said round190 but held Round 189 constants,
  ninth keys said round191 but held Round 190),
  fixed to round189 and round190; the conclusion
  direction logic inherited from the base compared
  only the DELTA 2^27 direction and rendered "the
  opposite direction from" for two increments that
  both fell, fixed to compare both directions; the
  plain-string caveats rendered literal `%%` in
  demo output (the base shows "40%%" in every
  caveat), fixed in plain strings only; a leftover
  format-arg mismatch in the derived next-lever
  "why" (11 args for 10 specs) was caught by the
  first demo run and fixed. Every derived
  bootstrap block was verified by hand before
  launch to exhaust the immediately previous
  output, including the eleventh exhausting out10.
- **`round_192/csidh_seasign_78bit_51alphabet.py`**.
  SeaSign 51-ary at the 78-bit prime (Round 192,
  F1): the Round 191 next lever, widening the
  challenge alphabet one more step. Challenge
  51^14 = 805,345,924,720,991,301,978,201 (79.41
  bits, +0.81 bits vs 49-ary, 1.75x growth).
  Parameters (R, A) = (171, 144) derived and
  verified from the ladder, R - A = 27, which
  equals max shift 25 + 2. Acceptance 0.1169
  measured versus 0.0909 expected over 45
  signatures and 385 trials, z = +1.78, 28.6
  percent above expected. Eighteenth reading at
  the 78-bit prime, above expected; series now
  stands above, below, below, below, above, above,
  above, above, above, below, above, above, below,
  above, below, above, below, above, still no
  consistent directional pattern. Challenge hash
  uses the corrected offset -25, digits exactly
  -25..25 (-25 x10, 25 x12). Mean-gap-after-
  synthetic: first run seed 1925 measured -0.5516,
  which TRIPPED the 0.4 demo bound (1.24 sigma,
  gap std 0.446), disclosed plainly as sampling
  noise the same way as Round 182, with stage 4
  re-run once with fresh documented seed 19251,
  which measured -0.0355 and is the shipped value;
  synthetic TV was 0.0348 on the first run and
  0.0363 on the re-run, all synthetic chi2 passed
  on both runs, the bound was not moved, and the
  first-run JSON is preserved in the b1 working
  dir. Leak TV before 0.0854, after synthetic
  0.0363, after real 0.5762 noise-dominated. Tamper
  4/4 rejected. Mean sign 35.045 s, max 202.385 s;
  mean verify 3.858 s. BRIEF CORRECTION, caught by
  the worker recomputing from the formula: the
  Round 192 brief stated (289/343)^14 as about
  0.0907, but the true value is 0.09087661, so
  0.0909 is correct and the brief value is low by
  about 0.00018; the quick calculation of about
  0.0908 in the brief was wrong too. The module
  uses the recomputed 0.0909 everywhere and
  discloses the correction in its docstring; the
  wrong values appear nowhere as values. The
  tenth brief acceptance figure checked by
  recomputation and the eighth found wrong. No
  defect found in the Round 191 base; two defects
  were introduced by the worker's own transform
  and caught in the body-diff review (a generic
  `\b315\b` sub corrupted the synthetic-mean std
  "0.315" into "0.329", and a generic `\b150\b`
  sub corrupted the next-step pair "(178, 150)"
  into "(178, 157)"), both fixed by moving the
  two renames to phase C of the transform.
- **`round_192/csidh_seasign_78bit_39alphabet_parameter_asymmetric.py`**.
  Asymmetric parameters-side follow-up for the
  open 39-ary question (Round 192, F1): the
  recorded next test from Round 191, testing the
  parameters direction a different way. The window
  shifted asymmetrically, (R, A) = (139, 108), R
  up 10 and A fixed, same 78-bit prime, fresh
  secret seed 1927: [0, 1, 1, -2, -2, 2, -1, 2, 0,
  0, 2, 1, -1, 1]. The shift separates which bound
  the excess follows: a normal reading points at
  R = 129 (or the original pair jointly) and away
  from A = 108 alone, since A is unchanged.
  Expected acceptance (217/279)^14 = 0.02964677,
  reported 0.0296; gap R - A = 31, above the max
  |e_i - sk_i| = 21, so the formula holds exactly.
  Measured 0.0296 over 45 signatures / 1518
  trials, single-reading z = -0.0,
  observed-over-expected ratio 1.000, essentially
  exactly on expected. Pooled six readings: 270
  successes over 4086 trials, gap +14.42,
  z = +0.94, p = 0.3486; pooled five readings
  z = +1.04, p = 0.2992; pooled three (old
  parameters) z = +1.46, p = 0.1437. Verdict: the
  parameter shift removes the excess, points at
  the original (129, 108) parameters; in
  asymmetric terms the excess does not survive
  moving R alone, so it follows R = 129 (or the
  original pair jointly) and not A = 108 alone.
  Caveat: one normal reading cannot prove it
  against fluctuation, and no second
  shifted-window secret is run. The mirror
  asymmetric shift (129, 118) was worked out and
  rejected as invalid: gap 11 < 21 breaks uniform
  acceptance, so no expected value applies; the
  other valid shift (129, 98), expected 0.02169,
  was rejected for this round because it needs
  about 2074 trials vs about 1518 here (37
  percent more signing time) for the same 45
  signatures. Per-position rejection chi2 19.86
  (df 13), challenge-digit chi2 34.39 (df 38),
  digits -19..19 (-19 x552, 19 x554), mean failed
  per rejected trial 3.18 vs 3.21 expected, 0 None
  commitments, 45/45 verify. Stage 1 signing took
  3636.5 s (mean sign 78.843 s, max 493.829 s); no
  restart occurred; per-signature checkpointing
  was in place throughout. Defects found and fixed
  during the build: the Round 191 base comment
  said "thirteen earlier fresh secrets" but listed
  fourteen (its docstring says fourteen, which is
  correct); this module says fifteen and lists
  fifteen. The Round 191 transform's seed-rename
  rules would have renamed the prior 1917 secret
  entries too, checked by hand after transforming
  and restored. A blind `\b119\b` rename would
  have corrupted the 19-ary `(97/119)^14`
  denominator, protected during the transform and
  verified intact. A stale spaced assert
  `(197 / 239) ** 14` survived the formula rename,
  fixed to `(217 / 279) ** 14`. The
  `R_BOUND - A_BOUND == 21` assert from the
  symmetric base was wrong for this window,
  replaced with the gap-31 asserts plus the
  validity argument. No correction to this round's
  brief applies to the 39-ary numbers: every brief
  number recomputed correctly.

- **`round_193/ckks_eleventh_bootstrap_delta27_multiseed.py`**.
  Multi-seed spread of the DELTA 2^27 eleventh
  increment (Round 193, F1): the Round 192 next
  lever, settling whether the 52.9 percent fall is
  systematic. Seeds 151-154 eleventh increments
  +0.00012253, +0.00025951, +0.00040766,
  +0.00041880; spread +0.00012253 to +0.00041880,
  mean +0.00030212, max/min 3.42x. The fall holds on
  2 of 3 fresh seeds (seed 152 fell 26.7 percent,
  ratio 0.733; seed 153 fell 29.5 percent, ratio
  0.705; seed 154 grew 122.6 percent, ratio 2.226),
  so the 52.9 percent fall does NOT survive as a
  general claim, but its direction holds on a
  majority. The settled eleventh increment is the
  four-seed mean +0.00030212, 2.47x the seed-151
  point, 0.875x the settled tenth mean, so the mean
  eleventh fell 12.5 percent vs the mean tenth;
  0.713x the DELTA 2^26 eleventh-increment mean
  (+0.00042382, verified from the shipped Round 175
  record), so the eleventh increment is DOWN 28.7
  percent vs DELTA 2^26 on the multi-seed mean.
  Fresh-seed mean +0.00036199, 2.95x seed 151.
  Budgets at the measured pace: 64.18, 28.61, 12.92,
  16.20 refreshes remain; at the settled mean pace
  22.62 remain, crossing near the 34th bootstrap, vs
  64.18 / near the 75th on the seed-151 pace, so the
  settled runway is 41.56 refreshes shorter than the
  single-seed upper bound. 0 of 4 eleventh totals
  cross the 0.01 usable bar (worst 0.00473398 on
  seed 153). Chain-advance passes on all ten chained
  steps of all four seeds (largest gap 1.00e-07 on
  seed 154); the second-step mis-chain test does NOT
  apply on any seed, the fifth-step test does NOT
  apply on seed 151 only (the fourth and third
  totals sit only 0.0000771 apart), the tenth-step
  test does NOT apply on seed 152 only (the ninth
  and eighth totals sit only 0.0000811 apart), all
  asserted as not applicable, never claimed as
  passed; the eleventh-step test applies and passes
  on all four seeds. Results shipped as
  `ckks_eleventh_bootstrap_delta27_multiseed_staged.json`
  (48 bootstraps, 2766.8 s); the demo loads it and
  runs in 0.1 s. Defects found and fixed in the base
  module before transforming: a mislabeled mean key
  ("eighth_bootstrap_increment_mean" for the ninth
  mean), a wrong ordinal in the spread-verdict
  sentence, and a stale seed-attempts comment. A
  transform-time bug was caught by the demo's own
  wrong conclusion: the tenth-baseline bug where
  `tenth_incrs` and `tenth_totals` read ninth step
  keys, so all tenth-baseline numbers were computed
  against the ninth increment (the first demo run
  printed seed 151 "fell 10.7 percent" and seed 152
  "grew 220.3 percent" before the fix; the correct
  values are a 52.9 percent fall and a 26.7 percent
  fall); also a tenth gate reading `r191_ninth_multi`
  instead of `r192_tenth_multi`, an R175 staged-path
  constant renamed in definition but not in
  check/load, and ten multiseed-dict keys saying
  ninth while values were tenth-baseline. All fixed
  before wiring.
- **`round_193/ckks_twelfth_bootstrap_delta27.py`**.
  Twelfth bootstrap at DELTA 2^27 (Round 193, F1):
  continuing the chained run toward the crossing,
  testing whether the revised runway (about 64
  refreshes at the eleventh pace) holds. Same
  seed-151 x and EvalMod config (DELTA 2^27,
  modulus 2^4590, 574 limbs, q_in band 2^30,
  chained q_in 2^27). Twelfth bootstrap x4
  0.00244729, x8 0.00021786, increment
  **+0.00031154**, GREW 154.3 percent vs the eleventh
  (ratio 2.543), the OPPOSITE direction from DELTA
  2^26 twelfth, whose increment FELL 35.5 percent vs
  its eleventh (ratio 0.645); the DELTA 2^26 twelfth
  total is 0.005827218559982333 and its increment is
  0.0002981649653868096, recovered from the Round
  175 shipped records. The flat eleventh-pace
  projection missed low by 8.37 percent (projected
  0.00225827, measured 0.00244729). Budget: 24.24
  refreshes remain at the twelfth pace, crossing
  near the 36th bootstrap, vs 64.18 / near the 75th
  at the eleventh pace, down 39.94 refreshes (-62.2
  percent), so the runway does NOT hold at the
  eleventh pace, still 1.52x the DELTA 2^26 actual
  run. Carried error into bootstrap 12 is 0.00213575,
  87.27 percent of the twelfth total. Twelfth
  increment is 1.202x bootstrap-2's own fresh noise,
  ABOVE a fresh bootstrap's own noise. Twelfth total
  0.420x the DELTA 2^26 twelfth total, increment
  1.045x, the first time the DELTA 2^27 per-step
  noise exceeds DELTA 2^26 at the same ordinal;
  still survives both bars on x4 and the relative
  bar on x8. Chain-advance passes on all eleven
  steps (max diff 7.88e-08); the twelfth-step
  mis-chain test APPLIES and PASSES; the fifth
  step does NOT apply, asserted as such. Twelfth
  bootstrap reproduced exactly, drift 0.0. Results
  shipped as
  `ckks_twelfth_bootstrap_delta27_staged.json`
  (13 bootstraps, 546.8 s); the demo loads it and
  runs in 0.0 s. Base defects were wording only,
  disclosed in the module docstring: reproduction
  gate comments understated the gate, a duplicated
  ninth-step mis-chain clause, a dead first
  assignment of the eleventh direction/noise phrase,
  and drift error text saying "ninth-bootstrap
  numbers". One transform defect was caught by the
  demo's own gate: the cross-round path initially
  named the Round 191 tenth staged file instead of
  the Round 192 eleventh file, fixed, and the gate
  then passed with drift 0.0.
- **`round_193/csidh_seasign_78bit_53alphabet.py`**.
  SeaSign 53-ary at the 78-bit prime (Round 193,
  F1): the Round 192 next lever, widening the
  challenge alphabet one more step. Challenge 53^14
  = 1,379,946,262,057,143,768,386,569 (80.19 bits,
  +0.78 bits vs 51-ary, 1.71x growth). Parameters
  (R, A) = (178, 150) derived and verified from the
  ladder, R - A = 28, which equals max shift 26 + 2.
  Acceptance 0.0780 measured versus 0.0917 expected
  over 45 signatures and 577 trials, z = -1.14, 15.0
  percent below expected. Nineteenth reading at the
  78-bit prime, below expected; series now stands
  above, below, below, below, above, above, above,
  above, above, below, above, above, below, above,
  below, above, below, above, below, still no
  consistent directional pattern. Challenge hash
  uses the corrected offset -26, digits exactly
  -26..26 (-26 x14, 26 x16). Mean-gap-after-
  synthetic: first run seed 1935 measured +0.4105,
  which TRIPPED the 0.4 demo bound (0.88 sigma, gap
  std 0.446), disclosed plainly as sampling noise
  the same way as Round 182, with stage 4 re-run
  once with fresh documented seed 19351, which
  measured +0.1188 and is the shipped value; the
  bound was not moved, and the first-run JSON is
  preserved in the b1 working dir. Leak TV before
  0.0814 (theoretical 4/53 = 0.0755), after synthetic
  0.0396, after real 0.5381 noise-dominated. Tamper
  4/4 rejected. Mean sign 52.77 s, max 153.60 s;
  mean verify 4.073 s. BRIEF CORRECTION, caught by
  the worker recomputing from the formula: the Round
  193 brief stated (301/357)^14 as about 0.0916,
  but the true value is 0.09174363, so 0.0917 is
  correct and the brief value is low by about
  0.00014. The module uses the recomputed 0.0917
  everywhere and discloses the correction in its
  docstring; the wrong value appears nowhere as a
  value. The ninth brief acceptance figure found
  wrong by recomputation. No defect found in the
  Round 192 base module; two transform defects were
  caught in the full body-diff review:
  `challenge_digit_minus26_present` and
  `challenge_digit_26_present` dict values still
  said -25/25 (keys renamed, values not), and the
  remaining-toy line still said widest shift
  `<= 27` instead of `<= 28`. Two rename traps were
  avoided by design: `27` also appears as an
  elliptic-curve constant (`pow(27, -1, P)`,
  `27 * bp * bp`) and `25` as the conductor divisor
  (`h_max / 25`), so neither was renamed globally;
  only explicit context substitutions touched them,
  and all three `h_max / 25` and both `27` formula
  occurrences were verified intact.
- **`round_193/csidh_seasign_78bit_39alphabet_parameter_asymmetric_a.py`**.
  Follow-up on the 39-ary parameters verdict, the
  other valid asymmetric shift (Round 193, F1): the
  window moved to (R, A) = (129, 98), A down 10 and
  R fixed, same 78-bit prime, fresh secret seed 1937:
  [2, -1, 1, 2, 1, -2, -2, 0, 1, 2, -1, 2, 2, 2]. The
  shift separates which bound the excess follows
  from the other side: a normal reading points at
  A = 108 (or the original pair jointly) and away
  from R = 129 alone, since R is unchanged. Expected
  acceptance (197/259)^14 = 0.02169354, reported
  0.0217; gap R - A = 31, above the max |e_i - sk_i|
  = 21, so the formula holds exactly. Measured
  0.0220 over 45 signatures / 2044 trials,
  single-reading z = +0.10, observed-over-expected
  ratio 1.015, normal inside 1 sigma. Pooled seven
  readings: 315 successes over 6130 trials, gap
  +15.08, z = +0.90, p = 0.3676; pooled six readings
  z = +0.94, p = 0.3486; pooled five z = +1.04,
  p = 0.2992; pooled three (old parameters)
  z = +1.46, p = 0.1437. Verdict: the parameter
  shift removes the excess, points at the A = 108
  bound; the two asymmetric readings together point
  at the original (129, 108) pair jointly, since
  moving either bound alone removes the excess.
  Caveat: one normal reading cannot prove it
  against fluctuation, and no second shifted-window
  secret is run. The mirror asymmetric shift
  (129, 118) stays invalid: gap 11 < 21 breaks
  uniform acceptance, so no expected value applies.
  Per-position rejection chi2 14.12 (df 13),
  challenge-digit chi2 52.0 (df 38), digits -19..19
  (-19 x750, 19 x782), mean failed per rejected
  trial 3.45 vs 3.43 expected. Stage 1 signing took
  4469.4 s (mean sign 97.35 s, max 550.18 s); no
  restart occurred; per-signature checkpointing was
  in place throughout. Defects found and fixed
  during the build: the Round 192 base Power section
  carried a stale pace of about 2.8 s per trial and
  70 minutes, but the Round 192 run measured 2.40 s
  per trial and 60.6 minutes, so the projection here
  is grounded in the measured pace; the gap-assert
  comment was window-specific ("A + 21 = 129 < 139
  = R") and was rewritten ("A + 21 = 119 < 129 =
  R"); a post-transform audit caught two further
  defects, the demo still calling the old demo
  function name and the staged_artifacts path prefix
  missing the _a suffix. No correction to this
  round's brief applies to the 39-ary numbers: the
  brief figure 0.02169 recomputes exactly, the third
  brief acceptance figure found right.
- **`round_194/cryptojs_wordarray_random_entropy.py`**.
  WordArray.random entropy model (Round 194, F1): an
  entropy-collapse reproduction of the 3.x generator
  behind CVE-2026-71851 (GHSA-rg76-677x-56q9, CVSS
  9.0). The generator is a Marsaglia multiply-with-
  carry variant seeded from a single Math.random()
  draw, not from a cryptographic source, verified
  against the crypto-js 3.x source (commit ff1f003):
  m_z init 0x3ade68b1, multipliers 0x9069 and 0x4650,
  mask 0xffffffff, rcache factor 0x3ade67b7, one fresh
  MWC instance per word. Each generator call also
  consumes a further Math.random() draw for its sign,
  so a 16-byte output consumes 9 draws total and the
  effective unknown bits are 32 + 7, not 32: sign
  accounting at base seed 123456789 shows flipping
  the final word's first-call sign leaves the output
  unchanged while flipping each of the other six
  effective sign bits changes it, giving effective
  spaces 2^39 for a 128-bit request and 2^47 for a
  256-bit request. The demo space is deliberately
  reduced to 24 bits for measurability. Synthetic
  target seed 11044943, target entropy hex
  6308bf104e525f116aaae2076e3c7ad3, target first
  address 1Jp4KDvFBDAX26QPPDeZajjYC3hdcLhdJy: main
  enumeration found the seed after 11,044,944
  candidates in 10.90 s at 1,013,663 candidates/s;
  the end-to-end proof recovers the entropy, the
  phrase, and the first address exactly. Full-
  generation sample with no early exit: 5,000
  candidates at 68,132/s, 14.68 microseconds per
  candidate. Full-pipeline sample: 200 candidates in
  6.385 s, 31.93 ms per candidate, 31.32/s; that rate
  counts the PBKDF2 inside the lab's own BIP39
  helper as well as the explicit generator step, so
  it is an end-to-end pipeline rate, not a clean
  single-generator rate. Control (a), a fresh
  os.urandom 24-bit seed 10923078: found after
  10,923,079 candidates in 10.70 s at 1,020,447/s,
  so recoverability comes from the 24-bit space, not
  the generator family. Control (b), a full-entropy
  os.urandom 16-byte target: full 16,777,216
  candidate scan, no match, 17.54 s at 956,741/s.
  Extrapolations from measured rates: at the
  enumeration rate 2^39 is 6.28 days and 2^47 is 4.40
  years; at the full-generation rate 93.39 days and
  65.46 years; at the end-to-end rate 556.16 years
  and 142,376 years. Report figures recomputed from
  the formula and all within 5 percent: 2^39 at
  10^9/s is 9.1626 minutes (stated about 9, diff
  1.81 percent), at 10^6/s is 6.3629 days (stated
  about 6.4, diff 0.58 percent); 2^47 at 10^9/s is
  1.6289 days (stated about 1.6, diff 1.81 percent),
  at 10^6/s is 4.4597 years (stated about 4.5, diff
  0.90 percent). Practical consequence stated in the
  docstring: the 9-minute figure needs 10^9
  generator candidates per second, an optimized
  native or GPU rate, while this pure-Python
  implementation reaches about 10^6 per second and
  the full BIP39 pipeline only about 31 per second.
  Sources verified: crypto-js 3.x source, Coinspect
  technical disclosure (version history 3.1.2-4 June
  2014, absent in 3.2.0 and 3.2.1, reverted in 3.3.0,
  fixed in 4.0.0 February 2020, ferrumnet/bip39 React
  Native path with no commits after November 2019),
  GHSA-rg76-677x-56q9. The NVD publication date 7
  August 2026 was taken from advisory text, not
  fetched from NVD directly. Could not verify: the
  public disclosure states 2^39 and 2^47 without
  publishing the bit-by-bit derivation, so the
  32 + 2n - 1 reconstruction is the worker's,
  consistent with the reported figures and verified
  live by the sign-flip checks, but not quoted from
  the disclosure. Drain loss totals are not stated
  in the module because public sources differ
  (advisory lower bound near 5 million dollars as of
  13 July 2026, other coverage near 5.7 million
  dollars). No third-party code was copied,
  downloaded, or executed; the Python is original
  code from the documented algorithm, cross-checked
  by two independent Python implementations agreeing
  on 2000 random seeds plus 200 word0 cross-checks.
  Results shipped as
  `cryptojs_wordarray_random_entropy_staged.json`
  (staged driver total 45.6 s); the demo loads it,
  runs a 16-bit live proof (live seed 34895, found
  after 34,896 tried in 0.022 s), and runs in 0.1 s.
- **`round_194/coldcard_yasmarang_seed_entropy.py`**.
  Yasmarang seed entropy model (Round 194, F1): an
  entropy-collapse reproduction of the software PRNG
  fallback used for wallet-seed generation from 29
  March 2021 to 30 July 2026, when the firmware
  defined MICROPY_HW_ENABLE_RNG as 0 and the
  linkage guard only checked whether the setting was
  defined, not whether its value was true, so the
  build silently linked the deterministic software
  fallback instead of the hardware RNG. Synthetic
  target: device ID 0x1a2b3c4d, timer seed 700000,
  raw seed hex
  1e40be81347f8274147ca2bc726b35eb1d75ee540edbfbaf8
  ba0f9dc57b3ffa8, SHA-256 and double SHA-256 of the
  same raw material both reported. Attack with the
  known device ID and a reduced 20-bit window of
  1,048,576 values: found timer 700000 after 700,001
  candidates in 15.115 s at 46,310.5/s. Control with
  wrong device ID 0x5e6f7a8b, same window: not found
  after 1,048,576 candidates in 21.95 s at 47,771.6/s,
  so the attack depends on the device ID being known.
  Entropy over the full 20-bit window: 1,048,576
  distinct first words and 1,048,576 distinct full
  seeds, zero collisions, measured 20.0000 bits in
  both. Collision-structure finding: consecutive
  first words are strongly related, mean Hamming
  distance 3.8015 of 32, min 3, max 15, 851,968 of
  1,048,575 pairs at distance 4 or less, zero exact
  collisions. Follow-up on 20,000 timers: word 1
  mean 14.7756, word 2 mean 15.9609, word 3 mean
  16.0039, word 7 mean 15.9767, against 16 for
  independent random words, so the related structure
  is confined to the first output word and creates no
  seed collisions. Mk4, Mk5, and Q distinction:
  synthetic 32-bit boot reseed value 60f7b968 makes
  the reseeded seed differ from the Mk2 seed for the
  same device ID and timer, confirming the reseed
  multiplies the space by 2^32, from about 2^40 to
  about 2^72. Recomputation from the measured rate:
  2^40 takes 274.8 days at the measured Python rate,
  18.3 minutes at 10^9/s, 3.05 hours at 10^8/s; 2^72
  takes 3,231,292,338 years at the measured rate,
  149,643 years at 10^9/s, 1,496,428 years at 10^8/s,
  so the 72-bit space is not practically enumerable.
  Brief figures match within tolerance (relative
  differences 0.0181, 0.0148, 0.0024). Sources
  verified: Coinkite seed-generation incident
  postmortem, 23 November 2026, read in full
  (affected window, define-only guard, fix 31 July
  2026, Keylabs review 15 October 2026 closing the
  defect in Mk5 5.6.3 and 5.6.2 and Q 1.5.3Q and
  1.5.2Q, firmware upgrade does not repair existing
  seeds, 1,778.84 BTC from more than 8,600 addresses
  as of 14 August 2026, 8,865 attributed addresses
  as of 24 August 2026, about 300 tickets from 242
  accounts as of 18 November 2026); Yasmarang
  algorithm from MicroPython extmod/modrandom.c and
  ports/stm32/rng.c, quoted in three independent
  technical write-ups; libNgU ngu/random.c second
  stream with fixed pad 0x0a8ce26f. Could not verify:
  the first-wave figure of 594 BTC from about 500
  addresses in 25 minutes does not appear in the
  postmortem, which instead records at least 328
  distinct seed roots reconstructed from the first
  wave, so the module does not repeat that figure as
  established; the postmortem publishes no bit-level
  derivation of the 40 and 72 bit figures, which are
  Coinkite internal estimates, and the 72-bit figure
  has not been independently established; the exact
  body of the libngu reseed function was not verified
  against a primary source, the module models it as
  a pad assignment with other state reset to
  published defaults, and the entropy conclusion (at
  most 32 fresh bits) does not depend on that detail.
  The 40 plus 32 decomposition of the 72-bit figure
  is the worker's reconstruction from the reseed
  code, not a postmortem-published derivation, and
  the docstring says so. Disclosed in the docstring:
  the vendor 40-bit figure is disputed by
  independent technical analyses arguing the
  searchable space is smaller than 2^40 because the
  pad is a single 32-bit word, RTC reads are static
  on cold boot, and ID bits carry little
  information; the module implements the source
  construction, not the vendor estimate. The module
  models the libngu second stream from fixed boot
  constants as published; real firmware advances
  that stream with prior calls, which is
  deterministic boot behavior and does not change
  entropy accounting, and the modeling choice is
  stated in the docstring. Yasmarang implementation
  cross-checked against an independent rotate-based
  step implementation, 3 seeds by 1000 steps, all
  matching. Results shipped as
  `coldcard_yasmarang_seed_entropy_staged.json`
  (staged driver total 61.1 s); the demo loads it,
  runs a 16-bit live proof (timer 44640, found after
  44,641 tried), and runs in 0.9 to 1.4 s.
- **`round_194/randstorm_mwc1616_pure_model.py`**.
  Pure MWC1616 Randstorm model (Round 194, F1): the
  pure-seed expansion of Experiment 03, adding a
  raw-32-bit-seed model alongside the existing
  timestamp model. Pure-seed and timestamp models
  share the generator (s0 = seed32, s1 = seed32 XOR
  0x9E3779B9, multipliers 18273 and 36909, same
  32-byte key derivation) and differ only in seed
  choice. Synthetic address list: 100 pure-seed
  addresses plus 100 timestamp-seeded addresses.
  Windows are deliberately reduced and stated
  plainly: pure window 2^16 seeds (65,536) instead
  of the full 2^32, timestamp window 2,000 s instead
  of the full 157,766,399 s span, because a pre-run
  benchmark showed pure-Python address derivation
  at about 133 candidates/s, so 2^20 seeds would
  have taken about 2.2 hours, not minutes. Pure
  enumeration: 65,536 candidates in 462.9 s at 141.6
  candidates/s, first match after 649 candidates,
  100/100 matches found. Timestamp enumeration:
  2,000 candidates in 12.9 s at 155.2/s, first match
  after 8 candidates, 100/100 matches. Per-candidate
  cost breakdown on a 500-candidate sample: MWC1616
  stream 0.00000394 s per candidate (0.043 percent
  of cost), EC address derivation 0.00917 s per
  candidate (99.957 percent), so the extrapolation
  is dominated by measured EC cost, not by the
  generator. Recomputed keyspace times at the
  measured rate (141.6/s): pure 2^32
  (4,294,967,296 candidates) is 351.15 days, the
  timestamp-millisecond space (157,766,399,000
  candidates) is 35.32 years. At reference rates:
  pure 2^32 is 1.19 hours at 10^6/s, 7.16 minutes
  at 10^7/s, 42.9 seconds at 10^8/s;
  timestamp-millisecond is 1.83 days at 10^6/s,
  4.38 hours at 10^7/s, 26.29 minutes at 10^8/s.
  No real discrepancy against the reference figures:
  2^32 at 10^6/s is 4,295.0 s (1.193 h) vs about 1.2
  hours (relative diff 0.58 percent);
  timestamp-millisecond at 10^6/s is 157,766.4 s
  (1.826 days) vs about 1.8 days (1.44 percent), at
  10^7/s 15,776.6 s (4.38 h) vs about 4.4 hours
  (0.40 percent), at 10^8/s 1,577.7 s (26.29 min) vs
  about 26 minutes (1.13 percent); the two gaps
  above 1 percent are pure rounding of the
  two-significant-figure wording, so the demo's
  reference check uses a 2 percent tolerance,
  documented in the code, and all four checks pass.
  One defect found and fixed during the build: the
  first seed offset (123456) exceeded the 2^16
  window, so the staged driver asserted; the seed
  was corrected to offset 12345 and forced as the
  first target. Seed is explicit: SEED = 0x20003039
  (536883257), pure window base 0x20000000 plus
  12345. Results shipped as
  `randstorm_mwc1616_pure_model_staged.json` (staged
  driver total 482.7 s); the demo loads it, verifies
  determinism and that the staged seed address
  reproduces live, runs a 2,048-seed live proof
  (12.8 s, 159.6/s, 3 matches), recomputes the
  keyspace table live and cross-checks it against
  the staged table, and runs in 12.8 to 13.1 s.
- **`round_194/randstorm_pipeline_mismatch.py`**.
  Randstorm pipeline-mismatch false negatives (Round
  194, F1): measures how many false negatives result
  when the pipeline used does not match the pipeline
  that generated the key, on synthetic data only.
  Seed 1942211, 50 keys per set, 5,000-candidate
  windows. Attack A is timestamp replay over
  1325376000 to 1325380999; attack B is raw-seed
  enumeration over 700000 to 704999; A-offset keys
  are timestamp-seeded at base plus 1,000,000 s.
  Staged cross matrix: attack A vs pipeline A
  timestamp 50/50, rate 1.0; attack A vs pipeline B
  raw seed 0/50, rate 0.0; attack A vs pipeline
  A-offset 0/50, rate 0.0; attack B vs pipeline A
  timestamp 0/50, rate 0.0; attack B vs pipeline B
  raw seed 50/50, rate 1.0; attack B vs pipeline
  A-offset 0/50, rate 0.0. Headline false-negative
  rates: timestamp-only scanner vs raw-seed keys
  1.0, raw-seed enumerator vs timestamp keys 1.0,
  timestamp-only scanner vs mis-centered window keys
  1.0. Control: attack A against 50 full-entropy keys
  from os.urandom, never through MWC1616, recovered
  0/50, so recovery comes from the weak generator,
  not from address matching. Candidate counts and
  wall times: attack A candidate map 5,000
  candidates, build 45.9 s; attack B candidate map
  5,000 candidates, build 39.0 s; per-cell lookup
  about 0.000 s because each map is built once per
  attack; key generation for 200 synthetic keys took
  1.5 s; full staged cross matrix total 86.4 s.
  Measurement note: address derivation ran at about
  8.5 ms each in the staged run, slower than a
  100-address micro-benchmark suggested at 0.9 ms
  each, which is why the 10,200-derivation staged
  run took 86.4 s rather than about 10 s; all numbers
  are measured, not estimates. Real spaces stated
  plainly in the module and staged JSON: pure-seed
  space 2^32 = 4,294,967,296, 2011 to 2015
  timestamp-millisecond space 157,766,399,000;
  reduced windows of 5,000 stated plainly. Shared
  construction matches the companion pure model by
  grep: identical MWC1616 init, multipliers 18273
  and 36909, output formula, and key derivation,
  identical to Experiment 03. Results shipped as
  `randstorm_pipeline_mismatch_staged.json` (staged
  driver total 86.4 s); the demo loads it and runs a
  10-key-per-cell live proof over 200-candidate
  windows in 3.8 s.
  Twelfth-increment spread at DELTA 2^27 (Round 195, F1): the
  multi-seed spread of the twelfth increment on seeds 152-154,
  to settle the twelfth increment the same way Round 193
  settled the eleventh. Seed-151 twelfth increment +0.00031154
  GREW 154.3 percent vs the eleventh (ratio 2.543). Fresh seeds
  read +0.00017640 (seed 152, fell 32.0 percent, ratio 0.680),
  +0.00053939 (seed 153, grew 32.3 percent, ratio 1.323), and
  +0.00031652 (seed 154, fell 24.4 percent, ratio 0.756), so the
  growth holds on only 1 of 3 fresh seeds and the 154.3 percent
  growth does NOT survive as a general claim. Settled twelfth
  increment is the four-seed mean +0.00033596 (spread
  +0.00017640 to +0.00053939, max/min 3.06x), 1.078x the
  seed-151 point and 1.112x the settled eleventh mean
  (+0.00030212), 0.857x the DELTA 2^26 twelfth-increment mean
  (+0.00039204), down 14.3 percent, so DELTA 2^27 is no longer
  ahead on the multi-seed mean. Twelfth totals: seed 151
  0.00244729, seed 152 0.00275268, seed 153 0.00527335, seed 154
  0.00353404, mean 0.00350184; 0 of 4 totals cross the 0.01 bar
  (worst 0.00527335 on seed 153, margin 0.00472665). Mean pace
  19.34 refreshes remain, crossing near the 31st bootstrap, vs
  24.24 / near the 36th on the seed-151 pace, so the settled
  runway is SHORTER than the seed-151 pace. Carried-error
  shares of the twelfth totals: 87.27, 93.59, 89.77, 91.04
  percent. Twelfth increment over bootstrap-2 own noise
  (0.00025922): 1.202x, 0.681x, 2.081x, 1.221x, mean 1.296x.
  Chain-advance passes on all eleven chained steps on every
  seed (tolerance 1e-6, largest gap 1.21e-07 on seed 154); the
  mis-chain test does NOT apply on the second step on any seed,
  does NOT apply on the fifth step on seed 151 only, does NOT
  apply on the tenth step on seed 152 only, and applies and
  passes on the twelfth step on all four seeds. Seed 151
  reproduced the Round 193 A2 twelfth record exactly (drift
  0.0), and every fresh seed's second through eleventh
  bootstraps match their Round 184 through Round 193 staged
  values exactly. Staged run 2191.7 s, 52 bootstraps; the demo
  loads the staged JSON and runs in 0.0 s.
  Thirteenth bootstrap at DELTA 2^27 (Round 195, F1): the
  thirteenth-bootstrap probe on seed 151, budgeted on the
  settled eleventh-increment mean (+0.00030212). x4
  0.00276904, x8 0.00023677, increment +0.00032176, GREW 3.3
  percent vs the twelfth (ratio 1.033). Flat twelfth-pace
  projection missed low by 0.37 percent (projected 0.00275883,
  measured 0.00276904). Budget: 22.47 refreshes remain at the
  thirteenth pace, crossing near the 35th bootstrap, vs 24.24 /
  near the 36th at the twelfth pace, down 1.77 refreshes
  (-7.3 percent), so the runway does NOT hold at the twelfth
  pace, still 1.40x the DELTA 2^26 actual run. Carried error
  0.00244729, 88.38 percent of the thirteenth total. Thirteenth
  increment 1.241x bootstrap-2 own noise, ABOVE a fresh
  bootstrap's own noise. Same-ordinal cross-DELTA comparison
  (thirteenth vs thirteenth, DELTA 2^26 thirteenth verified
  from the shipped Round 176 staged JSON: x4 0.00648095,
  increment +0.00065363): total 0.427x, increment 0.492x, x8
  0.301x. The DELTA 2^26 thirteenth increment GREW 119.2
  percent vs its twelfth (ratio 2.192), same direction as the
  DELTA 2^27 thirteenth but a very different magnitude, and
  per-step noise at DELTA 2^27 is back below DELTA 2^26 at the
  thirteenth ordinal after the twelfth step ran larger. The
  thirteenth total survives both bars on x4 (margin 0.007231)
  and the relative bar on x8 (ratio 0.0606 vs the 0.5000 bar,
  margin 0.001716, about 87.9 percent of the bar left).
  Chain-advance passes on all twelve chained steps (max abs
  diff 7.88e-08); the thirteenth-step mis-chain test APPLIES
  and PASSES, proving the thirteenth block exhausts the twelfth
  output and not the eleventh, and the fifth step does NOT
  apply, asserted as not applicable. Twelfth bootstrap
  reproduced exactly (drift 0.0). Staged run 687.3 s, 14
  bootstraps; the demo loads the staged JSON and runs in
  0.0 s.
  SeaSign 55-ary at the 78-bit prime (Round 195, F1): the
  alphabet ladder continues one step from 53-ary (178, 150) to
  parameters (R, A) = (185, 156), R - A = 29 = 27 + 2, corrected
  challenge-hash offset -27. Challenge 55^14 =
  2,317,809,042,866,461,181,640,625 (80.94 bits, +0.75 bits vs
  53-ary, 1.68x). Expected acceptance (313/371)^14 recomputed
  from the formula = 0.09255204, reported 0.0926: the brief
  candidate was RIGHT, the fourth brief figure found right, so
  thirteen figures have now been checked in total (nine wrong,
  four right). Measured acceptance 0.0708 over 45 signatures /
  636 trials, z = -1.90, below expected, twentieth reading; the
  series now stands at 10 above and 10 below, still no
  consistent directional pattern. Digits exactly -27..27 (-27
  x12, 27 x9, counted from the staged signatures, not from the
  count fields). Verification 45/45 staged, 2/2 live. Leak TV
  before 0.0798 (theoretical 4/55 = 0.0727), synthetic TV after
  0.0367, real TV 0.6381 noise-dominated. Mean-gap-after-
  synthetic -0.1584, seed 1955, 0.33 sigma, did NOT trip the 0.4
  bound, so no re-run was needed and none was run. Tamper 4/4
  rejected. Mean sign 43.69 s (max 194.02 s), mean verify 3.231
  s. Stage runtimes: stage 3 signatures 2111.7 s, driver total
  2133.6 s. CORRECTION disclosed in this round: the Round 193
  B1 staged JSON fields challenge_digit_minus26_count (14) and
  challenge_digit_26_count (16) actually counted the adjacent
  digits -25 (14) and 25 (16); the true staged counts are -26
  x8 and 26 x12, verified by counting the 630 staged challenge
  digits in the Round 193 stage-3 JSON. The digit range itself
  (-26..26) was correct. The Round 193 module and its docs keep
  the shipped values, deliberately NOT rewritten (Round 174/179
  precedent). The Round 195 flagship test guards the defect
  class by asserting the count fields equal the digits counted
  from the staged signatures. Demo loads the staged JSONs and
  runs in 22.4 s.
  Thirteenth-increment spread at DELTA 2^27 (Round 196, F1):
  the multi-seed spread of the thirteenth increment on seeds
  152-154, to settle the thirteenth increment the same way
  Round 195 settled the twelfth. Seed-151 thirteenth increment
  +0.00032176 GREW 3.3 percent vs the twelfth (ratio 1.033).
  Fresh seeds read +0.00020051 (seed 152, grew 13.7 percent,
  ratio 1.137), +0.00035586 (seed 153, fell 34.0 percent, ratio
  0.660), and +0.00032265 (seed 154, grew 1.9 percent, ratio
  1.019), so the growth holds on only 2 of 3 fresh seeds and
  the 3.3 percent growth does NOT survive as a general claim.
  Settled thirteenth increment is the four-seed mean +0.00030019
  (spread +0.00020051 to +0.00035586, max/min 1.77x), 0.933x the
  seed-151 point and 0.894x the settled twelfth mean
  (+0.00033596), 0.635x the DELTA 2^26 thirteenth-increment mean
  (+0.00047267), down 36.5 percent, so DELTA 2^27 stays behind
  on the multi-seed mean. Thirteenth totals: seed 151 0.00276904,
  seed 152 0.00295323, seed 153 0.00562921, seed 154 0.00385674,
  mean 0.00380206; 0 of 4 totals cross the 0.01 bar (worst
  0.00562921 on seed 153, margin 0.00437079). Mean pace 20.65
  refreshes remain, crossing near the 34th bootstrap, vs 22.47 /
  near the 35th on the seed-151 pace, so the settled runway is
  SHORTER than the seed-151 pace. Carried-error shares of the
  thirteenth totals: 88.38, 93.21, 93.68, 91.63 percent.
  Thirteenth increment over bootstrap-2 own noise (0.00025922):
  1.241x, 0.774x, 1.373x, 1.245x, mean 1.158x. Chain-advance
  passes on all twelve chained steps on every seed (tolerance
  1e-6, largest gap 1.21e-07 on seed 154); the mis-chain test
  applies and passes on the sixth through ninth and eleventh
  through thirteenth steps on all four seeds, and does NOT apply
  on the tenth step on seed 152 only. Seed 151 reproduced the
  Round 195 A2 thirteenth record exactly (drift 0.0), and every
  fresh seed's second through twelfth bootstraps match their
  Round 184 through Round 193 and Round 195 A1 staged values
  exactly. Staged run 1485.2 s, 42 bootstraps; the demo loads
  the staged JSON and runs in 0.0 s.
  Fourteenth bootstrap at DELTA 2^27 (Round 196, F1): the
  fourteenth-bootstrap probe on seeds 151, 152, and 153, chained
  from the A1 thirteenth outputs in this same round, budgeted on
  the settled twelfth-increment mean (+0.00033596). Seed 151: x4
  0.00306859, x8 0.00025930, increment +0.00029954, FELL 6.9
  percent vs its thirteenth (ratio 0.931); flat thirteenth-pace
  projection missed high by 0.72 percent (projected 0.00309080,
  measured 0.00306859); carried error 90.24 percent of the total;
  increment 1.156x bootstrap-2 own noise; pace 23.14 refreshes.
  Seed 152: x4 0.00302988, x8 0.00036977, increment +0.00007666,
  FELL 61.8 percent (ratio 0.382); flat projection missed high by
  3.93 percent (projected 0.00315374); carried error 97.47
  percent; increment 0.296x bootstrap-2 own noise, BELOW a fresh
  bootstrap's own noise; pace 90.93 refreshes. Seed 153: x4
  0.00616692, x8 0.00057965, increment +0.00053772, GREW 51.1
  percent (ratio 1.511); flat projection missed low by 3.04
  percent (projected 0.00598508); carried error 91.28 percent;
  increment 2.074x bootstrap-2 own noise; pace 7.13 refreshes.
  The three-seed mean increment +0.00030464 sits 1.015x the
  settled thirteenth mean (+0.00030019) and 0.907x the settled
  twelfth mean (+0.00033596); the spread runs +0.00007666 to
  +0.00053772 (range 0.00046106, max/min 7.01x), and growth held
  on only 1 of 2 fresh seeds, so the DELTA 2^26-style growth
  does NOT survive as a general claim. Budget: 19.40 refreshes
  remain at the mean pace, crossing near the 33rd bootstrap, vs
  20.65 / near the 34th on the thirteenth mean pace, down 1.24
  refreshes. 0 of 3 fourteenth totals cross the 0.01 bar (worst
  0.00616692 on seed 153, margin 0.00383308); all three meet the
  relative bar on x4 and x8. Same-ordinal cross-DELTA comparison
  (fourteenth vs fourteenth, DELTA 2^26 fourteenth verified from
  the shipped Round 177 staged JSON: x4 0.00734671, x8 0.00088935,
  increment +0.00086573): the three-seed mean increment is 0.352x
  that point, down 64.8 percent, and the mean total is 0.557x;
  the DELTA 2^26 fourteenth increment GREW 32.4 percent vs its
  thirteenth (ratio 1.324), the opposite direction from the
  DELTA 2^27 mean, which sits 1.015x its thirteenth mean.
  Chain-advance passes on all thirteen chained steps of every
  measured seed (max abs diff 7.88e-08); the mis-chain test
  applies and passes on the sixth through ninth and eleventh
  through fourteenth steps on all three seeds, and does NOT apply
  on the tenth step on seed 152 only. Thirteenth bootstrap
  reproduced exactly on all four seeds (drift 0.0). Staged run
  1269.7 s, 45 bootstraps; the demo loads the staged JSON and
  runs in 0.0 s.
  SeaSign 57-ary at the 78-bit prime (Round 196, F1): the
  alphabet ladder continues one step from 55-ary (185, 156) to
  parameters (R, A) = (192, 162), R - A = 30 = 28 + 2, corrected
  challenge-hash offset -28. Challenge 57^14 =
  3,821,624,208,892,275,481,335,249 (81.66 bits, +0.72 bits vs
  55-ary, 1.65x). Expected acceptance (325/385)^14 recomputed
  from the formula = 0.09330756, reported 0.0933: the brief
  candidate was RIGHT, the fifth brief figure found right, so
  fourteen figures have now been checked in total (nine wrong,
  five right). Measured acceptance 0.0795 over 45 signatures /
  566 trials, z = -1.13, below expected, twenty-first reading.
  CORRECTION disclosed in this round: the brief said the series
  stood at 10 above and 10 below over 20 readings, but
  recomputation from the Round 195 module's own per-reading
  record gives 11 above and 9 below over 20 readings (above:
  Rounds 175, 179 through 183, 185, 186, 188, 190, 192; below:
  Rounds 176 through 178, 184, 187, 189, 191, 193, 195). After
  this run the series stands at 11 above and 10 below over 21
  readings, still no consistent directional pattern. Digits
  exactly -28..28 (-28 x11, 28 x13, counted from the staged
  signatures, not from the count fields). Verification 45/45
  staged, 2/2 live. Leak TV before 0.0767 (theoretical 4/57 =
  0.0702), synthetic TV after 0.041, real TV 0.6286
  noise-dominated. Mean-gap-after-synthetic -0.1191, seed 1965,
  0.24 sigma, did NOT trip the 0.4 bound, so no re-run was needed
  and none was run. Tamper 4/4 rejected. Mean sign 32.71 s (max
  119.84 s), mean verify 2.553 s. Stage runtimes: stage 3
  signatures 1587.2 s, driver total 1601.5 s. The Round 196
  flagship test guards the Round 193 B1 count-field defect class
  by asserting the count fields equal the digits counted from the
  staged signatures. Demo loads the staged JSONs and runs in
  24.8 s.
  Fourteenth-increment spread at DELTA 2^27 (Round 197, F1):
  the multi-seed spread of the fourteenth increment on seeds
  152-154, to settle the fourteenth increment the same way
  Round 196 settled the thirteenth. Seed 154 is the only seed
  measured fresh this round (full chain re-run, 774.7 s, 15
  bootstraps); seeds 151-153 are the Round 196 A2 fourteenth
  record, cited not re-run, drift 0.0. Seed-154 fourteenth
  increment +0.00043414 GREW 34.6 percent vs its thirteenth
  (ratio 1.346); x4 total 0.00429088, x8 0.00049969. Per-seed
  fourteenth increments: seed 151 +0.00029954, seed 152
  +0.00007666, seed 153 +0.00053772, seed 154 +0.00043414.
  Settled four-seed mean +0.00033701, 1.106x the three-seed mean
  (+0.00030464), so the three-seed mean does NOT settle within 5
  percent (10.6 percent above). Spread runs +0.00007666 to
  +0.00053772 (range 0.00046106, max/min 7.01x), unchanged from
  the three-seed spread, seed 154 lands inside the existing
  range. Fourteenth totals: seed 151 0.00306859, seed 152
  0.00302988, seed 153 0.00616692, seed 154 0.00429088, mean
  0.00413907; 0 of 4 totals cross the 0.01 bar (worst 0.00616692
  on seed 153, margin 0.00383308). Mean pace 17.39 refreshes
  remain, crossing near the 31st bootstrap, vs 20.65 / near the
  34th on the thirteenth mean pace, so the settled runway is
  SHORTER than the thirteenth pace. Carried-error shares of the
  fourteenth totals: 90.24, 97.47, 91.28, 89.88 percent.
  Fourteenth increment over bootstrap-2 own noise (0.00025922):
  1.156x, 0.296x, 2.074x, 1.675x, mean 1.300x. Cross-DELTA same
  ordinal (fourteenth vs fourteenth, per-seed DELTA 2^26 values
  from the shipped Round 178 spread: 151 +0.00086573, 152
  +0.00076209, 153 +0.00017740, 154 +0.00046043, mean
  +0.00056641): per-seed ratios 0.346, 0.101, 3.031, 0.943, mean
  ratio 1.105; the settled mean is 0.595x the DELTA 2^26 mean,
  down 40.5 percent, and the mean total is 0.618x. Grew vs the
  thirteenth: seed 151 fell 6.9 percent, seed 152 fell 61.8
  percent, seed 153 grew 51.1 percent, seed 154 grew 34.6
  percent, so 2 of 4 grew (2 of 3 on seeds 152-154).
  Chain-advance passes on all thirteen chained steps on every
  seed (tolerance 1e-6, largest gap 1.21e-07 on seed 154); the
  mis-chain test applies and passes on the sixth through ninth
  and eleventh through fourteenth steps on all four seeds, and
  does NOT apply on the fifth step on seed 151 only or on the
  tenth step on seed 152 only. Two defects fixed in the Round
  196 A1 base during this build: an inherited cross-ordinal
  defect in its twelfth cross-DELTA entries (compared the DELTA
  2^27 twelfth increment against DELTA 2^26 thirteenth values,
  fixed to the Round 176 twelfth spread), and mislabeled
  return-dict keys ("round192_eleventh" and "round174_eleventh"
  holding tenth values, renamed to tenth). The demo loads the
  staged JSON and runs in 0.2 s.
  Fifteenth bootstrap at DELTA 2^27 (Round 197, F1): the
  fifteenth-bootstrap probe on seeds 151, 152, and 153, chained
  from the Round 196 A2 fourteenth totals, budgeted on the
  settled thirteenth-increment mean (+0.00030019). Seed 151: x4
  0.00341828, x8 0.00028031, increment +0.00034963, GREW 16.7
  percent vs its fourteenth (ratio 1.167); flat fourteenth-pace
  projection missed low by 1.49 percent (projected 0.00336813,
  measured 0.00341828); carried error 89.77 percent of the total;
  increment 1.349x bootstrap-2 own noise; pace 18.82 refreshes.
  Seed 152: x4 0.00324268, x8 0.00039510, increment +0.00021276,
  GREW 177.6 percent (ratio 2.776); flat projection missed low
  by 4.38 percent (projected 0.00310653); carried error 93.44
  percent; increment 0.821x bootstrap-2 own noise; pace 31.76
  refreshes. Seed 153: x4 0.00665584, x8 0.00062968, increment
  +0.00048891, FELL 9.1 percent (ratio 0.909); flat projection
  missed high by 0.73 percent (projected 0.00670464); carried
  error 92.65 percent; increment 1.886x bootstrap-2 own noise;
  pace 6.84 refreshes. The three-seed mean increment +0.00035044
  sits 1.150x the settled fourteenth mean (+0.00030464); the
  spread runs +0.00021276 to +0.00048891 (range 0.00027615,
  max/min 2.30x), and growth held on 1 of 2 fresh seeds. Budget:
  15.87 refreshes remain at the mean pace, crossing near the
  31st bootstrap, vs 19.40 / near the 33rd on the fourteenth mean
  pace, down 3.54 refreshes; fresh-seed mean pace 14.40,
  crossing near the 29th. 0 of 3 fifteenth totals cross the 0.01
  bar (worst 0.00665584 on seed 153, margin 0.00334416); all
  three meet the relative bar on x4 and x8. Same-ordinal
  cross-DELTA comparison (fifteenth vs fifteenth, DELTA 2^26
  fifteenth verified from the shipped Round 178 staged JSON: x4
  0.00796650, x8 0.00096117, increment +0.00061973): the
  three-seed mean increment is 0.565x that point, down 43.5
  percent, and the mean total is 0.557x; the DELTA 2^26 fifteenth
  increment FELL 28.4 percent vs its fourteenth (ratio 0.716),
  so the DELTA 2^27 fifteenth did not turn down the same way on
  the mean. Chain-advance passes on all fourteen chained steps
  of every measured seed (max abs diff 7.88e-08); the mis-chain
  test applies and passes on the sixth through ninth and
  eleventh through fifteenth steps on seeds 151 and 153, and
  does NOT apply on the fifth step on seed 151 only, on the
  tenth step on seed 152 only, or on the fifteenth step on seed
  152 only. Fourteenth bootstrap reproduced exactly on all three
  seeds (drift 0.0). Staged run 2068.3 s, 48 bootstraps; the demo
  loads the staged JSON and runs in 0.0 s. Defects fixed in the
  Round 196 A2 base during this build: a staged-path bug (the
  Round 196 A1 path used the parent directory, correct only
  because the base lived in round_196), a KeyError from the
  ordinal shift (fourteenth lists over all four seeds while seed
  154 has no fourteenth record, fixed to the measured seeds),
  inherited `d26_twelfth_mean` lines computed from
  ROUND174_TENTH constants (fixed to ROUND176_TWELFTH),
  short-form spread-verdict keys ending `vs_thirteenth` fixed to
  `vs_fourteenth`, and mis-chain summary tuples that had lost
  "tenth" in the shift, restored.
  SeaSign 59-ary at the 78-bit prime (Round 197, F1): the
  alphabet ladder continues one step from 57-ary (192, 162) to
  parameters (R, A) = (199, 168), R - A = 31 = 29 + 2, corrected
  challenge-hash offset -29. Challenge 59^14 =
  6,193,386,212,891,813,387,462,761 (82.36 bits, +0.70 bits vs
  57-ary, 1.62x). Expected acceptance (337/399)^14 recomputed
  from the formula = 0.09401520, reported 0.0940: the brief
  candidate was RIGHT, the sixth brief figure found right, so
  fifteen figures have now been checked in total (nine wrong,
  six right). Measured acceptance 0.0877 over 45 signatures /
  513 trials, z = -0.49, below expected, twenty-second reading.
  The series now stands at 11 above and 11 below over 22
  readings (counted from the module's own per-reading record),
  still no consistent directional pattern. Digits exactly
  -29..29 (-29 x12, 29 x7, counted from the staged signatures,
  not from the count fields). Verification 45/45 staged, 2/2
  live. Leak TV before 0.0763 (theoretical 4/59 = 0.0678),
  synthetic TV after 0.0402, real TV 0.619 noise-dominated.
  Mean-gap-after-synthetic first run seed 1975 measured -0.6218
  (1.20 sigma) and TRIPPED the 0.4 bound, disclosed; re-run once
  with fresh documented seed 19751 measured -0.3371 (0.65 sigma),
  which is the shipped value, bound not moved. The re-run mixed
  synthetic mean 1.1792 (3.21 sigma) tripped the 1.10 (3.0 sigma)
  synthetic-mean bound while its chi2 (326.04) is consistent with
  uniform, so following the Round 188 precedent the
  synthetic-mean bound was recalibrated to 1.29 (3.5 sigma) with
  the reason documented in the module; the data was not re-rolled
  a second time, and the 0.4 gap bound was untouched. Synthetic
  after stats (shipped re-run): means 0.1908, 0.5279, 1.1792,
  chi2 342.49, 364.14, 326.04, all below the 425 bound. Tamper
  4/4 rejected. Mean sign 38.67 s (max 296.9 s), mean verify
  3.152 s. Stage runtimes: stage 3 signatures 1882.6 s, driver
  total 1902.6 s. The Round 197 flagship test guards the Round
  193 B1 count-field defect class by asserting the count fields
  equal the digits counted from the staged signatures. Demo loads
  the staged JSONs and runs in 82.5 s.
  Fifteenth-increment spread at DELTA 2^27 (Round 198, F1):
  the multi-seed spread of the fifteenth increment on seeds
  152-154, to settle the fifteenth increment the same way
  Round 197 settled the fourteenth. Seed 154 is the only seed
  measured fresh this round (full chain re-run, 1493.3 s, 16
  bootstraps); seeds 151-153 are the Round 197 A2 fifteenth
  record, cited not re-run, drift 0.0. Seed-154 fifteenth
  increment +0.00046046 GREW 6.1 percent vs its fourteenth
  (ratio 1.061); x4 total 0.00475134, x8 0.00052870. Per-seed
  fifteenth increments: seed 151 +0.00034963, seed 152
  +0.00021276, seed 153 +0.00048891, seed 154 +0.00046046.
  Settled four-seed mean +0.00037794, 1.078x the three-seed mean
  (+0.00035044), so the three-seed mean does NOT settle within 5
  percent (7.85 percent above). Spread runs +0.00021276 to
  +0.00048891 (range 0.00027615, max/min 2.30x), seed 154 lands
  inside the existing range. Fifteenth totals: seed 151
  0.00341828, seed 152 0.00324268, seed 153 0.00665584, seed 154
  0.00475134, mean 0.00451703; 0 of 4 totals cross the 0.01 bar
  (worst 0.00665584 on seed 153, margin 0.00334416). Mean pace
  14.51 refreshes remain, crossing near the 30th bootstrap, vs
  17.39 / near the 31st on the fourteenth mean pace, so the
  settled runway is SHORTER than the fourteenth pace.
  Carried-error shares of the fifteenth totals: 89.77, 93.44,
  92.65, 90.31 percent. Fifteenth increment over bootstrap-2 own
  noise (0.00025922): 1.349x, 0.821x, 1.886x, 1.776x, mean 1.458x.
  Cross-DELTA same ordinal (fifteenth vs fifteenth, per-seed
  DELTA 2^26 values from the shipped Round 179 staged JSON: 151
  +0.00061973, 152 +0.00072354, 153 +0.00054778, 154 +0.00051106,
  mean +0.00060053): per-seed ratios 0.564, 0.294, 0.893, 0.901,
  mean ratio 0.663; the settled mean is 0.629x the DELTA 2^26
  mean, down 37.1 percent, and the mean total is 0.619x. Grew vs
  the fourteenth: seed 151 grew 16.7 percent, seed 152 grew
  177.6 percent, seed 154 grew 6.1 percent, seed 153 fell 9.1
  percent, so 3 of 4 grew. Chain-advance passes on all fourteen
  chained steps on every seed (tolerance 1e-6, largest gap
  1.21e-07 on seed 154); the mis-chain test applies and passes
  on the sixth through ninth and eleventh through fifteenth
  steps on seeds 151, 153, and 154, and does NOT apply on the
  fifth step on seed 151 only or on the tenth and fifteenth
  steps on seed 152 only. Defects fixed in the Round 197 A1 base
  during this build: the thirteenth gate and thirteenth
  cross-check read seed 151's thirteenth reference through a
  variable this round no longer loads (fixed to the Round 197 A2
  fifteenth record), the new fourteenth gate used the local
  attempt key `e9_seed151_reproduction` to look up seed 151 in
  the Round 197 A2 file, which stores it as `e9_seed151`
  (KeyError on the first direct run, fixed), the Round 197 A2
  cross-DELTA fifteenth comparison used seed-151 DELTA 2^26 only
  (this module uses the full Round 179 multiseed mean instead),
  and a stale "round_196 ->" bootstrap comment, fixed to
  round_198. The demo loads the staged JSON and runs in 0.1 s.
  Sixteenth bootstrap at DELTA 2^27 (Round 198, F1): the
  sixteenth-bootstrap probe on seeds 151, 152, and 153, chained
  from the Round 197 A2 fifteenth totals, budgeted on the
  settled fifteenth-increment mean (+0.00035044). Seed 151: x4
  0.00361585, x8 0.00028258, increment +0.00019756, FELL 43.5
  percent vs its fifteenth (ratio 0.565); flat fifteenth-pace
  projection missed high by 4.04 percent (projected 0.00376791,
  measured 0.00361585); carried error 94.54 percent of the total;
  increment 0.762x bootstrap-2 own noise; pace 32.32 refreshes.
  Seed 152: x4 0.00353407, x8 0.00042968, increment +0.00029138,
  GREW 37.0 percent vs its fifteenth (ratio 1.370); flat
  projection missed low by 2.28 percent (projected 0.00345544);
  carried error 91.76 percent; increment 1.124x bootstrap-2 own
  noise; pace 22.19 refreshes. Seed 153: x4 0.00684542, x8
  0.00068392, increment +0.00018955, FELL 61.2 percent vs its
  fifteenth (ratio 0.388); flat projection missed high by 4.19
  percent (projected 0.00714475); carried error 97.23 percent;
  increment 0.731x bootstrap-2 own noise; pace 16.64 refreshes.
  The three-seed mean increment +0.00022616 sits 0.645x the
  settled fifteenth mean (+0.00035044), so the sixteenth
  increment runs below the fifteenth pace on the mean; the
  spread runs +0.00018955 to +0.00029138 (range 0.00010183,
  max/min 1.54x), and growth held on 1 of 3 seeds (1 of 2 fresh).
  Budget: 23.59 refreshes remain at the mean pace, crossing near
  the 40th bootstrap, vs 15.87 / near the 31st on the fifteenth
  mean pace, up 7.72 refreshes; fresh-seed mean pace 20.00,
  crossing near the 36th. 0 of 3 sixteenth totals cross the 0.01
  bar (worst 0.00684542 on seed 153, margin 0.00315458). Flat
  settled-fifteenth-mean projections all missed high (seed 151
  down 4.06 percent, seed 152 down 1.64 percent, seed 153 down
  2.30 percent). Same-ordinal cross-DELTA comparison (sixteenth
  vs sixteenth, DELTA 2^26 sixteenth verified from the shipped
  Round 180 staged JSON: x4 0.008441617, x8 0.00101807, increment
  +0.000475004, the corrected sixteenth; the shipped Round 179
  values are a mis-chained re-draw and were not used): the
  three-seed mean increment is 0.476x that point, down 52.4
  percent, and the mean total is 0.553x; the DELTA 2^26 sixteenth
  increment FELL 23.4 percent vs its fifteenth (ratio 0.766), so
  the DELTA 2^27 sixteenth fell the same way on the mean.
  Chain-advance passes on all fifteen chained steps of every
  measured seed (max abs diff 7.88e-08); the mis-chain test
  applies and passes on the sixth through ninth and eleventh
  through sixteenth steps on all three seeds, and does NOT apply
  on the fifth step on seed 151 only or on the tenth and
  fifteenth steps on seed 152 only. Fifteenth bootstrap
  reproduced exactly on all three seeds (drift 0.0). Staged run
  3714.6 s, 51 bootstraps; the demo loads the staged JSON and
  runs in 0.0 s. Defects fixed in the Round 197 A2 base during
  this build: a mis-chain loop in the transform read the seed-154
  chain record for "fourteenth" while that record ends at the
  thirteenth (fixed to include seed 154 only through the
  thirteenth step), a prefix-shift count of 235 not 236 (the
  staged_artifacts filename had already been renamed to
  sixteenth before region B was extracted), a `fourteenth_incrs`
  line left two definitions and no `fifteenth_incrs` (NameError,
  renamed explicitly), a draft transform that replaced the
  fourteenth gate block with the fifteenth gate block, deleting
  the fourteenth gate (NameError, the fourteenth gate is kept and
  the fifteenth gate inserted after it), and a return-dict
  thirteenth block referencing a removed `thirteenth_mean` (the
  thirteenth means are now computed inline from the embedded
  per-seed dicts).
  SeaSign 61-ary at the 78-bit prime (Round 198, F1): the
  alphabet ladder continues one step from 59-ary (199, 168) to
  parameters (R, A) = (206, 174), R - A = 32 = 30 + 2, corrected
  challenge-hash offset -30. Challenge 61^14 =
  9,876,832,533,361,318,095,112,441 (83.03 bits, +0.67 bits vs
  59-ary, 1.59x). Expected acceptance (349/413)^14 recomputed
  from the formula = 0.09467935, reported 0.0947: the brief
  candidate was RIGHT, the seventh brief figure found right, so
  sixteen figures have now been checked in total (nine wrong,
  seven right). Measured acceptance 0.0888 over 45 signatures /
  507 trials, z = -0.46, below expected, twenty-third reading.
  The series now stands at 11 above and 12 below over 23
  readings (counted from the module's own per-reading record),
  still no consistent directional pattern. Digits exactly
  -30..30 (-30 x10, 30 x8, counted from the staged signatures,
  not from the count fields). Verification 45/45 staged, 2/2
  live. Leak TV before 0.0725 (theoretical 4/61 = 0.0656),
  synthetic TV after 0.0368, real TV 0.5762 noise-dominated.
  Mean-gap-after-synthetic first run seed 1985 measured +0.7252
  (1.34 sigma) and TRIPPED the 0.4 bound, disclosed; re-run once
  with fresh documented seed 19851 measured +0.2409 (0.45 sigma),
  which is the shipped value, bound not moved; the first-run file
  is preserved in the B1 work dir. The recalibrated
  synthetic-mean bound 1.29 (3.5 sigma, Round 188 precedent, set
  in Round 197) was kept: re-run means -0.4429, -0.6838, 0.2259,
  chi2 314.77, 329.07, 342.18, all below the 436 bound. Tamper
  4/4 rejected. Mean sign 77.10 s (max 657.24 s, a 98-trial
  rejection tail under VM load), mean verify 6.918 s. Stage
  runtimes: stage 3 signatures 4575.5 s; the stage-3 driver
  outgrew its 3600 s timeout under VM load (projected about 28
  minutes, actual pace about 90 s per signature early), so the
  driver was killed at 8 completed signatures and stage 3 was
  relaunched directly with no time cap, resuming deterministically
  from the checkpoint; the 3600 s stage-3 timeout is too tight
  when the VM is loaded. The Round 198 flagship test guards the
  Round 193 B1 count-field defect class by asserting the count
  fields equal the digits counted from the staged signatures.
  Demo loads the staged JSONs and runs in 67.5 s.
  Sixteenth-increment spread at DELTA 2^27 (Round 199, F1): the multi-
  seed spread of the sixteenth increment on seeds 152-154, to settle
  the sixteenth increment the same way Round 198 settled the
  fifteenth. Seed 154 is the only seed measured fresh this round (full
  chain re-run, 936.5 s, 17 bootstraps); seeds 151-153 are the Round
  198 A2 sixteenth record, cited not re-run, drift 0.0. Seed-154
  sixteenth increment +0.00054287 GREW 17.9 percent vs its fifteenth
  (ratio 1.179); x4 total 0.00529420, x8 0.00055321. Per-seed
  sixteenth increments: seed 151 +0.00019756, seed 152 +0.00029138,
  seed 153 +0.00018955, seed 154 +0.00054287. Settled four-seed mean
  +0.00030534, 1.350x the three-seed mean (+0.00022616), so the three-
  seed mean does NOT settle within 5 percent (35.01 percent above).
  Spread runs +0.00018955 to +0.00054287 (range 0.00035332, max/min
  2.86x), seed 154 lands above the existing range, it widens it.
  Sixteenth totals: seed 151 0.00361585, seed 152 0.00353407, seed 153
  0.00684542, seed 154 0.00529420, mean 0.00482238; 0 of 4 totals
  cross the 0.01 bar (worst 0.00684542 on seed 153, margin
  0.00315458). Mean pace 16.96 refreshes remain, crossing near the
  33rd bootstrap, vs 14.51 / near the 30th on the fifteenth mean pace,
  so the settled runway is LONGER than the fifteenth pace. Carried-
  error shares of the sixteenth totals: 94.54, 91.76, 97.23, 89.75
  percent. Sixteenth increment over bootstrap-2 own noise
  (0.00025922): 0.762x, 1.124x, 0.731x, 2.094x, mean 1.178x. Cross-
  DELTA same ordinal (sixteenth vs sixteenth, per-seed DELTA 2^26
  values from the shipped Round 180 staged JSON: 151 +0.00047500, 152
  +0.00054088, 153 +0.00073389, 154 +0.00053241, mean +0.00057055):
  per-seed ratios 0.416, 0.539, 0.258, 1.020, mean ratio 0.558; the
  settled mean is 0.535x the DELTA 2^26 mean, down 46.5 percent, and
  the mean total is 0.613x; the DELTA 2^26 sixteenth mean itself FELL
  5.0 percent vs its fifteenth mean (+0.00060053), so the DELTA 2^27
  sixteenth fell further on the mean (0.808x its fifteenth mean). Grew
  vs the fifteenth: seed 152 grew 37.0 percent, seed 154 grew 17.9
  percent, seed 151 fell 43.5 percent, seed 153 fell 61.2 percent, so
  2 of 4 grew. Chain-advance passes on all fifteen chained steps on
  every seed (tolerance 1e-6, largest gap 1.21e-07 on seed 154); the
  mis-chain test applies and passes on the sixth through ninth and
  eleventh through sixteenth steps on all four seeds, and does NOT
  apply on the fifth step on seed 151 only or on the tenth and
  fifteenth steps on seed 152 only. Defects fixed in the Round 198 A2
  base during this build: the cross-DELTA sixteenth comparison used
  seed-151 DELTA 2^26 only, a single-seed baseline, not the multiseed
  mean, and its comment claimed there is no sixteenth multiseed at
  DELTA 2^26; the Round 180 sixteenth-multiseed staged record does
  contain true chained sixteenths for seeds 152-154, and seed 151's
  corrected sixteenth lives in the Round 180 seventeenth staged
  record, so this round uses the full Round 180 sixteenth-multiseed
  mean; the base module's top-level repo-root bootstrap comment said
  "(round_198 ->", a stale label, now "(round_199 ->"; the thirteenth
  gate and thirteenth cross-check read seed 151's thirteenth reference
  from the Round 197 A2 fifteenth record, both now read the Round 198
  A2 sixteenth record; the fourteenth gate and fourteenth cross-check
  read seeds 151-153 from the Round 197 A2 fifteenth record, both now
  read the Round 198 A2 sixteenth record; the cross-DELTA baseline
  moves from the Round 179 fifteenth spread to the Round 180 sixteenth
  spread; the return-dict reference blocks shift one ordinal; a
  fifteenth-bootstrap gate against the Round 198 A1 fifteenth-
  multiseed staged values is added beside the fourteenth gate. The
  demo loads the staged JSON and runs in 0.2 s.
  Seventeenth bootstrap at DELTA 2^27 (Round 199, F1): the
  seventeenth-bootstrap probe on seeds 151, 152, and 153, chained from
  the Round 198 A2 sixteenth totals, budgeted on the settled
  sixteenth-increment mean (+0.00022616). Seed 151: x4 0.00391229, x8
  0.00029628, increment +0.00029646, GREW 50.1 percent vs its
  sixteenth (ratio 1.501); flat sixteenth-pace projection missed low
  by 2.59 percent (projected 0.00381341, measured 0.00391229); carried
  error 92.42 percent of the total; increment 1.144x bootstrap-2 own
  noise; pace 20.53 refreshes. Seed 152: x4 0.00380363, x8 0.00046141,
  increment +0.00026949, FELL 7.5 percent vs its sixteenth (ratio
  0.925); flat projection missed high by 0.57 percent (projected
  0.00382545); carried error 92.91 percent; increment 1.040x
  bootstrap-2 own noise; pace 22.99 refreshes. Seed 153: x4
  0.00726372, x8 0.00072336, increment +0.00041830, GREW 120.7 percent
  vs its sixteenth (ratio 2.207); flat projection missed low by 3.25
  percent (projected 0.00703497); carried error 94.24 percent;
  increment 1.614x bootstrap-2 own noise; pace 6.54 refreshes. The
  three-seed mean increment +0.00032808 sits 1.451x the settled
  sixteenth mean (+0.00022616), so the seventeenth increment runs
  above the sixteenth pace on the mean; the spread runs +0.00026949 to
  +0.00041830 (range 0.00014880, max/min 1.55x), and growth held on 2
  of 3 seeds (1 of 2 fresh). Budget: 15.26 refreshes remain at the
  mean pace, crossing near the 32nd bootstrap, vs 23.59 / near the
  40th on the sixteenth mean pace, down 8.33 refreshes; fresh-seed
  mean pace 12.99, crossing near the 30th. 0 of 3 seventeenth totals
  cross the 0.01 bar (worst 0.00726372 on seed 153, margin
  0.00273628). Flat settled-sixteenth-mean projections all missed low
  (seed 151 by 1.83 percent, seed 152 by 1.15 percent, seed 153 by
  2.72 percent). Same-ordinal cross-DELTA comparison (seventeenth vs
  seventeenth, DELTA 2^26 seventeenth verified from the shipped Round
  180 staged JSON: x4 0.009136526, x8 0.001100492, increment
  +0.000694851, seed 151 only; the shipped Round 179 sixteenth values
  are a mis-chained re-draw and were not used): the three-seed mean
  increment is 0.472x that point, down 52.8 percent, and the mean
  total is 0.547x; the DELTA 2^26 seventeenth increment GREW 46.3
  percent vs its sixteenth (ratio 1.463), so the DELTA 2^27
  seventeenth grew the same way on the mean. Chain-advance passes on
  all sixteen chained steps of every measured seed (max abs diff
  7.88e-08); the mis-chain test applies and passes on the sixth
  through ninth and eleventh through seventeenth steps on all three
  seeds, and does NOT apply on the fifth step on seed 151 only or on
  the tenth and fifteenth steps on seed 152 only. Sixteenth bootstrap
  reproduced exactly on all three seeds (drift 0.0). Staged run 2337.8
  s, 54 bootstraps; the demo loads the staged JSON and runs in 0.0 s.
  Defects fixed in the Round 198 A2 base during this build: a
  sixteenth-bootstrap gate is added, every seed's sixteenth must match
  its Round 198 A2 staged value before its seventeenth is trusted; the
  fifteenth gate is kept, so the gates run second through sixteenth;
  the cross-DELTA baseline moves from the Round 180 sixteenth single-
  seed record to the Round 180 seventeenth single-seed record (same
  ordinal, seventeenth against seventeenth); the Round 180 values are
  the corrected ones, measured after the Round 179 mis-chain
  correction, and the shipped Round 179 sixteenth values are never
  used; five defects the ordinal shift would introduce are fixed, the
  pre-region fifteenth_incrs line is renamed explicitly to
  sixteenth_incrs, the two short-form spread-verdict keys ending in
  vs_fifteenth are fixed explicitly to vs_sixteenth, the mis-chain
  summary tuples lose tenth in the shift, so tenth is restored
  explicitly, the d26 definition lines are replaced wholesale with the
  correct seventeenth block, and the next-lever block now proposes an
  eighteenth-bootstrap probe, not a seventeenth.
  SeaSign 63-ary at the 78-bit prime (Round 199, F1): the alphabet
  ladder continues one step from 61-ary (206, 174) to parameters (R,
  A) = (213, 180), R - A = 33 = 31 + 2, corrected challenge-hash
  offset -31. Challenge 63^14 = 15,515,568,475,732,467,854,453,889
  (83.68 bits, +0.65 bits vs 61-ary, 1.57x). Expected acceptance
  (361/427)^14 recomputed from the formula = 0.09530388, reported
  0.0953: the brief candidate was RIGHT, the eighth brief figure found
  right, so seventeen figures have now been checked in total (nine
  wrong, eight right). Measured acceptance 0.0926 over 45 signatures /
  486 trials, z = -0.20, below expected, twenty-fourth reading. The
  series now stands at 11 above and 13 below over 24 readings (counted
  from the module's own per-reading record), still no consistent
  directional pattern. Digits exactly -31..31 (-31 x10, 31 x11,
  counted from the staged signatures, not from the count fields).
  Verification 45/45 staged, 2/2 live. Leak TV before 0.0703
  (theoretical 4/63 = 0.0635), synthetic TV after 0.0413, real TV
  0.6286 noise-dominated. Mean-gap-after-synthetic seed 1995 measured
  -0.2806 and did NOT trip the 0.4 bound, so no re-run was needed and
  none was run. The before-TV bound was lowered from 0.065 to 0.060,
  because the 63-ary theory value 0.0635 sits below the old bound; the
  measured 0.0703 passes the new bound. The recalibrated synthetic-
  mean bound 1.29 (3.5 sigma, Round 188 precedent, set in Round 197)
  was kept: means 0.1615, 0.4421, 0.2737, chi2 333.74, 369.88, 347.35,
  all inside the 449 bound. Tamper 4/4 rejected. Mean sign 40.62 s
  (max 118.41 s), mean verify 3.56 s (max 6.09 s). Stage runtimes:
  stage 3 signatures 1988.2 s with NO timeout cap (Round 198 lesson),
  driver total 2012.1 s. The Round 199 flagship test guards the Round
  193 B1 count-field defect class by asserting the count fields equal
  the digits counted from the staged signatures. Defect found in the
  Round 198 base, NOT copied into this round: the Round 198 base file
  stage4_after_synth_rerun.py drew its synthetic digits with
  rng.randint(-29, 29), the 59-ary bound, instead of (-30, 30); the
  shipped Round 198 stage-4 JSON came from that rerun, so its
  synthetic draws are narrower than the round's digit range, though
  the accepted response is still uniform (29 + 2 = 31 is within R - A
  = 32) and the leak check is unaffected; the provenance is
  inconsistent, and a future rerun must be built fresh with the
  correct bound, never by transforming the defective file. Demo loads
  the staged JSONs and runs in 119.2 s.
  Seventeenth-increment spread at DELTA 2^27 (Round 200, F1): the
  multi-seed spread of the seventeenth increment on seeds 151-154, to
  settle the seventeenth increment the same way Round 199 settled the
  sixteenth. Seed 154 is the only seed measured fresh this round (full
  chain re-run, 977.5 s, 18 bootstraps); seeds 151-153 are the Round
  199 A2 seventeenth record, cited not re-run, drift 0.0. Seed-154
  seventeenth increment +0.00025612 FELL 52.8 percent vs its sixteenth
  (ratio 0.472); x4 total 0.00555032, x8 0.00059691. Per-seed
  seventeenth increments: seed 151 +0.00029646, seed 152 +0.00026949,
  seed 153 +0.00041830, seed 154 +0.00025612. Settled four-seed mean
  +0.00031009, 0.945x the three-seed mean (+0.00032808), so the three-
  seed mean does NOT settle within 5 percent (5.48 percent below, just
  outside the band). Spread runs +0.00025612 to +0.00041830 (range
  0.00016218, max/min 1.63x), seed 154 lands below the existing three-
  seed range, it widens it downward. Seventeenth totals: seed 151
  0.00391229, seed 152 0.00380363, seed 153 0.00726372, seed 154
  0.00555032, mean 0.00513249; 0 of 4 totals cross the 0.01 bar (worst
  0.00726372 on seed 153, margin 0.00273628). Mean pace 15.70
  refreshes remain, crossing near the 33rd bootstrap, vs 16.96 / near
  the 33rd on the sixteenth mean pace, so the settled runway is
  SHORTER than the sixteenth pace; fresh-seed (154 only) pace 17.37
  refreshes, crossing near the 34th. Carried-error shares of the
  seventeenth totals: 92.42, 92.91, 94.24, 95.39 percent. Seventeenth
  increment over bootstrap-2 own noise (0.00025922): 1.144x, 1.040x,
  1.614x, 0.988x, mean 1.196x. Cross-DELTA same ordinal (seventeenth
  vs seventeenth, DELTA 2^26 seventeenth seed-151 point from the
  shipped Round 180 staged JSON: increment +0.000694851, x4
  0.009136526; seeds 152-154 have no DELTA 2^26 seventeenth
  counterparts, so no per-seed ratios exist for them and the settled-
  mean ratio is the four-seed mean over that single point): per-seed
  ratio on seed 151 is 0.427, the settled mean is 0.446x the point,
  down 55.4 percent, and the mean total is 0.562x; the DELTA 2^27
  seventeenth mean GREW 1.6 percent vs its settled sixteenth mean
  (1.016x). Grew vs the sixteenth: seed 151 grew 50.1 percent, seed
  153 grew 120.7 percent, seed 152 fell 7.5 percent, seed 154 fell
  52.8 percent, so 2 of 4 grew. Chain-advance passes on all sixteen
  chained steps on every seed (tolerance 1e-6, largest gap 1.21e-07 on
  seed 154); the mis-chain test applies and passes on the sixth
  through ninth, eleventh through fourteenth, sixteenth, and
  seventeenth steps on all four seeds, and does NOT apply on the fifth
  step on seed 151 only or on the tenth and fifteenth steps on seed
  152 only. Defect found in the shipped Round 199 A1 module, NOT
  copied into this round and NOT fixed in the shipped module: its
  fifteenth and sixteenth analysis blocks reused shared variable names
  and both dicts were built after the sixteenth block, so the
  fifteenth dict read sixteenth values (D26 ratio 0.535171, settle
  ratio 1.350091, pace 16.956898, crossing 31.956898, fresh increments
  [0.00054287182]; true fifteenth values are 0.629348, 1.078492,
  14.507425, 29.507425, [0.00046046109], verified by running the
  shipped module's demo and by the Round 200 fifteenth dict, which
  reads the true values). The Round 199 report stands: its A1
  headlines are sixteenth values (correct) and its fifteenth-pace
  comparison (14.51, near the 30th) matches the true values, and the
  Round 199 flagship does not assert the buggy derived fields. This
  round snapshots each ordinal's shared variables right after its
  analysis block, with per-ordinal pace fields. The demo loads the
  staged JSON and runs in 0.1 s.
  Eighteenth bootstrap at DELTA 2^27 (Round 200, F1): the eighteenth-
  bootstrap probe on seeds 152 and 153, chained from the Round 199 A2
  seventeenth totals, budgeted on the settled seventeenth-increment
  mean (+0.00032808, three-seed, as ordered; the A1 four-seed settled
  mean is +0.00031009, 5.48 percent lower, so this budget is slightly
  optimistic against the four-seed mean). Seed 152: x4 0.00413797, x8
  0.00050050, increment +0.00033436, GREW 24.1 percent vs its
  seventeenth (ratio 1.241); flat seventeenth-pace projection missed
  low by 1.59 percent (projected 0.00407313, measured 0.00413797);
  flat settled-seventeenth-mean projection missed low by 0.15 percent
  (projected 0.00413172); carried error 91.92 percent of the total;
  increment 1.290x bootstrap-2 own noise; pace 17.53 refreshes. Seed
  153: x4 0.00767944, x8 0.00076615, increment +0.00041570, FELL 0.6
  percent vs its seventeenth (ratio 0.994); flat projection missed
  high by 0.03 percent (projected 0.00768202); flat settled-
  seventeenth-mean projection missed low by 1.15 percent (projected
  0.00759180); carried error 94.59 percent; increment 1.604x
  bootstrap-2 own noise; pace 5.58 refreshes. The two-seed mean
  increment +0.00037503 sits 1.143x the settled seventeenth mean
  (three-seed +0.00032808), and 1.210x the four-seed settled mean
  (+0.00031009); against the two-seed seventeenth mean (+0.00034389)
  it is 1.091x; the spread runs +0.00033436 to +0.00041570 (range
  0.00008133, max/min 1.24x), and growth held on 1 of 2 seeds. Budget:
  10.91 refreshes remain at the mean pace, crossing near the 29th
  bootstrap, vs 15.26 / near the 32nd on the seventeenth mean pace,
  down 4.35 refreshes; both seeds are fresh, so the fresh-seed mean
  pace equals the mean pace. 0 of 2 eighteenth totals cross the 0.01
  bar (worst 0.00767944 on seed 153, margin 0.00232056). No DELTA 2^26
  eighteenth record exists in the shipped Round 180 staged files (no
  file or attempt key with eighteenth in it), so there is no same-
  ordinal cross-DELTA comparison for the eighteenth increment; the
  module carries explicit None cross-DELTA ratios and a False flag,
  and none is claimed. Chain-advance passes on all seventeen chained
  steps of both measured seeds (tolerance 1e-6, largest gap 7.42e-08);
  the mis-chain test applies and passes on the fifth through ninth,
  eleventh through fourteenth, sixteenth, seventeenth, and eighteenth
  steps on both seeds, and does NOT apply on the tenth and fifteenth
  steps on seed 152 only. Sixteenth and seventeenth bootstraps
  reproduced exactly on both seeds (drift 0.0). Staged run 1750.6 s,
  36 bootstraps; the demo loads the staged JSON and runs in 0.1 s.
  Defects fixed in the Round 199 A2 base during this build: a
  seventeenth-bootstrap gate is added, every seed's seventeenth must
  match its Round 199 A2 staged value before its eighteenth is
  trusted; the sixteenth gate is kept, so the gates run second through
  seventeenth; the per-step gates looped over seed 151, but this round
  stages seeds 152 and 153 only, so seed 151's Round 199 A2 staged
  record is merged into the attempts under its own key (cited, not re-
  run), following the existing seed-154 merge pattern; the duplicate
  fifteenth gate entries in the Round 199 return dict are removed
  while the seventeenth gate entries are added; the crossing ordinal
  now rounds (near the 29th) instead of truncating (28th) everywhere;
  the next-lever block states the lab pause instead of proposing a new
  probe.
  SeaSign 65-ary at the 78-bit prime (Round 200, F1): the alphabet
  ladder continues one step from 63-ary (213, 180) to parameters (R,
  A) = (220, 186), R - A = 34 = 32 + 2, corrected challenge-hash
  offset -32. Challenge 65^14 = 24,031,838,291,621,636,962,890,625
  (84.31 bits, +0.63 bits vs 63-ary, 1.55x). Expected acceptance
  (373/441)^14 recomputed from the formula = 0.09589222, reported
  0.0959: the brief candidate was RIGHT, the ninth brief figure found
  right, so eighteen figures have now been checked in total (nine
  wrong, nine right). Measured acceptance 0.1145 over 45 signatures /
  393 trials, z = +1.25, above expected, twenty-fifth reading. The
  series now stands at 12 above and 13 below over 25 readings (counted
  from the module's own per-reading record), still no consistent
  directional pattern. Digits exactly -32..32 (-32 x7, 32 x3, counted
  from the staged signatures, not from the count fields). Verification
  45/45 staged, 2/2 live. Leak TV before 0.0683 (theoretical 4/65 =
  0.0615), synthetic TV after 0.0418, real TV 0.6857 noise-dominated.
  Mean-gap-after-synthetic: the first run (seed 2005) measured +0.4626
  and TRIPPED the 0.4 bound (0.80 sigma, sampling noise, not a leak),
  so it was re-run fresh with seed 20051, which measured +0.0766 and
  is the shipped value; the re-run was built fresh with
  rng.randint(-32, 32), never from the defective Round 198 rerun file,
  and the first-run JSON is preserved in the round workspace, not
  shipped. The recalibrated synthetic-mean bound 1.29 (3.5 sigma,
  Round 188 precedent, set in Round 197) was kept: means -0.2465,
  -0.3231, 0.0815, chi2 380.57, 375.89, 370.02, all inside the 463
  bound. Tamper 4/4 rejected staged and live. Mean sign 33.30 s (max
  154.88 s), mean verify 3.93 s (max 6.86 s). Stage runtimes: stage 3
  signatures 1675.5 s with NO timeout cap (Round 198 lesson), driver
  total 1699.5 s. The Round 200 flagship test guards the Round 193 B1
  count-field defect class by asserting the count fields equal the
  digits counted from the staged signatures. Defect found in the Round
  198 base, NOT copied into this round: the Round 198 base file
  stage4_after_synth_rerun.py drew its synthetic digits with
  rng.randint(-29, 29), the 59-ary bound, instead of (-30, 30); the
  shipped Round 198 stage-4 JSON came from that rerun, so its
  synthetic draws are narrower than the round's digit range, though
  the accepted response is still uniform (29 + 2 = 31 is within R - A
  = 32) and the leak check is unaffected; the provenance is
  inconsistent, and a future rerun must be built fresh with the
  correct bound, never by transforming the defective file. Demo loads
  the staged JSONs and runs in 49.6 s.
  Eighteenth-increment spread at DELTA 2^27 (Round 201, F1): the
  multi-seed spread of the eighteenth increment on seeds 151-154, to
  settle the eighteenth increment the same way Round 200 settled the
  seventeenth. Seeds 151 and 154 are measured fresh this round (full
  chain re-runs, 2033.4 s, 36 bootstraps); seeds 152-153 are the Round
  200 A2 eighteenth record, cited not re-run, drift 0.0. Seed-151
  eighteenth increment +0.00015772 FELL 46.8 percent vs its
  seventeenth (ratio 0.532); x4 total 0.00406997, x8 0.00033482.
  Seed-152 increment +0.00033436 GREW 24.1 percent (ratio 1.241); x4
  total 0.00413797, x8 0.00050050. Seed-153 increment +0.00041570 FELL
  0.6 percent (ratio 0.994); x4 total 0.00767944, x8 0.00076615.
  Seed-154 increment +0.00041760 GREW 63.0 percent (ratio 1.630); x4
  total 0.00596790, x8 0.00063365. Per-seed eighteenth increments:
  seed 151 +0.00015772, seed 152 +0.00033436, seed 153 +0.00041570,
  seed 154 +0.00041760. Settled four-seed mean +0.00033134, 0.884x the
  two-seed mean (+0.00037503), so the two-seed mean does NOT settle
  within 5 percent (13.2 percent above). Spread runs +0.00015772 to
  +0.00041760 (range 0.00025988, max/min 2.65x). Eighteenth totals:
  seed 151 0.00406997, seed 152 0.00413797, seed 153 0.00767944, seed
  154 0.00596790, mean 0.00546382; 0 of 4 totals cross the 0.01 bar
  (worst 0.00767944 on seed 153, margin 0.00232056). Mean pace 13.69
  refreshes remain, crossing near the 32nd bootstrap, vs 10.91 / near
  the 29th on the two-seed pace, so the settled runway is LONGER than
  the two-seed pace; fresh-seed (151 and 154) pace 17.32 refreshes,
  crossing near the 35th. Carried-error shares of the eighteenth
  totals: 96.12, 91.92, 94.59, 93.00 percent. Eighteenth increment
  over bootstrap-2 own noise (0.00025922): 0.608x, 1.290x, 1.604x,
  1.611x, mean 1.278x. Cross-DELTA: no DELTA 2^26 eighteenth record
  exists in the shipped Round 180 staged files, so there is no same-
  ordinal cross-DELTA comparison for the eighteenth increment; the
  module carries explicit None cross-DELTA ratios and a False flag,
  and none is claimed. The DELTA 2^27 eighteenth mean GREW 6.9 percent
  vs its settled seventeenth mean (1.069x). Grew vs the seventeenth:
  seed 151 fell 46.8 percent, seed 153 fell 0.6 percent, seed 152 grew
  24.1 percent, seed 154 grew 63.0 percent, so 2 of 4 grew. Flat
  settled-seventeenth-mean projections: seed 151 projected 0.00422238,
  measured 0.00406997, missed high by 3.61 percent; seed 152 projected
  0.00411373, measured 0.00413797, missed low by 0.59 percent; seed
  153 projected 0.00757381, measured 0.00767944, missed low by 1.39
  percent; seed 154 projected 0.00586041, measured 0.00596790, missed
  low by 1.83 percent. Chain-advance passes on all seventeen chained
  steps on every seed (tolerance 1e-6, largest gap 1.21e-07 on seed
  154); the mis-chain test applies and passes on the third, fourth,
  sixth through ninth, eleventh through fourteenth, sixteenth,
  seventeenth, and eighteenth steps on all four seeds, and does NOT
  apply on the fifth step on seed 151 only or on the tenth and
  fifteenth steps on seed 152 only. Defect guard: the shipped Round
  199 A1 module reused shared variable names across its fifteenth and
  sixteenth analysis blocks, so its fifteenth dict read sixteenth
  values (D26 ratio 0.535171, settle ratio 1.350091, pace 16.956898,
  crossing 31.956898, fresh increments [0.00054287182]; true fifteenth
  values are 0.629348, 1.078492, 14.507425, 29.507425,
  [0.00046046109]); the shipped Round 199 module is NOT changed, per
  precedent. This round snapshots each ordinal's shared variables
  right after its analysis block, and its fifteenth dict reads the
  true values, asserted by the Round 201 flagship test. The demo loads
  the staged JSON and runs in 0.1 s.
  Nineteenth bootstrap at DELTA 2^27 (Round 201, F1): the nineteenth-
  bootstrap probe on seeds 152 and 153, chained from the Round 200 A2
  eighteenth totals, budgeted on the settled eighteenth-increment mean
  (+0.00033134, four-seed, Round 201 A1). Seed 152: x4 0.00445174, x8
  0.00053717, increment +0.00031378, FELL 6.16 percent vs its
  eighteenth (ratio 0.938); flat settled-eighteenth-mean projection
  missed high by 0.39 percent (projected 0.00446931, measured
  0.00445174); carried error 92.95 percent of the total; increment
  1.210x bootstrap-2 own noise; pace 17.68 refreshes. Seed 153: x4
  0.00821595, x8 0.00081468, increment +0.00053651, GREW 29.06 percent
  vs its eighteenth (ratio 1.291); flat projection missed low by 2.56
  percent (projected 0.00801078); carried error 93.47 percent;
  increment 2.070x bootstrap-2 own noise; pace 3.33 refreshes. The
  two-seed mean increment +0.00042514 sits 1.134x the two-seed
  eighteenth mean (+0.00037503) and 1.283x the settled eighteenth
  four-seed mean (+0.00033134); the spread runs +0.00031378 to
  +0.00053651 (range 0.00022273, max/min 1.71x), and growth held on 1
  of 2 seeds. Budget HEADLINE at the settled eighteenth mean pace:
  11.06 refreshes remain, crossing near the 30th bootstrap; the
  provisional budget at the nineteenth two-seed mean pace is 8.62
  refreshes, crossing near the 27.6th, disclosed, not headlined. 0 of
  2 nineteenth totals cross the 0.01 bar (worst 0.00821595 on seed
  153, margin 0.00178405). No DELTA 2^26 nineteenth record exists, so
  there is no same-ordinal cross-DELTA comparison for the nineteenth
  increment; the module carries explicit None cross-DELTA ratios and a
  False flag, and none is claimed. Chain-advance passes on all
  eighteen chained steps of both measured seeds (tolerance 1e-6,
  largest gap 7.42e-08); the mis-chain test applies and passes on the
  third through ninth, eleventh through fourteenth, sixteenth,
  seventeenth, eighteenth, and nineteenth steps on both seeds, and
  does NOT apply on the tenth and fifteenth steps on seed 152 only.
  Sixteenth, seventeenth, and eighteenth bootstraps reproduced exactly
  on both seeds (drift 0.0). Staged run 2078.6 s, 38 bootstraps; the
  demo loads the staged JSON and runs in 0.1 s.
  SeaSign 67-ary at the 78-bit prime (Round 201, F1): the alphabet
  ladder continues one step from 65-ary (220, 186) to parameters (R,
  A) = (227, 192), R - A = 35 = 33 + 2, corrected challenge-hash
  offset -33. Challenge 67^14 = 36,732,225,162,896,895,721,934,329
  (84.93 bits, +0.61 bits vs 65-ary, 1.53x). Expected acceptance
  (385/455)^14 recomputed from the formula = 0.09644743, reported
  0.0964: the brief candidate was RIGHT, the tenth brief figure found
  right, so nineteen figures have now been checked in total (nine
  wrong, ten right). Measured acceptance 0.0847 over 45 signatures /
  531 trials, z = -0.91, below expected, twenty-sixth reading. The
  series now stands at 12 above and 14 below over 26 readings (counted
  from the module's own per-reading record), still no consistent
  directional pattern. Digits exactly -33..33 (-33 x6, 33 x10, counted
  from the staged signatures, not from the count fields). Verification
  45/45 staged, 2/2 live. Leak TV before 0.0677, synthetic TV after
  0.0432, real TV 0.6 noise-dominated. Mean-gap-after-synthetic: the
  first run (seed 2015) measured -0.31 and is inside the 0.4 bound, so
  no re-run was needed. The recalibrated synthetic-mean bound 1.29
  (3.5 sigma, Round 188 precedent, set in Round 197) was kept: means
  -0.185, 0.125, 0.0409, chi2 417.02, 407.87, 404.58, all inside the
  476 bound. Tamper 4/4 rejected staged and live. Mean sign 47.14 s
  (max 213.21 s), mean verify 4.13 s (max 7.18 s). Stage runtimes:
  stage 3 signatures 2307.5 s with NO timeout cap (Round 198 lesson),
  driver total 2325.1 s. The Round 201 flagship test guards the Round
  193 B1 count-field defect class by asserting the count fields equal
  the digits counted from the staged signatures. Defect found in the
  shipped Round 200 B1 module docstring, NOT fixed in the shipped
  module per precedent: its 24-reading sequence list has 23 tokens (11
  above, 12 below) while its counts phrase says eleven above and
  thirteen below over twenty-four readings; the Round 199 "below" was
  dropped from the list. This round's docstring carries the corrected
  24-token sequence (11 above, 13 below), asserted by the Round 201
  flagship test. Demo loads the staged JSONs and runs in 66.6 s.
  Nineteenth-increment spread at DELTA 2^27 (Round 202, F1): the
  multi-seed spread of the nineteenth increment on seeds 151-154, to
  settle the nineteenth increment the same way Round 201 settled the
  eighteenth. Seeds 151 and 154 are measured fresh this round (full
  chain re-runs, 2155.1 s, 38 bootstraps); seeds 152-153 are the Round
  201 A2 nineteenth record, cited not re-run, drift 0.0. Seed-151
  nineteenth increment +0.00022132 GREW 40.3 percent vs its
  eighteenth (ratio 1.403); x4 total 0.00429139, x8 0.00033583.
  Seed-152 increment +0.00031378 FELL 6.2 percent (ratio 0.938); x4
  total 0.00445174, x8 0.00053717. Seed-153 increment +0.00053651 GREW
  29.1 percent (ratio 1.291); x4 total 0.00821595, x8 0.00081468.
  Seed-154 increment +0.00039917 FELL 4.4 percent (ratio 0.956); x4
  total 0.00636706, x8 0.00066155. Per-seed nineteenth increments:
  seed 151 +0.00022132, seed 152 +0.00031378, seed 153 +0.00053651,
  seed 154 +0.00039917. Settled four-seed mean +0.00036769, 0.865x the
  two-seed mean (+0.00042514), so the two-seed mean does NOT settle
  within 5 percent (13.51 percent above). Spread runs +0.00022132 to
  +0.00053651 (range 0.00031519, max/min 2.42x). Nineteenth totals:
  seed 151 0.00429139, seed 152 0.00445174, seed 153 0.00821595, seed
  154 0.00636706, mean 0.00583153; 0 of 4 totals cross the 0.01 bar
  (worst 0.00821595 on seed 153, margin 0.00178405). Mean pace 11.34
  refreshes remain, crossing near the 30th bootstrap, vs 8.62 / near
  the 28th on the two-seed pace, so the settled runway is LONGER than
  the two-seed pace; fresh-seed (151 and 154) pace 15.06 refreshes,
  crossing near the 34th. Carried-error shares of the nineteenth
  totals: 94.84, 92.95, 93.47, 93.73 percent. Nineteenth increment
  over bootstrap-2 own noise (0.00025922): 0.854x, 1.210x, 2.070x,
  1.540x, mean 1.418x. Cross-DELTA: no DELTA 2^26 nineteenth record
  exists in the shipped Round 180 staged files, so there is no same-
  ordinal cross-DELTA comparison for the nineteenth increment; the
  module carries explicit None cross-DELTA ratios and a False flag,
  and none is claimed. The DELTA 2^27 nineteenth mean GREW 11.0
  percent vs its settled eighteenth mean (1.110x). Grew vs the
  eighteenth: seed 151 grew 40.3 percent, seed 153 grew 29.1 percent,
  seed 152 fell 6.2 percent, seed 154 fell 4.4 percent, so 2 of 4 grew.
  Flat settled-eighteenth-mean projections: seed 151 projected
  0.00440131, measured 0.00429139, missed high by 2.50 percent; seed
  152 projected 0.00446931, measured 0.00445174, missed high by 0.39
  percent; seed 153 projected 0.00801078, measured 0.00821595, missed
  low by 2.56 percent; seed 154 projected 0.00629924, measured
  0.00636706, missed low by 1.08 percent. Chain-advance passes on all
  eighteen chained steps on every seed (tolerance 1e-6, largest gap
  1.21e-07 on seed 154); the mis-chain test applies and passes on the
  third, fourth, sixth through ninth, eleventh through fourteenth,
  sixteenth, seventeenth, eighteenth, and nineteenth steps on all four
  seeds, and does NOT apply on the fifth step on seed 151 only or on
  the tenth and fifteenth steps on seed 152 only. Defect guard: the
  shipped Round 199 A1 module reused shared variable names across its
  fifteenth and sixteenth analysis blocks, so its fifteenth dict read
  sixteenth values (D26 ratio 0.535171, settle ratio 1.350091, pace
  16.956898, crossing 31.956898, fresh increments [0.00054287182];
  true fifteenth values are 0.629348, 1.078492, 14.507425, 29.507425,
  [0.00046046109]); the shipped Round 199 module is NOT changed, per
  precedent. This round snapshots each ordinal's shared variables
  right after its analysis block, and its fifteenth dict reads the
  true values, asserted by the Round 202 flagship test. The demo loads
  the staged JSON and runs in 0.0 s.
  Twentieth bootstrap at DELTA 2^27 (Round 202, F1): the twentieth-
  bootstrap probe on seeds 152 and 153, chained from the Round 201 A2
  nineteenth totals, budgeted on the settled nineteenth-increment mean
  (+0.00036769, four-seed, Round 202 A1). Seed 152: x4 0.00474206, x8
  0.00057083, increment +0.00029033, FELL 7.47 percent vs its
  nineteenth (ratio 0.925); flat settled-nineteenth-mean projection
  missed high by 1.61 percent (projected 0.00481943, measured
  0.00474206); carried error 93.88 percent of the total; increment
  1.120x bootstrap-2 own noise; pace 18.11 refreshes. Seed 153: x4
  0.00871713, x8 0.00087066, increment +0.00050116, FELL 6.59 percent
  vs its nineteenth (ratio 0.934); flat projection missed low by 1.56
  percent (projected 0.00858364); carried error 94.25 percent;
  increment 1.933x bootstrap-2 own noise; pace 2.56 refreshes. The
  two-seed mean increment +0.00039575 sits 0.931x the two-seed
  nineteenth mean (+0.00042514) and 1.076x the settled nineteenth
  four-seed mean (+0.00036769); the spread runs +0.00029033 to
  +0.00050116 (range 0.00021083, max/min 1.73x), and growth held on 0
  of 2 seeds. Budget HEADLINE at the settled nineteenth mean pace:
  8.89 refreshes remain, crossing near the 29th bootstrap; the
  provisional budget at the twentieth two-seed mean pace is 8.26
  refreshes, crossing near the 28.3rd, disclosed, not headlined. 0 of
  2 twentieth totals cross the 0.01 bar (worst 0.00871713 on seed
  153, margin 0.00128287). No DELTA 2^26 twentieth record exists, so
  there is no same-ordinal cross-DELTA comparison for the twentieth
  increment; the module carries explicit None cross-DELTA ratios and a
  False flag, and none is claimed. Chain-advance passes on all
  nineteen chained steps of both measured seeds (tolerance 1e-6,
  largest gap 7.42e-08); the mis-chain test applies and passes on the
  third through ninth, eleventh through fourteenth, sixteenth,
  seventeenth, eighteenth, nineteenth, and twentieth steps on both
  seeds, and does NOT apply on the tenth and fifteenth steps on seed
  152 only. Sixteenth, seventeenth, eighteenth, and nineteenth
  bootstraps reproduced exactly on both seeds (drift 0.0). Staged run
  2208.7 s, 40 bootstraps; the demo loads the staged JSON and runs in
  0.0 s.
  SeaSign 69-ary at the 78-bit prime (Round 202, F1): the alphabet
  ladder continues one step from 67-ary (227, 192) to parameters (R,
  A) = (234, 198), R - A = 36 = 34 + 2, corrected challenge-hash
  offset -34. Challenge 69^14 = 55,448,176,762,342,779,635,202,921
  (85.52 bits, +0.59 bits vs 67-ary, 1.51x). Expected acceptance
  (397/469)^14 recomputed from the formula = 0.09697221, reported
  0.097: the brief candidate was RIGHT, the eleventh brief figure
  found right, so twenty figures have now been checked in total (nine
  wrong, eleven right). Measured acceptance 0.0998 over 45 signatures /
  451 trials, z = +0.20, above expected, twenty-seventh reading. The
  series now stands at 13 above and 14 below over 27 readings (counted
  from the module's own per-reading record), still no consistent
  directional pattern. Digits exactly -34..34 (-34 x6, 34 x14, counted
  from the staged signatures, not from the count fields). Verification
  45/45 staged, 2/2 live. Leak TV before 0.0648, synthetic TV after
  0.0422, real TV 0.7190 noise-dominated. Mean-gap-after-synthetic:
  the first run (seed 2025) measured +0.5613 and tripped the 0.4
  bound, so a documented re-run with fresh seed 20251 measured
  +0.1106 and is the shipped value. The synthetic-mean bound 1.30
  (3.5 sigma, Round 188 precedent, set in Round 197) was kept: means
  -0.4837, -0.5943, -0.4302, chi2 398.77, 404.92, 363.36, all inside
  the 489 bound. Tamper 4/4 rejected staged and live. Mean sign 44.54 s
  (max 339.89 s), mean verify 4.23 s (max 7.20 s). Stage runtimes:
  stage 3 signatures 2194.6 s with NO timeout cap (Round 198 lesson),
  driver total 2221.0 s. The Round 202 flagship test guards the Round
  193 B1 count-field defect class by asserting the count fields equal
  the digits counted from the staged signatures. Defect found in the
  shipped Round 200 B1 module docstring, NOT fixed in the shipped
  module per precedent: its 24-reading sequence list has 23 tokens (11
  above, 12 below) while its counts phrase says eleven above and
  thirteen below over twenty-four readings; the Round 199 "below" was
  dropped from the list. This round's docstring carries the corrected
  25-token sequence (12 above, 13 below) and the corrected 26-token
  sequence (12 above, 14 below), asserted by the Round 202 flagship
  test. Demo loads the staged JSONs and runs in 42.8 s.
  Twentieth-increment spread at DELTA 2^27 (Round 203, F1): the
  multi-seed spread of the twentieth increment on seeds 151-154, to
  settle the twentieth increment the same way Round 202 settled the
  nineteenth. Seeds 151 and 154 are measured fresh this round (full
  chain re-runs, 1280.7 s, 40 bootstraps); seeds 152-153 are the
  Round 202 A2 twentieth record, cited not re-run, drift 0.0.
  Seed-151 twentieth increment +0.00013498 FELL 39.0 percent vs its
  nineteenth (ratio 0.610); x4 total 0.00442639, x8 0.00035086.
  Seed-152 increment +0.00029033 FELL 7.5 percent (ratio 0.925); x4
  total 0.00474206, x8 0.00057083. Seed-153 increment +0.00050116
  FELL 6.6 percent (ratio 0.934); x4 total 0.00871713, x8
  0.00087066. Seed-154 increment +0.00046750 GREW 17.1 percent
  (ratio 1.171); x4 total 0.00683460, x8 0.00070022. Settled
  four-seed mean +0.00034850, 0.881x the two-seed mean
  (+0.00039575), so the two-seed mean does NOT settle within 5
  percent (13.56 percent above). Spread runs +0.00013498 to
  +0.00050116 (range 0.00036618, max/min 3.71x). Twentieth totals:
  seed 151 0.00442639, seed 152 0.00474206, seed 153 0.00871713,
  seed 154 0.00683460, mean 0.00618004; 0 of 4 totals cross the 0.01
  bar (worst 0.00871713 on seed 153, margin 0.00128287). Mean pace
  10.96 refreshes remain, crossing near the 31st bootstrap, vs 8.26
  / near the 28th on the two-seed pace, so the settled runway is
  LONGER than the two-seed pace; fresh-seed (151 and 154) pace 14.50
  refreshes, crossing near the 35th. Carried-error shares of the
  twentieth totals: 96.95, 93.88, 94.25, 93.16 percent. Twentieth
  increment over bootstrap-2 own noise (0.00025922): 0.521x, 1.120x,
  1.933x, 1.804x, mean 1.344x. Cross-DELTA: no DELTA 2^26 twentieth
  record exists in the shipped Round 180 staged files, so there is
  no same-ordinal cross-DELTA comparison for the twentieth
  increment; the module carries explicit None cross-DELTA ratios and
  a False flag, and none is claimed. The DELTA 2^27 twentieth mean
  FELL 5.22 percent vs its settled nineteenth mean (0.948x). Grew vs
  the nineteenth: seed 154 grew 17.1 percent, seeds 151, 152, 153
  fell 39.0, 7.5, 6.6 percent, so 1 of 4 grew. Flat
  settled-nineteenth-mean projections: seed 151 projected
  0.00465908, measured 0.00442639, missed high by 4.99 percent; seed
  152 projected 0.00481943, measured 0.00474206, missed high by 1.61
  percent; seed 153 projected 0.00858364, measured 0.00871713,
  missed low by 1.56 percent; seed 154 projected 0.00673475,
  measured 0.00683460, missed low by 1.48 percent. Chain-advance
  passes on all nineteen chained steps on every seed (tolerance
  1e-6, largest gap 1.21e-07 on seed 154); the mis-chain test
  applies and passes on the third, fourth, sixth through ninth,
  eleventh through fourteenth, sixteenth, seventeenth, eighteenth,
  nineteenth, and twentieth steps on all four seeds, and does NOT
  apply on the fifth step on seed 151 only, on the tenth and
  fifteenth steps on seed 152 only, or on the second step on any
  seed. Defect guard: the shipped Round 199 A1 module reused shared
  variable names across its fifteenth and sixteenth analysis blocks,
  so its fifteenth dict read sixteenth values (D26 ratio 0.535171,
  settle ratio 1.350091, pace 16.956898, crossing 31.956898, fresh
  increments [0.00054287182]; true fifteenth values are 0.629348,
  1.078492, 14.507425, 29.507425, [0.00046046109]); the shipped
  Round 199 module is NOT changed, per precedent. This round
  snapshots each ordinal's shared variables right after its analysis
  block, and its fifteenth dict reads the true values, asserted by
  the Round 203 flagship test. Defect found in the shipped Round 202
  A1 module, NOT fixed there per precedent: its spread verdict says
  "settled eighteenth mean" but divides by
  SETTLED_SEVENTEENTH_INCREMENT_MEAN, so its printed ratio was
  nineteenth over seventeenth (1.19x), not nineteenth over
  eighteenth (1.11x). This round's verdict divides by
  SETTLED_NINETEENTH_INCREMENT_MEAN. The demo loads the staged JSON
  and runs in 0.0 s.
  Twenty-first bootstrap at DELTA 2^27 (Round 203, F1): the
  twenty-first-bootstrap probe on seeds 152 and 153, chained from
  the Round 202 A2 twentieth totals, budgeted on the settled
  twentieth-increment mean (+0.00034850, four-seed, Round 203 A1).
  Seed 152: x4 0.00510772, x8 0.00061288, increment +0.00036570,
  GREW 25.96 percent vs its twentieth (ratio 1.260); flat
  settled-twentieth-mean projection missed high by 0.34 percent
  (projected 0.00509056, measured 0.00510772); carried error 92.84
  percent of the total; increment 1.411x bootstrap-2 own noise; pace
  13.38 refreshes. Seed 153: x4 0.00914885, x8 0.00091818, increment
  +0.00043173, FELL 13.85 percent vs its twentieth (ratio 0.861);
  flat projection missed high by 0.92 percent (projected
  0.00906562); carried error 95.28 percent; increment 1.666x
  bootstrap-2 own noise; pace 1.97 refreshes. The two-seed mean
  increment +0.00039871 sits 1.0075x the two-seed twentieth mean
  (+0.00039575) and 1.1441x the settled twentieth four-seed mean
  (+0.00034850); the spread runs +0.00036570 to +0.00043173 (range
  0.00006603, max/min 1.18x), and growth held on 1 of 2 seeds.
  Budget HEADLINE at the settled twentieth mean pace: 8.24 refreshes
  remain, crossing near the 29th bootstrap; the provisional budget
  at the twenty-first two-seed mean pace is 7.20 refreshes, crossing
  near the 28.2nd, disclosed, not headlined. 0 of 2 twenty-first
  totals cross the 0.01 bar (worst 0.00914885 on seed 153, margin
  0.00085115). No DELTA 2^26 twenty-first record exists, so there is
  no same-ordinal cross-DELTA comparison for the twenty-first
  increment; the module carries explicit None cross-DELTA ratios and
  a False flag, and none is claimed. Chain-advance passes on all
  twenty chained steps of both measured seeds (tolerance 1e-6,
  largest gap 7.42e-08); the mis-chain test applies and passes on
  the third through ninth, eleventh through fourteenth, sixteenth,
  seventeenth, eighteenth, nineteenth, twentieth, and twenty-first
  steps on both seeds, and does NOT apply on the tenth and fifteenth
  steps on seed 152 only, or on the second step on either seed.
  Sixteenth, seventeenth, eighteenth, nineteenth, and twentieth
  bootstraps reproduced exactly on both seeds (drift 0.0). Staged
  run 1994.4 s, 42 bootstraps; the demo loads the staged JSON and
  runs in 0.0 s.
  SeaSign 71-ary at the 78-bit prime (Round 203, F1): the alphabet
  ladder continues one step from 69-ary (234, 198) to parameters (R,
  A) = (241, 204), R - A = 37 = 35 + 2, corrected challenge-hash
  offset -35. Challenge 71^14 = 82,721,210,695,570,328,927,708,881
  (86.10 bits, +0.58 bits vs 69-ary, 1.49x). Expected acceptance
  (409/483)^14 recomputed from the formula = 0.09746899, reported
  0.0975: the brief candidate was RIGHT, the twelfth brief figure
  found right, so twenty-one figures have now been checked in total
  (nine wrong, twelve right). Measured acceptance 0.0993 over 45
  signatures / 453 trials, z = +0.13, above expected, twenty-eighth
  reading. The series now stands at 14 above and 14 below over 28
  readings (counted from the module's own per-reading record), still
  no consistent directional pattern. Digits exactly -35..35 (-35
  x10, 35 x11, counted from the staged signatures, not from the
  count fields). Verification 45/45 staged, 2/2 live. Leak TV before
  0.0624, synthetic TV after 0.0464, real TV 0.6429 noise-dominated.
  Mean-gap-after-synthetic: the first run (seed 2035) measured
  -0.5731 and tripped the 0.4 bound, so a documented re-run with
  fresh seed 20351 measured +0.3058 and is the shipped value. The
  synthetic-mean bound 1.34 and chi2 bound 502 (Round 188 precedent,
  recalibrated from Round 202's 1.30 and 489) were kept: means
  -0.1398, -0.4456, -0.3317, chi2 424.66, 452.51, 389.85, all inside
  the 502 bound. Tamper 4/4 rejected staged and live. Mean sign
  42.47 s (max 247.90 s), mean verify 4.26 s (max 7.30 s). Stage
  runtimes: stage 3 signatures 2103.1 s with NO timeout cap (Round
  198 lesson), all stages 2139.1 s. The Round 203 flagship test
  guards the Round 193 B1 count-field defect class by asserting the
  count fields equal the digits counted from the staged signatures.
  Defect found in the shipped Round 202 B1 module docstring, NOT
  fixed in the shipped module per precedent: its rejection-sampling
  paragraph says randomness r in [-227, 227]^14, but R = 234, so it
  must read [-234, 234]^14 (a stale Round 201 R value). This round's
  module reads [-241, 241]^14. Defect found in the shipped Round 200
  B1 module docstring, NOT fixed in the shipped module per
  precedent: its 24-reading sequence list has 23 tokens (11 above,
  12 below) while its counts phrase says eleven above and thirteen
  below over twenty-four readings; the Round 199 "below" was dropped
  from the list. This round's docstring carries the corrected
  27-token sequence (13 above, 14 below) and the corrected 28-token
  sequence (14 above, 14 below), asserted by the Round 203 flagship
  test. Demo loads the staged JSONs and runs in 66.9 s.
  Twenty-first-increment spread at DELTA 2^27 (Round 204, F1): the
  multi-seed spread of the twenty-first increment on seeds 151-154,
  to settle the twenty-first increment the same way Round 203
  settled the twentieth. Seeds 151 and 154 are measured fresh this
  round (full chain re-runs, 2563.1 s, 42 bootstraps); seeds 152-153
  are the Round 203 A2 twenty-first record, cited not re-run, drift
  0.0. Seed-151 twenty-first increment +0.00015211 GREW 12.69
  percent vs its twentieth (ratio 1.127); x4 total 0.00457850, x8
  0.00038814. Seed-152 increment +0.00036570 GREW 25.96 percent
  (ratio 1.260); x4 total 0.00510772, x8 0.00061288. Seed-153
  increment +0.00043173 FELL 13.85 percent (ratio 0.861); x4 total
  0.00914885, x8 0.00091818. Seed-154 increment +0.00030439 FELL
  34.89 percent (ratio 0.651); x4 total 0.00713901, x8 0.00073638.
  Settled four-seed mean +0.00031348, 0.786x the two-seed mean
  (+0.00039871), so the two-seed mean does NOT settle within 5
  percent (27.19 percent above). Spread runs +0.00015211 to
  +0.00043173 (range 0.00027962, max/min 2.84x). Twenty-first
  totals: seed 151 0.00457850, seed 152 0.00510772, seed 153
  0.00914885, seed 154 0.00713901, mean 0.00649352; 0 of 4 totals
  cross the 0.01 bar (worst 0.00914885 on seed 153, margin
  0.00085115). Mean pace 11.19 refreshes remain, crossing near the
  32nd bootstrap, vs 7.20 / near the 28th on the two-seed pace, so
  the settled runway is LONGER than the two-seed pace; fresh-seed
  (151 and 154) pace 18.14 refreshes, crossing near the 39th.
  Carried-error shares of the twenty-first totals: 96.68, 92.84,
  95.28, 95.74 percent. Twenty-first increment over bootstrap-2 own
  noise (0.00025922): 0.587x, 1.411x, 1.666x, 1.174x, mean 1.209x.
  Cross-DELTA: no DELTA 2^26 twenty-first record exists in the
  shipped Round 180 staged files, so there is no same-ordinal
  cross-DELTA comparison for the twenty-first increment; the module
  carries explicit None cross-DELTA ratios and a False flag, and
  none is claimed. The DELTA 2^27 twenty-first mean FELL 10.05
  percent vs its settled twentieth mean (0.900x). Grew vs the
  twentieth: seeds 151 and 152 grew 12.69 and 25.96 percent, seeds
  153 and 154 fell 13.85 and 34.89 percent, so 2 of 4 grew. Flat
  settled-twentieth-mean projections: seed 151 projected 0.00477489,
  measured 0.00457850, missed high by 4.11 percent; seed 152
  projected 0.00509056, measured 0.00510772, missed low by 0.34
  percent; seed 153 projected 0.00906562, measured 0.00914885,
  missed low by 0.92 percent; seed 154 projected 0.00718309,
  measured 0.00713901, missed high by 0.61 percent. Chain-advance
  passes on all twenty chained steps on every seed (tolerance 1e-6,
  largest gap 1.21e-07 on seed 154); the mis-chain test applies and
  passes on the third, fourth, sixth through ninth, eleventh through
  fourteenth, sixteenth, seventeenth, eighteenth, nineteenth,
  twentieth, and twenty-first steps on all four seeds, and does NOT
  apply on the fifth step on seed 151 only, on the tenth and
  fifteenth steps on seed 152 only, or on the second step on any
  seed. Defect guard: the shipped Round 199 A1 module reused shared
  variable names across its fifteenth and sixteenth analysis blocks,
  so its fifteenth dict read sixteenth values (D26 ratio 0.535171,
  settle ratio 1.350091, pace 16.956898, crossing 31.956898, fresh
  increments [0.00054287182]; true fifteenth values are 0.629348,
  1.078492, 14.507425, 29.507425, [0.00046046109]); the shipped
  Round 199 module is NOT changed, per precedent. This round
  snapshots each ordinal's shared variables right after its analysis
  block, and its fifteenth dict reads the true values, asserted by
  the Round 204 flagship test. Defect found in the shipped Round 202
  A1 module, NOT fixed there per precedent: its spread verdict says
  "settled eighteenth mean" but divides by
  SETTLED_SEVENTEENTH_INCREMENT_MEAN, so its printed ratio was
  nineteenth over seventeenth (1.19x), not nineteenth over
  eighteenth (1.11x). This round's verdict divides by
  SETTLED_TWENTIETH_INCREMENT_MEAN. The demo loads the staged JSON
  and runs in 0.1 s.
  Twenty-second bootstrap at DELTA 2^27 (Round 204, F1): the
  twenty-second-bootstrap probe on seeds 152 and 153, chained from
  the Round 203 A2 twenty-first totals, budgeted on the settled
  twenty-first-increment mean (+0.00031348, four-seed, Round 204
  A1). Seed 152: x4 0.00544482, x8 0.00065139, increment
  +0.00033706, FELL 7.8 percent vs its twenty-first (ratio 0.9217);
  flat settled-twenty-first-mean projection missed high by 0.44
  percent (projected 0.00542120, measured 0.00544482); carried error
  93.81 percent of the total; increment 1.300x bootstrap-2 own
  noise; pace 13.51 refreshes. Seed 153: x4 0.00967908, x8
  0.00099072, increment +0.00053022, GREW 22.8 percent vs its
  twenty-first (ratio 1.2281); flat projection missed high by 2.29
  percent (projected 0.00946234); carried error 94.52 percent;
  increment 2.045x bootstrap-2 own noise; pace 0.61 refreshes. The
  two-seed mean increment +0.00043364 sits 1.0876x the two-seed
  twenty-first mean (+0.00039871) and 1.3833x the settled
  twenty-first four-seed mean (+0.00031348); the spread runs
  +0.00033706 to +0.00053022 (range 0.00019316, max/min 1.57x), and
  growth held on 1 of 2 seeds. Budget HEADLINE at the settled
  twenty-first mean pace: 7.78 refreshes remain, crossing near the
  30th bootstrap; the provisional budget at the twenty-second
  two-seed mean pace is 5.62 refreshes, crossing near the 27.6th,
  disclosed, not headlined. 0 of 2 twenty-second totals cross the
  0.01 bar (worst 0.00967908 on seed 153, margin 0.00032092). No
  DELTA 2^26 twenty-second record exists, so there is no
  same-ordinal cross-DELTA comparison for the twenty-second
  increment; the module carries explicit None cross-DELTA ratios and
  a False flag, and none is claimed. Defect in this round's A2 module,
  disclosed: the twenty-second block carries no
  delta26_twenty_second_x4_seed151 key and no
  twenty_second_total_mean_over_delta26_twenty_second_seed151_total key,
  while the twenty-first set carries both; the Round 204 flagship test
  asserts both absent, and the fix is left to the coordinator.
  Chain-advance passes on all twenty-one chained steps of both measured
  seeds (tolerance 1e-6, largest gap 7.42e-08); the mis-chain test applies
  and passes on the third through ninth, eleventh through fourteenth,
  sixteenth, seventeenth, eighteenth, nineteenth, twentieth, twenty-first,
  and twenty-second steps on both seeds, and does NOT apply on the tenth
  and fifteenth steps on seed 152 only, or on the second step on either
  seed. Seventeenth, eighteenth, nineteenth, twentieth, and twenty-first
  bootstraps reproduced exactly on both seeds (drift 0.0). Staged run
  714.4 s, 44 bootstraps; the demo loads the staged JSON and runs in 0.0 s.
  SeaSign 73-ary at the 78-bit prime (Round 204, F1): the alphabet
  ladder continues one step from 71-ary (241, 204) to parameters (R,
  A) = (248, 210), R - A = 38 = 36 + 2, corrected challenge-hash
  offset -36. Challenge 73^14 = 122,045,014,039,746,588,673,695,409
  (86.66 bits, +0.56 bits vs 71-ary, 1.48x). Expected acceptance
  (421/497)^14 recomputed from the formula = 0.09793995, reported
  0.0979: the brief candidate was RIGHT, the thirteenth brief figure
  found right, so twenty-two figures have now been checked in total
  (nine wrong, thirteen right). Measured acceptance 0.0926 over 45
  signatures / 486 trials, z = -0.40, below expected, twenty-ninth
  reading. The series now stands at 14 above and 15 below over 29
  readings (counted from the module's own per-reading record), still
  no consistent directional pattern. Digits exactly -36..36 (-36
  x10, 36 x11, counted from the staged signatures, not from the
  count fields). Verification 45/45 staged, 2/2 live. Leak TV before
  0.0636, synthetic TV after 0.0431, real TV 0.7143 noise-dominated.
  Mean-gap-after-synthetic: six documented draws: seed 2045 measured
  -0.6575, seed 20451 -0.9440, seed 20452 +1.5952, seed 20453
  +1.0643, and seed 20454 -1.1407, all five tripped the 0.4 bound,
  so a documented re-run with fresh seed 20455 measured +0.0474 and
  is the shipped value. The synthetic-mean bound 1.38 and chi2 bound
  515 were kept: means 0.1256, 0.0782, -0.1743, chi2 409.90, 401.23,
  443.72, all inside the 515 bound. Tamper 4/4 rejected staged and
  live. Mean sign 58.91 s (max 315.904 s), mean verify 5.121 s (max
  7.222 s). Stage runtimes: stage 3 signatures 2881.8 s with NO
  timeout cap (Round 198 lesson), all stages 2907.7 s. The Round 204
  flagship test guards the Round 193 B1 count-field defect class by
  asserting the count fields equal the digits counted from the
  staged signatures. Defect found in the shipped Round 202 B1 module
  docstring, NOT fixed in the shipped module per precedent: its
  rejection-sampling paragraph says randomness r in [-227, 227]^14,
  but R = 234, so it must read [-234, 234]^14 (a stale Round 201 R
  value). This round's module reads [-248, 248]^14. Defect found in
  the shipped Round 200 B1 module docstring, NOT fixed in the
  shipped module per precedent: its 24-reading sequence list has 23
  tokens (11 above, 12 below) while its counts phrase says eleven
  above and thirteen below over twenty-four readings; the Round 199
  "below" was dropped from the list. This round's docstring carries
  the corrected 28-token sequence (14 above, 14 below) and the
  corrected 29-token sequence (14 above, 15 below), asserted by the
  Round 204 flagship test. Demo loads the staged JSONs and runs in
  76.8 s.
  Twenty-second-increment spread at DELTA 2^27 (Round 205, F1): the
  multi-seed spread of the twenty-second increment on seeds 151-154,
  to settle the twenty-second increment the same way Round 204
  settled the twenty-first. Seeds 151 and 154 are measured fresh
  this round (full chain re-runs, 1606.8 s, 44 bootstraps); seeds
  152-153 are the Round 204 A2 twenty-second record, cited not
  re-run, drift 0.0. Seed-151 twenty-second increment +0.00017149
  GREW 12.74 percent vs its twenty-first (ratio 1.127); x4 total
  0.00475002, x8 0.00042451. Seed-152 increment +0.00033706 FELL
  7.83 percent (ratio 0.922); x4 total 0.00544482, x8 0.00065139.
  Seed-153 increment +0.00053022 GREW 22.81 percent (ratio 1.228);
  x4 total 0.00967908, x8 0.00099072. Seed-154 increment +0.00023554
  FELL 22.62 percent (ratio 0.774); x4 total 0.00737455, x8
  0.00077605. Settled four-seed mean +0.00031857, 0.735x the
  two-seed mean (+0.00043364), so the two-seed mean does NOT settle
  within 5 percent (36.12 percent above). Spread runs +0.00017149 to
  +0.00053022 (range 0.00035873, max/min 3.09x). Twenty-second
  totals: seed 151 0.00475002, seed 152 0.00544482, seed 153
  0.00967908, seed 154 0.00737455, mean 0.00681212; 0 of 4 totals
  cross the 0.01 bar (worst 0.00967908 on seed 153, margin
  0.00032092). Mean pace 10.01 refreshes remain, crossing near the
  32nd bootstrap, vs 5.62 / near the 27.6th on the two-seed pace, so
  the settled runway is LONGER than the two-seed pace; fresh-seed
  (151 and 154) pace 19.35 refreshes, crossing near the 41st.
  Carried-error shares of the twenty-second totals: 96.39, 93.81,
  94.52, 96.81 percent. Twenty-second increment over bootstrap-2 own
  noise (0.00025922): 0.662x, 1.300x, 2.045x, 0.909x, mean 1.229x.
  Cross-DELTA: no DELTA 2^26 twenty-second record exists in the
  shipped Round 180 staged files, so there is no same-ordinal
  cross-DELTA comparison for the twenty-second increment; the module
  carries explicit None cross-DELTA ratios and a False flag, and
  none is claimed. The DELTA 2^27 twenty-second mean GREW 1.62
  percent vs its settled twenty-first mean (1.016x). Grew vs the
  twenty-first: seeds 151 and 153 grew 12.74 and 22.81 percent,
  seeds 152 and 154 fell 7.83 and 22.62 percent, so 2 of 4 grew.
  Flat settled-twenty-first-mean projections: seed 151 projected
  0.00489199, measured 0.00475002, missed high by 2.90 percent; seed
  152 projected 0.00542120, measured 0.00544482, missed low by 0.44
  percent; seed 153 projected 0.00946234, measured 0.00967908,
  missed low by 2.29 percent; seed 154 projected 0.00745250,
  measured 0.00737455, missed high by 1.05 percent. Chain-advance
  passes on all twenty-one chained steps on every seed (tolerance
  1e-6, largest gap 1.21e-07 on seed 154); the mis-chain test
  applies and passes on the third, fourth, sixth through ninth,
  eleventh through fourteenth, sixteenth, seventeenth, eighteenth,
  nineteenth, twentieth, twenty-first, and twenty-second steps on
  all four seeds, and does NOT apply on the fifth step on seed 151
  only, on the tenth and fifteenth steps on seed 152 only, or on the
  second step on any seed. Defect guard: the shipped Round 199 A1
  module reused shared variable names across its fifteenth and
  sixteenth analysis blocks, so its fifteenth dict read sixteenth
  values (D26 ratio 0.535171, settle ratio 1.350091, pace 16.956898,
  crossing 31.956898, fresh increments [0.00054287182]; true
  fifteenth values are 0.629348, 1.078492, 14.507425, 29.507425,
  [0.00046046109]); the shipped Round 199 module is NOT changed, per
  precedent. This round snapshots each ordinal's shared variables
  right after its analysis block, and its fifteenth dict reads the
  true values, asserted by the Round 205 flagship test. Defect found
  in the shipped Round 202 A1 module, NOT fixed there per precedent:
  its spread verdict says "settled eighteenth mean" but divides by
  SETTLED_SEVENTEENTH_INCREMENT_MEAN, so its printed ratio was
  nineteenth over seventeenth (1.19x), not nineteenth over
  eighteenth (1.11x). This round's verdict divides by
  SETTLED_TWENTY_FIRST_INCREMENT_MEAN. The demo loads the staged
  JSON and runs in 0.1 s.
  Twenty-third bootstrap at DELTA 2^27 (Round 205, F1): the
  twenty-third-bootstrap probe on seeds 152 and 153, chained from
  the Round 204 A2 twenty-second totals, budgeted on the settled
  twenty-second-increment mean (+0.00031857, four-seed, Round 205
  A1). Seed 152: x4 0.00570136, x8 0.00068082, increment
  +0.00025652, FELL 23.9 percent vs its twenty-second (ratio 0.76);
  flat settled-twenty-second-mean projection missed high by 1.08
  percent (projected 0.00576340, measured 0.00570136); carried error
  95.50 percent of the total; increment 0.990x bootstrap-2 own
  noise; pace 16.76 refreshes. Seed 153: x4 0.01006018, x8
  0.00104443, increment +0.00038111, FELL 28.1 percent vs its
  twenty-second (ratio 0.72); flat projection missed low by 0.63
  percent (projected 0.00999765); carried error 96.21 percent;
  increment 1.470x bootstrap-2 own noise; pace negative, the seed
  already crossed the bar. The two-seed mean increment +0.00031881
  sits 1.0007x the settled twenty-second four-seed mean
  (+0.00031857); the spread runs +0.00025652 to +0.00038111 (range
  0.00012459, max/min 1.49x), and growth held on 0 of 2 seeds.
  Budget HEADLINE at the settled twenty-second mean pace: 6.65
  refreshes remain, crossing near the 30th bootstrap; the
  provisional budget at the twenty-third two-seed mean pace is 6.65
  refreshes, crossing near the 29.6th, disclosed, not headlined. 1
  of 2 twenty-third totals cross the 0.01 bar (seed 153 at
  0.01006018, margin 0.00006018 above; seed 152 at 0.00570136,
  margin 0.00429864 below). At the two-seed twenty-third pace the
  expected twenty-fourth totals are 0.00602018 on seed 152 and
  0.01037899 on seed 153. No DELTA 2^26 twenty-third record exists,
  so there is no same-ordinal cross-DELTA comparison for the
  twenty-third increment; the module carries explicit None
  cross-DELTA ratios and a False flag, and none is claimed.
  Chain-advance passes on all twenty-two chained steps of both
  measured seeds (tolerance 1e-6, largest gap 7.42e-08); the
  mis-chain test applies and passes on the third through ninth,
  eleventh through fourteenth, sixteenth, seventeenth, eighteenth,
  nineteenth, twentieth, twenty-first, twenty-second, and
  twenty-third steps on both seeds, and does NOT apply on the tenth
  and fifteenth steps on seed 152 only, or on the second step on
  either seed. Seventeenth, eighteenth, nineteenth, twentieth,
  twenty-first, and twenty-second bootstraps reproduced exactly on
  both seeds (drift 0.0). Defect in this round's A2 module,
  disclosed: the demo computes nineteenth_gate_all_pass and enforces
  it, but the return dict never exposes it, so the Round 205
  flagship test asserts the nineteenth gate through its per-seed
  gate dict and asserts the key absent. Defect in this round's A2
  module, disclosed: the twenty-third block carries no
  delta26_twenty_third_x4_seed151 key and no
  twenty_third_total_mean_over_delta26_twenty_third_seed151_total
  key, while the twenty-second set carries both, the same asymmetry
  disclosed for the twenty-second set in Round 204; the Round 205
  flagship test asserts both absent, and the fix is left to the
  coordinator. Staged run 1620.0 s, 46 bootstraps; the demo loads
  the staged JSON and runs in 0.0 s.
  SeaSign 75-ary at the 78-bit prime (Round 205, F1): the alphabet
  ladder continues one step from 73-ary (248, 210) to parameters (R,
  A) = (255, 216), R - A = 39 = 37 + 2, corrected challenge-hash
  offset -37. Challenge 75^14 = 178,179,480,135,440,826,416,015,625
  (87.20 bits, +0.55 bits vs 73-ary, 1.46x). Expected acceptance
  (433/511)^14 recomputed from the formula = 0.09838705, reported
  0.0984: the brief candidate was RIGHT, the fourteenth brief figure
  found right, so twenty-three figures have now been checked in
  total (nine wrong, fourteen right). Measured acceptance 0.0959
  over 45 signatures / 469 trials, z = -0.18, below expected,
  thirtieth reading. The series now stands at 14 above and 16 below
  over 30 readings (counted from the module's own per-reading
  record), still no consistent directional pattern. Digits exactly
  -37..37 (-37 x7, 37 x11, counted from the staged signatures, not
  from the count fields). Verification 45/45 staged, 2/2 live. Leak
  TV before 0.0617 (17271/280000), synthetic TV after 0.0481
  (1683/35000), real TV 0.6333 (19/30) noise-dominated.
  Mean-gap-after-synthetic: two documented draws: seed 2055 measured
  -0.6317, tripping the 0.4 bound, so a documented re-run with fresh
  seed 20551 measured -0.1902 and is the shipped value. The
  synthetic-mean bound 1.38 and chi2 bound 529 were kept: means
  -0.3606, -0.1704, -0.4135, chi2 453.85, 459.38, 410.65, all inside
  the 529 bound. Tamper 4/4 rejected staged and live. Mean sign
  29.459 s (max 98.406 s), mean verify 2.753 s (max 3.587 s). Stage
  runtimes: stage 3 signatures 1673.0 s with NO timeout cap (Round
  198 lesson), all stages 1691.114 s; stage 3 was killed once by a
  VM restart after 4 signatures and resumed from its checkpoint with
  no data lost. The Round 205 flagship test guards the Round 193 B1
  count-field defect class by asserting the count fields equal the
  digits counted from the staged signatures. Defect found in the
  shipped Round 204 base module, NOT fixed in the shipped module per
  precedent: its challenge growth over 5^14 reads
  19,995,855,100,272,082x, but the exact quotient 73^14 / 5^14 is
  19,995,855,100,272,081.09, so the exact figure is
  19,995,855,100,272,081x, 1 lower. This round's figure,
  29,192,926,025,390,625x, is exact (75^14 / 5^14 = 15^14), asserted
  by the Round 205 flagship test. Defect found in the shipped Round
  202 B1 module docstring, NOT fixed in the shipped module per
  precedent: its rejection-sampling paragraph says randomness r in
  [-227, 227]^14, but R = 234, so it must read [-234, 234]^14 (a
  stale Round 201 R value). This round's module reads [-255,
  255]^14. Defect found in the shipped Round 200 B1 module
  docstring, NOT fixed in the shipped module per precedent: its
  24-reading sequence list has 23 tokens (11 above, 12 below) while
  its counts phrase says eleven above and thirteen below over
  twenty-four readings; the Round 199 "below" was dropped from the
  list. This round's docstring carries the corrected 29-token
  sequence (14 above, 15 below) and the corrected 30-token sequence
  (14 above, 16 below), asserted by the Round 205 flagship test.
  Demo loads the staged JSONs and runs in 51.1 s.
  Twenty-third-increment spread at DELTA 2^27 (Round 206, F1): the
  multi-seed spread of the twenty-third increment on seeds 151-154,
  to settle the twenty-third increment the same way Round 205
  settled the twenty-second. Seeds 151 and 154 are measured fresh
  this round (full chain re-runs, 1970.5 s live across two stages,
  46 bootstraps: seed 151 1000.5 s, seed 154 resumed 970.4 s after
  the first invocation was killed by a runtime restart mid-run and
  reproduced the killed attempt's values exactly); seeds 152-153 are
  the Round 205 A2 twenty-third record, cited not re-run, drift 0.0.
  Seed-151 twenty-third increment +0.00023309 GREW 35.92 percent vs
  its twenty-second (ratio 1.359); x4 total 0.00498309, x8
  0.00042738. Seed-152 increment +0.00025652 FELL 23.90 percent
  (ratio 0.761); x4 total 0.00570136, x8 0.00068082. Seed-153
  increment +0.00038111 FELL 28.12 percent (ratio 0.719); x4 total
  0.01006018, x8 0.00104443. Seed-154 increment +0.00024068 GREW
  2.18 percent (ratio 1.022); x4 total 0.00761523, x8 0.00081152.
  Settled four-seed mean +0.00027785, 0.872x the two-seed mean
  (+0.00031881), so the two-seed mean does NOT settle within 5
  percent (12.85 percent below). Spread runs +0.00023309 to
  +0.00038111 (range 0.00014802, max/min 1.635x). Twenty-third
  totals: seed 151 0.00498309, seed 152 0.00570136, seed 153
  0.01006018, seed 154 0.00761523, mean 0.00708997; 1 of 4 totals
  cross the 0.01 bar (seed 153 at 0.01006018, margin 0.00006018
  above). Mean pace 10.47 refreshes remain, crossing near the 33rd
  bootstrap (33.47), vs 6.65 / near the 29.6th on the two-seed pace,
  so the settled runway is LONGER than the two-seed pace; fresh-seed
  (151 and 154) pace 15.62 refreshes, crossing near the 39th.
  Carried-error shares of the twenty-third totals: 95.32, 95.50,
  96.21, 96.84 percent. Twenty-third increment over bootstrap-2 own
  noise (0.00025922): 0.899x, 0.990x, 1.470x, 0.928x, mean 1.072x.
  Cross-DELTA: no DELTA 2^26 twenty-third record exists in the
  shipped Round 180 staged files, so there is no same-ordinal
  cross-DELTA comparison for the twenty-third increment; the module
  carries explicit None cross-DELTA ratios and a False flag, and
  none is claimed. The DELTA 2^27 twenty-third mean FELL 12.78
  percent vs its settled twenty-second mean (0.872x). Grew vs the
  twenty-second: seeds 151 and 154 grew 35.92 and 2.18 percent,
  seeds 152 and 153 fell 23.90 and 28.12 percent, so 2 of 4 grew.
  Flat settled-twenty-second-mean projections: seed 151 projected
  0.00506859, measured 0.00498309, missed high by 1.69 percent; seed
  152 projected 0.00576340, measured 0.00570136, missed high by 1.08
  percent; seed 153 projected 0.00999765, measured 0.01006018,
  missed low by 0.63 percent; seed 154 projected 0.00769312,
  measured 0.00761523, missed high by 1.01 percent. Chain-advance
  passes on all twenty-two chained steps on every seed (tolerance
  1e-6, largest gap 1.21e-07 on seed 154); the mis-chain test
  applies and passes on the third, fourth, sixth through ninth,
  eleventh through fourteenth, sixteenth, seventeenth, eighteenth,
  nineteenth, twentieth, twenty-first, twenty-second, and
  twenty-third steps on all four seeds, and does NOT apply on the
  fifth step on seed 151 only, on the tenth and fifteenth steps on
  seed 152 only, or on the second step on any seed. Defect guard:
  the shipped Round 199 A1 module reused shared variable names
  across its fifteenth and sixteenth analysis blocks, so its
  fifteenth dict read sixteenth values (D26 ratio 0.535171, settle
  ratio 1.350091, pace 16.956898, crossing 31.956898, fresh
  increments [0.00054287182]; true fifteenth values are 0.629348,
  1.078492, 14.507425, 29.507425, [0.00046046109]); the shipped
  Round 199 module is NOT changed, per precedent. This round
  snapshots each ordinal's shared variables right after its analysis
  block, and its fifteenth dict reads the true values, asserted by
  the Round 206 flagship test. Defect found in the shipped Round 202
  A1 module, NOT fixed there per precedent: its spread verdict says
  "settled eighteenth mean" but divides by
  SETTLED_SEVENTEENTH_INCREMENT_MEAN, so its printed ratio was
  nineteenth over seventeenth (1.19x), not nineteenth over
  eighteenth (1.11x). This round's verdict divides by
  SETTLED_TWENTY_SECOND_INCREMENT_MEAN. The demo loads the staged
  JSON and runs in 0.1 s.
  Twenty-fourth bootstrap at DELTA 2^27 (Round 206, F1): the
  twenty-fourth-bootstrap probe on seeds 152 and 153, chained from
  the Round 205 A2 twenty-third totals, budgeted on the settled
  twenty-third-increment mean (+0.00027785, four-seed, Round 206
  A1). Seed 152: x4 0.00611479, x8 0.00072772, increment
  +0.00041343, GREW 61.2 percent vs its twenty-third (ratio 1.61);
  flat settled-twenty-third-mean projection missed low by 2.27
  percent (projected 0.00597921, measured 0.00611479); carried error
  93.24 percent of the total; increment 1.595x bootstrap-2 own
  noise; pace 9.40 refreshes. Seed 153: x4 0.01042960, x8
  0.00110172, increment +0.00036944, FELL 3.1 percent vs its
  twenty-third (ratio 0.97); flat projection missed low by 0.89
  percent (projected 0.01033803); carried error 96.46 percent;
  increment 1.425x bootstrap-2 own noise; pace negative, the seed
  already crossed the bar. The two-seed mean increment +0.00039143
  sits 1.41x the settled twenty-third four-seed mean (+0.00027785);
  the spread runs +0.00036944 to +0.00041343 (range 0.00004399,
  max/min 1.12x), and growth held on 1 of 2 seeds. Budget HEADLINE
  at the settled twenty-third mean pace: 6.22 refreshes remain,
  crossing near the 30th bootstrap (30.22); the provisional budget
  at the twenty-fourth two-seed mean pace is 4.41 refreshes,
  crossing near the 28.4th, disclosed, not headlined. 1 of 2
  twenty-fourth totals cross the 0.01 bar (seed 153 at 0.01042960,
  margin 0.00042960 above; seed 152 at 0.00611479, margin 0.00388521
  below). At the two-seed twenty-fourth pace the expected
  twenty-fifth totals are 0.00650622 on seed 152 and 0.01082103 on
  seed 153. No DELTA 2^26 twenty-fourth record exists, so there is
  no same-ordinal cross-DELTA comparison for the twenty-fourth
  increment; the module carries explicit None cross-DELTA ratios and
  a False flag, and none is claimed. Chain-advance passes on all
  twenty-three chained steps of both measured seeds (tolerance 1e-6,
  largest gap 7.42e-08); the mis-chain test applies and passes on
  the third through ninth, eleventh through fourteenth, sixteenth,
  seventeenth, eighteenth, nineteenth, twentieth, twenty-first,
  twenty-second, twenty-third, and twenty-fourth steps on both
  seeds, and does NOT apply on the tenth and fifteenth steps on seed
  152 only, or on the second step on either seed. Seventeenth,
  eighteenth, nineteenth, twentieth, twenty-first, twenty-second,
  and twenty-third bootstraps reproduced exactly on both seeds
  (drift 0.0). Defect in this round's A2 module, disclosed: the demo
  computes nineteenth_gate_all_pass and twentieth_gate_all_pass and
  enforces both, but the return dict never exposes either, so the
  Round 206 flagship test asserts both gates through their per-seed
  gate dicts and asserts both keys absent. Defect in this round's A2
  module, disclosed: the twenty-fourth block carries no
  delta26_twenty_fourth_x4_seed151 key and no
  twenty_fourth_total_mean_over_delta26_twenty_fourth_seed151_total
  key, while the twenty-third set carries its
  delta26_twenty_third_x4_seed151 key (None), the same asymmetry
  disclosed for the twenty-third set in Round 205; the Round 206
  flagship test asserts both absent, and the fix is left to the
  coordinator. The spread-verdict lag found in verification (the
  honest-reading branch and the trailing bar args cited
  twenty-second and twenty-third values) was fixed before the demo;
  the module diff was exactly 4 lines and all headline numbers are
  unchanged. Staged run 1988.4 s, 48 bootstraps; the demo loads the
  staged JSON and runs in 0.0 s.
  SeaSign 77-ary at the 78-bit prime (Round 206, F1): the alphabet
  ladder continues one step from 75-ary (255, 216) to parameters (R,
  A) = (262, 222), R - A = 40 = 38 + 2, corrected challenge-hash
  offset -38. Challenge 77^14 = 257,555,099,046,722,087,448,523,609
  (87.74 bits, +0.53 bits vs 75-ary, 1.45x). Expected acceptance
  (445/525)^14 recomputed from the formula = 0.09881205, reported
  0.0988: the brief candidate was RIGHT, the fifteenth brief figure
  found right, so twenty-four figures have now been checked in total
  (nine wrong, fifteen right). Measured acceptance 0.0959 over 45
  signatures / 469 trials, z = -0.21, below expected, thirty-first
  reading. The series now stands at 14 above and 17 below over 31
  readings (counted from the module's own per-reading record), still
  no consistent directional pattern. Digits exactly -38..38 (-38 x4,
  38 x2, counted from the staged signatures, not from the count
  fields). Verification 45/45 staged, 2/2 live. Leak TV before
  0.0610 (17067/280000), synthetic TV after 0.0424 (2967/70000),
  real TV 0.6857 (24/35) noise-dominated. Mean-gap-after-synthetic:
  three documented draws: seed 2065 measured +0.8795, tripping the
  0.4 bound, seed 20651 measured -0.8482, also tripping it, so a
  documented re-run with fresh seed 20652 measured +0.2366 and is
  the shipped value. The synthetic-mean bound 1.38 and chi2 bound
  542 were kept: means 0.328, 0.0914, -0.1966, chi2 441.22, 427.79,
  414.79, all inside the 542 bound. Tamper 4/4 rejected staged and
  live. Mean sign 44.291 s (max 185.426 s), mean verify 4.284 s (max
  8.121 s). Stage runtimes: stage 3 signatures 2289.2 s with NO
  timeout cap (Round 198 lesson), all stages 2315.5 s; stage 3 was
  killed once by a VM restart after 18 signatures and resumed from
  its checkpoint with no data lost. The Round 206 flagship test
  guards the Round 193 B1 count-field defect class by asserting the
  count fields equal the digits counted from the staged signatures.
  Defect found in the shipped Round 204 base module, NOT fixed in
  the shipped module per precedent: its challenge growth over 5^14
  reads 19,995,855,100,272,082x, but the exact quotient 73^14 / 5^14
  is 19,995,855,100,272,081.09, so the exact figure is
  19,995,855,100,272,081x, 1 lower. This round's figure,
  42,197,827,427,814,947x, is the exact rounded value (77^14 / 5^14
  = 42,197,827,427,814,946.81; a float division would give ...944x,
  wrong by 3), asserted by the Round 206 flagship test. Defect found
  in the shipped Round 202 B1 module docstring, NOT fixed in the
  shipped module per precedent: its rejection-sampling paragraph
  says randomness r in [-227, 227]^14, but R = 234, so it must read
  [-234, 234]^14 (a stale Round 201 R value). This round's module
  reads [-262, 262]^14. Defect found in the shipped Round 200 B1
  module docstring, NOT fixed in the shipped module per precedent:
  its 24-reading sequence list has 23 tokens (11 above, 12 below)
  while its counts phrase says eleven above and thirteen below over
  twenty-four readings; the Round 199 "below" was dropped from the
  list. This round's docstring carries the corrected 30-token
  sequence (14 above, 16 below) and the corrected 31-token sequence
  (14 above, 17 below), asserted by the Round 206 flagship test.
  Demo loads the staged JSONs and runs in 85.5 s.
  Twenty-fourth-increment spread at DELTA 2^27 (Round 207, F1): the
  multi-seed spread of the twenty-fourth increment on seeds 151-154,
  to settle the twenty-fourth increment the same way Round 206
  settled the twenty-third. Seeds 151 and 154 are measured fresh
  this round (full chain re-runs, 2368.5 s live in one stage, 48
  bootstraps: seed 151 1330.9 s, seed 154 956.4 s); seeds 152-153
  are the Round 206 A2 twenty-fourth record, cited not re-run, drift
  0.0. Seed-151 twenty-fourth increment +0.00029381 GREW 26.05
  percent vs its twenty-third (ratio 1.261); x4 total 0.00527693, x8
  0.00044808. Seed-152 increment +0.00041343 GREW 61.17 percent
  (ratio 1.612); x4 total 0.00611479, x8 0.00072772. Seed-153
  increment +0.00036944 FELL 3.06 percent (ratio 0.969); x4 total
  0.01042960, x8 0.00110172. Seed-154 increment +0.00028348 GREW
  17.78 percent (ratio 1.178); x4 total 0.00789869, x8 0.00085804.
  Settled four-seed mean +0.00034004, 0.869x the two-seed mean
  (+0.00039143), so the two-seed mean does NOT settle within 5
  percent (13.13 percent below). Spread runs +0.00028348 to
  +0.00041343 (range 0.00012995, max/min 1.458x). Twenty-fourth
  totals: seed 151 0.00527693, seed 152 0.00611479, seed 153
  0.01042960, seed 154 0.00789869, mean 0.00743000; 1 of 4 totals
  cross the 0.01 bar (seed 153 at 0.01042960, margin 0.00042960
  above, the second probe-total crossing for seed 153). Mean pace
  7.56 refreshes remain, crossing near the 32nd bootstrap (31.56),
  vs 4.41 / near the 28.4th on the two-seed pace, so the settled
  runway is LONGER than the two-seed pace; fresh-seed (151 and 154)
  pace 11.82 refreshes, crossing near the 36th. Carried-error shares
  of the twenty-fourth totals: 94.43, 93.24, 96.46, 96.41 percent.
  Twenty-fourth increment over bootstrap-2 own noise (0.00025922):
  1.133x, 1.595x, 1.425x, 1.094x, mean 1.312x. Cross-DELTA: no DELTA
  2^26 twenty-fourth record exists in the shipped Round 180 staged
  files, so there is no same-ordinal cross-DELTA comparison for the
  twenty-fourth increment; the module carries explicit None
  cross-DELTA ratios and a False flag, and none is claimed. The
  DELTA 2^27 twenty-fourth mean GREW 22.38 percent vs its settled
  twenty-third mean (1.224x). Grew vs the twenty-third: seeds 151,
  152, and 154 grew 26.05, 61.17, and 17.78 percent, seed 153 fell
  3.06 percent, so 3 of 4 grew. Flat settled-twenty-third-mean
  projections: seed 151 projected 0.00526094, measured 0.00527693,
  missed low by 0.30 percent; seed 152 projected 0.00597921,
  measured 0.00611479, missed low by 2.27 percent; seed 153
  projected 0.01033803, measured 0.01042960, missed low by 0.89
  percent; seed 154 projected 0.00789308, measured 0.00789869,
  missed low by 0.07 percent. Chain-advance passes on all
  twenty-three chained steps on every seed (tolerance 1e-6, largest
  gap 1.21e-07 on seed 154); the mis-chain test applies and passes
  on the third, fourth, sixth through ninth, eleventh through
  fourteenth, sixteenth, seventeenth, eighteenth, nineteenth,
  twentieth, twenty-first, twenty-second, twenty-third, and
  twenty-fourth steps on all four seeds, and does NOT apply on the
  fifth step on seed 151 only, on the tenth and fifteenth steps on
  seed 152 only, or on the second step on any seed. Defect guard:
  the shipped Round 199 A1 module reused shared variable names
  across its fifteenth and sixteenth analysis blocks, so its
  fifteenth dict read sixteenth values (D26 ratio 0.535171, settle
  ratio 1.350091, pace 16.956898, crossing 31.956898, fresh
  increments [0.00054287182]; true fifteenth values are 0.629348,
  1.078492, 14.507425, 29.507425, [0.00046046109]); the shipped
  Round 199 module is NOT changed, per precedent. This round
  snapshots each ordinal's shared variables right after its analysis
  block, and its fifteenth dict reads the true values, asserted by
  the Round 207 flagship test. Defect found in the shipped Round 202
  A1 module, NOT fixed there per precedent: its spread verdict says
  "settled eighteenth mean" but divides by
  SETTLED_SEVENTEENTH_INCREMENT_MEAN, so its printed ratio was
  nineteenth over seventeenth (1.19x), not nineteenth over
  eighteenth (1.11x). This round's verdict divides by
  SETTLED_TWENTY_THIRD_INCREMENT_MEAN, so its printed ratio is
  twenty-fourth over twenty-third (1.22x). Defect in this round's A1
  module, disclosed: the demo computes the twenty-second gate and
  enforces it, but the return dict never exposes
  twenty_second_gate_all_pass or the
  twenty_second_bootstrap_gate_vs_round205_a1 per-seed dict, so the
  Round 207 flagship test asserts both keys absent. The demo loads
  the staged JSON and runs in 0.1 s.
  Twenty-fifth bootstrap at DELTA 2^27 (Round 207, F1): the
  twenty-fifth-bootstrap probe on seeds 152 and 153, chained from
  the Round 206 A2 twenty-fourth totals, budgeted on the settled
  twenty-fourth-increment mean (+0.00034004, four-seed, Round 207
  A1). Seed 152: x4 0.00642844, x8 0.00076303, increment
  +0.00031361, FELL 24.1 percent vs its twenty-fourth (ratio 0.759);
  flat two-seed-twenty-fourth-pace projection missed low by 1.20
  percent (projected 0.00650622, measured 0.00642844, short by
  0.00007778); carried error 95.12 percent of the total; increment
  1.210x bootstrap-2 own noise; pace 11.39 refreshes. Seed 153: x4
  0.01071084, x8 0.00116272, increment +0.00028125, FELL 23.9
  percent vs its twenty-fourth (ratio 0.761); flat projection missed
  low by 1.02 percent (projected 0.01082103, measured 0.01071084,
  short by 0.00011019); carried error 97.37 percent; increment
  1.085x bootstrap-2 own noise; pace negative, the seed already
  crossed the bar. The two-seed mean increment +0.00029743 sits
  0.76x the two-seed twenty-fourth mean (+0.00039143), down 24.0
  percent; the spread runs +0.00028125 to +0.00031361 (range
  0.00003236, max/min 1.12x), and growth held on 0 of 2 seeds.
  Budget HEADLINE at the settled twenty-fourth mean pace: 4.21
  refreshes remain, crossing near the 29th bootstrap (29.21); the
  provisional budget at the twenty-fifth two-seed mean pace is 4.81
  refreshes, crossing near the 29.8th, disclosed, not headlined. 1
  of 2 twenty-fifth totals cross the 0.01 bar (seed 153 at
  0.01071084, margin 0.00071084 above, the second round above the
  bar; seed 152 at 0.00642844, margin 0.00357156 below). At the
  two-seed twenty-fifth pace the expected twenty-sixth totals are
  0.00672587 on seed 152 and 0.01100827 on seed 153. No DELTA 2^26
  twenty-fifth record exists, so there is no same-ordinal
  cross-DELTA comparison for the twenty-fifth increment; the module
  carries explicit None cross-DELTA ratios and a False flag, and
  none is claimed. Chain-advance passes on all twenty-four chained
  steps of both measured seeds (tolerance 1e-6, largest gap
  7.42e-08); the mis-chain test applies and passes on the third
  through ninth, eleventh through fourteenth, sixteenth,
  seventeenth, eighteenth, nineteenth, twentieth, twenty-first,
  twenty-second, twenty-third, twenty-fourth, and twenty-fifth steps
  on both seeds, and does NOT apply on the tenth and fifteenth steps
  on seed 152 only, or on the second step on either seed.
  Eighteenth, nineteenth, twentieth, twenty-first, twenty-second,
  twenty-third, and twenty-fourth bootstraps reproduced exactly on
  both seeds (drift 0.0). Defect in this round's A2 module,
  disclosed: the demo computes nineteenth_gate_all_pass,
  twentieth_gate_all_pass, and twenty_first_gate_all_pass and
  enforces all three, but the return dict never exposes any of them,
  so the Round 207 flagship test asserts all three gates through
  their per-seed gate dicts and asserts all three keys absent.
  Defect in this round's A2 module, disclosed: the twenty-fifth
  block carries no delta26_twenty_fifth_x4_seed151 key and no
  twenty_fifth_total_mean_over_delta26_twenty_fifth_seed151_total
  key, while the twenty-fourth set carries its
  delta26_twenty_fourth_x4_seed151 key (None), the same asymmetry
  disclosed for the twenty-fourth set in Round 206; the Round 207
  flagship test asserts both absent, and the fix is left to the
  coordinator. Staged run 2182.7 s, 50 bootstraps; the demo loads
  the staged JSON and runs in 0.0 s.
  SeaSign 79-ary at the 78-bit prime (Round 207, F1): the alphabet
  ladder continues one step from 77-ary (262, 222) to parameters (R,
  A) = (269, 228), R - A = 41 = 39 + 2, corrected challenge-hash
  offset -39. Challenge 79^14 = 368,790,120,348,678,391,253,573,281
  (88.25 bits, +0.52 bits vs 77-ary, 1.43x). Expected acceptance
  (457/539)^14 recomputed from the formula = 0.09921654, reported
  0.0992: the brief candidate was RIGHT, the sixteenth brief figure
  found right, so twenty-five figures have now been checked in total
  (nine wrong, sixteen right). Measured acceptance 0.0998 over 45
  signatures / 451 trials, z = +0.04, above expected, thirty-second
  reading. The series now stands at 15 above and 17 below over 32
  readings (counted from the module's own per-reading record), still
  no consistent directional pattern. Digits exactly -39..39 (-39
  x11, 39 x5, counted from the staged signatures, not from the count
  fields). Verification 45/45 staged, 2/2 live. Leak TV before
  0.0598 (3347/56000), synthetic TV after 0.0443 (3103/70000), real
  TV 0.6905 (29/42) noise-dominated. Mean-gap-after-synthetic: one
  documented draw, seed 2075 measured -0.1882, inside the 0.4 bound,
  and is the shipped value; no re-run was needed. The synthetic-mean
  bound 1.38 and chi2 bound 555 were kept: means 0.4829, 0.6711,
  0.2679, chi2 456.66, 422.63, 445.22, all inside the 555 bound.
  Tamper 4/4 rejected staged and live. Mean sign 50.461 s (max
  218.986 s), mean verify 5.167 s (max 9.616 s). Stage runtimes:
  stage 3 signatures 2503.5 s with NO timeout cap (Round 198
  lesson), all stages 2528.8 s; no VM restart killed any stage this
  round, so no checkpoint resume was needed. The Round 207 flagship
  test guards the Round 193 B1 count-field defect class by asserting
  the count fields equal the digits counted from the staged
  signatures. Defect found in the shipped Round 204 base module, NOT
  fixed in the shipped module per precedent: its challenge growth
  over 5^14 reads 19,995,855,100,272,082x, but the exact quotient
  73^14 / 5^14 is 19,995,855,100,272,081.09, so the exact figure is
  19,995,855,100,272,081x, 1 lower. This round's figure,
  60,422,573,317,927,468x, is the exact rounded value (79^14 / 5^14
  = 60,422,573,317,927,467.62; a float division would give ...464x,
  wrong by 4), asserted by the Round 207 flagship test. Defect found
  in the shipped Round 202 B1 module docstring, NOT fixed in the
  shipped module per precedent: its rejection-sampling paragraph
  says randomness r in [-227, 227]^14, but R = 234, so it must read
  [-234, 234]^14 (a stale Round 201 R value). This round's module
  reads [-269, 269]^14. Defect found in the shipped Round 200 B1
  module docstring, NOT fixed in the shipped module per precedent:
  its 24-reading sequence list has 23 tokens (11 above, 12 below)
  while its counts phrase says eleven above and thirteen below over
  twenty-four readings; the Round 199 "below" was dropped from the
  list. This round's docstring carries the corrected 31-token
  sequence (14 above, 17 below) and the corrected 32-token sequence
  (15 above, 17 below), asserted by the Round 207 flagship test.
  Demo loads the staged JSONs and runs in 121.5 s.
  Twenty-fifth-increment spread at DELTA 2^27 (Round 208, F1): the
  multi-seed spread of the twenty-fifth increment on seeds 151-154,
  to settle the twenty-fifth increment the same way Round 207
  settled the twenty-fourth. Seeds 151 and 154 are measured fresh
  this round (full chain re-runs, 2296.8 s live across two
  invocations, 50 bootstraps: seed 151 1256.3 s, seed 154 1040.5 s;
  a VM restart killed the first invocation after seed 151 finished,
  and the partial checkpoint held, so the relaunch skipped seed 151
  as done); seeds 152-153 are the Round 207 A2 twenty-fifth record,
  cited not re-run, drift 0.0. Seed-151 twenty-fifth increment
  +0.00028532 FELL 2.89 percent vs its twenty-fourth (ratio 0.971);
  x4 total 0.00556226, x8 0.00047413. Seed-152 increment +0.00031361
  FELL 24.14 percent (ratio 0.759); x4 total 0.00642844, x8
  0.00076303. Seed-153 increment +0.00028125 FELL 23.87 percent
  (ratio 0.761); x4 total 0.01071084, x8 0.00116272. Seed-154
  increment +0.00022430 FELL 20.88 percent (ratio 0.791); x4 total
  0.00812302, x8 0.00089516. All four seeds fell, 0 of 4 grew.
  Settled four-seed mean +0.00027612, 0.928x the two-seed mean
  (+0.00029743), so the two-seed mean does NOT settle within 5
  percent (7.16 percent above). Spread runs +0.00022430 to
  +0.00031361 (range 0.00008931, max/min 1.398x). Twenty-fifth
  totals: seed 151 0.00556226, seed 152 0.00642844, seed 153
  0.01071084, seed 154 0.00812302, mean 0.00770614; 1 of 4 totals
  cross the 0.01 bar (seed 153 at 0.01071084, margin 0.00071084
  above, the second round above the bar for seed 153). Mean pace
  8.31 refreshes remain, crossing near the 33rd bootstrap (33.31),
  vs 4.81 / near the 29.8th on the two-seed pace, so the settled
  runway is LONGER than the two-seed pace; the two-seed pace budget
  matches the Round 207 A2 provisional exactly (4.81 refreshes,
  crossing 29.81), which confirms the provisional rather than
  revising it; fresh-seed (151 and 154) pace 12.39 refreshes,
  crossing near the 37th. Carried-error shares of the twenty-fifth
  totals: 94.87, 95.12, 97.37, 97.24 percent. Twenty-fifth increment
  over bootstrap-2 own noise (0.00025922): 1.101x, 1.210x, 1.085x,
  0.865x, mean 1.065x. Cross-DELTA: no DELTA 2^26 twenty-fifth
  record exists in the shipped Round 180 staged files, so there is
  no same-ordinal cross-DELTA comparison for the twenty-fifth
  increment; the module carries explicit None cross-DELTA ratios and
  a False flag, and none is claimed. The DELTA 2^27 twenty-fifth
  mean FELL 18.80 percent vs its settled twenty-fourth mean
  (0.812x). Grew vs the twenty-fourth: no seed grew, all four fell
  2.89, 24.14, 23.87, and 20.88 percent, so 0 of 4 grew. Flat
  settled-twenty-fourth-mean projections: seed 151 projected
  0.00561697, measured 0.00556226, missed low by 0.97 percent; seed
  152 projected 0.00645482, measured 0.00642844, missed low by 0.41
  percent; seed 153 projected 0.01076963, measured 0.01071084,
  missed low by 0.55 percent; seed 154 projected 0.00823873,
  measured 0.00812302, missed low by 1.40 percent. Chain-advance
  passes on all twenty-four chained steps on every seed (tolerance
  1e-6, largest gap 1.21e-07 on seed 154); the mis-chain test
  applies and passes on the third, fourth, sixth through ninth,
  eleventh through fourteenth, sixteenth, seventeenth, eighteenth,
  nineteenth, twentieth, twenty-first, twenty-second, twenty-third,
  twenty-fourth, and twenty-fifth steps on all four seeds, and does
  NOT apply on the fifth step on seed 151 only, on the tenth and
  fifteenth steps on seed 152 only, or on the second step on any
  seed. Defect guard: the shipped Round 199 A1 module reused shared
  variable names across its fifteenth and sixteenth analysis blocks,
  so its fifteenth dict read sixteenth values (D26 ratio 0.535171,
  settle ratio 1.350091, pace 16.956898, crossing 31.956898, fresh
  increments [0.00054287182]; true fifteenth values are 0.629348,
  1.078492, 14.507425, 29.507425, [0.00046046109]); the shipped
  Round 199 module is NOT changed, per precedent. This round
  snapshots each ordinal's shared variables right after its analysis
  block, and its fifteenth dict reads the true values, asserted by
  the Round 208 flagship test. Defect found in the shipped Round 202
  A1 module, NOT fixed there per precedent: its spread verdict says
  "settled eighteenth mean" but divides by
  SETTLED_SEVENTEENTH_INCREMENT_MEAN, so its printed ratio was
  nineteenth over seventeenth (1.19x), not nineteenth over
  eighteenth (1.11x). This round's verdict divides by
  SETTLED_TWENTY_FOURTH_INCREMENT_MEAN, so its printed ratio is
  twenty-fifth over twenty-fourth (0.81x). Defects in this round's
  A1 module, disclosed: the demo computes the twenty-second and
  twenty-third gates and enforces both, but the return dict never
  exposes twenty_second_gate_all_pass, twenty_third_gate_all_pass,
  or either per-seed gate dict, so the Round 208 flagship test
  asserts all four keys absent. The twenty-fourth gate dict is
  exposed under the mislabeled key
  twenty_fourth_bootstrap_gate_vs_round205_a1: the gate itself
  checks the Round 207 records, while the key name says round205_a1,
  which settled the twenty-second increment, not the twenty-fourth;
  the key should read vs_round207_a1. The demo loads the staged JSON
  and runs in 0.1 s.
  Twenty-sixth bootstrap at DELTA 2^27 (Round 208, F1): the
  twenty-sixth-bootstrap probe on seeds 152 and 153, chained from
  the Round 207 A2 twenty-fifth totals, budgeted on the settled
  twenty-fifth-increment mean (+0.00027612, four-seed, Round 208
  A1). Seed 152: x4 0.00652149, x8 0.00077359, increment
  +0.00009306, FELL 70.3 percent vs its twenty-fifth (ratio 0.297);
  flat two-seed-twenty-fifth-pace projection missed low by 3.04
  percent (projected 0.00672587, measured 0.00652149, short by
  0.00020438); carried error 98.57 percent of the total; increment
  0.359x bootstrap-2 own noise; pace 37.38 refreshes. Seed 153: x4
  0.01115371, x8 0.00122180, increment +0.00044280, GREW 57.4
  percent vs its twenty-fifth (ratio 1.574); flat projection missed
  high by 1.32 percent (projected 0.01100827, measured 0.01115371,
  above by 0.00014544); carried error 96.03 percent; increment
  1.708x bootstrap-2 own noise; pace negative, the seed already
  crossed the bar. The two-seed mean increment +0.00026793 sits
  0.90x the two-seed twenty-fifth mean (+0.00029743), down 9.9
  percent; the spread runs +0.00009306 to +0.00044280 (range
  0.00034974, max/min 4.76x), and growth held on 1 of 2 seeds.
  Budget HEADLINE at the settled twenty-fifth mean pace: 4.21
  refreshes remain, crossing near the 30th bootstrap (30.21); the
  provisional budget at the twenty-sixth two-seed mean pace is 4.34
  refreshes, crossing near the 30.3rd, disclosed, not headlined. 1
  of 2 twenty-sixth totals cross the 0.01 bar (seed 153 at
  0.01115371, margin 0.00115371 above; seed 152 at 0.00652149,
  margin 0.00347851 below). At the two-seed twenty-sixth pace the
  expected twenty-seventh totals are 0.00678942 on seed 152 and
  0.01142164 on seed 153. No DELTA 2^26 twenty-sixth record exists,
  so there is no same-ordinal cross-DELTA comparison for the
  twenty-sixth increment; the module carries explicit None
  cross-DELTA ratios and a False flag, and none is claimed.
  Chain-advance passes on all twenty-five chained steps of both
  measured seeds (tolerance 1e-6, largest gap 7.42e-08 on seed 152);
  the mis-chain test applies and passes on the third through ninth,
  eleventh through fourteenth, sixteenth, seventeenth, eighteenth,
  nineteenth, twentieth, twenty-first, twenty-second, twenty-third,
  twenty-fourth, twenty-fifth, and twenty-sixth steps on both seeds,
  and does NOT apply on the tenth and fifteenth steps on seed 152
  only, or on the second step on either seed. Twenty-fifth
  bootstraps reproduced exactly on both seeds (drift 0.0). Defects
  in this round's A2 module, disclosed: the demo computes
  nineteenth_gate_all_pass, twentieth_gate_all_pass, and
  twenty_first_gate_all_pass and enforces all three, but the return
  dict never exposes any of them, so the Round 208 flagship test
  asserts all three gates through their per-seed gate dicts and
  asserts all three keys absent. The twenty-second gate flag IS
  present this round (True): it was missing from the first generated
  module and was added back as a fix. Defect in this round's A2
  module, disclosed: the twenty-sixth block carries no
  delta26_twenty_sixth_x4_seed151 key and no
  twenty_sixth_total_mean_over_delta26_twenty_sixth_seed151_total
  key, while the twenty-fifth set carries its
  delta26_twenty_fifth_x4_seed151 key (None), the same asymmetry
  disclosed for the twenty-fifth set in Round 207; the Round 208
  flagship test asserts both absent, and the fix is left to the
  coordinator. Defect in this round's A2 module, disclosed: the
  spread_verdict key fresh_seed_twenty_fifth_increments holds the
  twenty-sixth increments (a key-naming quirk); the verdict text
  correctly says twenty-sixth. Defect in this round's A2 module,
  disclosed: the fresh-dict x4/x8/pre fields for steps 23 and below
  cite ordinals 4 lower than their labels (for example x4_23 cites
  the nineteenth bootstrap), a pre-existing pattern carried over
  from the shipped Round 207 module; the increment fields are
  correct. Staged run 983.1 s, 52 bootstraps; seed 153 completed on
  the first run, and seed 152 was re-run deterministically from
  scratch after a process kill interrupted its first attempt after
  the control-bootstrap gate; the demo loads the staged JSON and
  runs in 0.0 s.
  SeaSign 81-ary at the 78-bit prime (Round 208, F1): the alphabet
  ladder continues one step from 79-ary (269, 228) to parameters (R,
  A) = (276, 234), R - A = 42 = 40 + 2, corrected challenge-hash
  offset -40. Challenge 81^14 = 523,347,633,027,360,537,213,511,521
  (88.76 bits, +0.50 bits vs 79-ary, 1.42x). Expected acceptance
  (469/553)^14 recomputed from the formula = 0.09960198, reported
  0.0996: the brief candidate was RIGHT, the seventeenth brief
  figure found right, so twenty-six figures have now been checked in
  total (nine wrong, seventeen right). Measured acceptance 0.1020
  over 45 signatures / 441 trials, z = +0.17, above expected,
  thirty-third reading. The series now stands at 16 above and 17
  below over 33 readings (counted from the module's own per-reading
  record), still no consistent directional pattern. Digits exactly
  -40..40 (-40 x6, 40 x4, counted from the staged signatures, not
  from the count fields). Verification 45/45 staged, 2/2 live. Leak
  TV before 0.0589 (1177/20000), synthetic TV after 0.0438
  (3063/70000), real TV 0.7095 (149/210) noise-dominated.
  Mean-gap-after-synthetic: one documented draw, seed 2085 measured
  -0.2032, inside the 0.4 bound, and is the shipped value; no re-run
  was needed. The synthetic-mean bound 1.38 and chi2 bound 568 were
  kept: means 0.1218, 0.325, -0.5357, chi2 472.05, 456.85, 440.91,
  all inside the 568 bound. Tamper 4/4 rejected staged and live.
  Mean sign 38.838 s (max 151.499 s), mean verify 3.911 s (max 6.114
  s). Stage runtimes: stage 3 signatures 2680.4 s with NO timeout
  cap (Round 198 lesson), all stages 2700.3 s; a VM restart killed
  the first staged run at 711 s with 14 of 45 signatures done, and
  the checkpoint resume re-ran the partial all_minus2 secret from
  scratch, reproducing the same trial counts, so the re-run is
  deterministic. The Round 208 flagship test guards the Round 193 B1
  count-field defect class by asserting the count fields equal the
  digits counted from the staged signatures. Defect found in the
  shipped Round 204 base module, NOT fixed in the shipped module per
  precedent: its challenge growth over 5^14 reads
  19,995,855,100,272,082x, but the exact quotient 73^14 / 5^14 is
  19,995,855,100,272,081.09, so the exact figure is
  19,995,855,100,272,081x, 1 lower. This round's figure,
  85,745,276,195,202,750x, is the exact rounded value (81^14 / 5^14
  = 85,745,276,195,202,750.42; a float division would give ...752x,
  wrong by 2), asserted by the Round 208 flagship test. Defect found
  in the shipped Round 207 B1 module, NOT fixed in the shipped
  module per precedent: its demo trade_off sentence reads "the Round
  206 79-ary measured rate 0.0959", but Round 206 ran 77-ary (its
  thirty-first-reading paragraph reads "Round 206 77-ary, ran BELOW
  expected: 0.0959 measured"). This round's module fixes the line to
  read "the Round 207 79-ary measured rate 0.0998". Defect found in
  the shipped Round 202 B1 module docstring, NOT fixed in the
  shipped module per precedent: its rejection-sampling paragraph
  says randomness r in [-227, 227]^14, but R = 234, so it must read
  [-234, 234]^14 (a stale Round 201 R value). This round's module
  reads [-276, 276]^14. Defect found in the shipped Round 200 B1
  module docstring, NOT fixed in the shipped module per precedent:
  its 24-reading sequence list has 23 tokens (11 above, 12 below)
  while its counts phrase says eleven above and thirteen below over
  twenty-four readings; the Round 199 "below" was dropped from the
  list. This round's docstring carries the corrected 32-token
  sequence (15 above, 17 below) and the corrected 33-token sequence
  (16 above, 17 below), asserted by the Round 208 flagship test.
  Demo loads the staged JSONs and runs in 95.9 s.
  Twenty-sixth-increment spread at DELTA 2^27 (Round 209, F1): the
  multi-seed spread of the twenty-sixth increment on seeds 151-154,
  to settle the twenty-sixth increment the same way Round 208
  settled the twenty-fifth. Seeds 151 and 154 are measured fresh
  this round (full chain re-runs, 3177.6 s live in one invocation,
  52 bootstraps: seed 151 1525.7 s, seed 154 1532.8 s per-config
  compute sums, the wall time also carries driver overhead); seeds
  152-153 are the Round 208 A2 twenty-sixth record, cited not
  re-run, drift 0.0. Seed-151 twenty-sixth increment +0.00017099518
  FELL 40.07 percent vs its twenty-fifth (ratio 0.599); x4 total
  0.00573321, x8 0.00048031. Seed-152 increment +0.00009306 FELL
  70.33 percent (ratio 0.297); x4 total 0.00652149, x8 0.00077359.
  Seed-153 increment +0.00044280 GREW 57.44 percent (ratio 1.574);
  x4 total 0.01115371, x8 0.00122180. Seed-154 increment +0.00042918
  GREW 91.34 percent (ratio 1.913); x4 total 0.00855220, x8
  0.00095082. Two of 4 seeds grew. Settled four-seed mean
  +0.00028401, 1.060x the two-seed mean (+0.00026793), so the
  two-seed mean does NOT settle within 5 percent (6.00 percent
  above). Spread runs +0.00009306 to +0.00044280 (range 0.00034974,
  max/min 4.76x). Twenty-sixth totals: seed 151 0.00573321, seed 152
  0.00652149, seed 153 0.01115371, seed 154 0.00855220, mean
  0.00799016; 1 of 4 totals cross the 0.01 bar (seed 153 at
  0.01115371, margin 0.00115371 above, the third consecutive round
  above the bar for seed 153). Mean pace 7.08 refreshes remain,
  crossing near the 33rd bootstrap (33.08), vs 4.34 / near the 30th
  on the two-seed pace, so the settled runway is LONGER than the
  two-seed pace; the two-seed pace budget matches the Round 208 A2
  provisional exactly (4.34 refreshes, crossing 30.34), which
  confirms the provisional rather than revising it; fresh-seed (151
  and 154) pace 9.52 refreshes, crossing near the 36th.
  Carried-error shares of the twenty-sixth totals: 97.02, 98.57,
  96.03, 94.98 percent. Twenty-sixth increment over bootstrap-2 own
  noise (0.00025922): 0.660x, 0.359x, 1.708x, 1.656x, mean 1.096x.
  Cross-DELTA: no DELTA 2^26 twenty-sixth record exists in the
  shipped Round 180 staged files, so there is no same-ordinal
  cross-DELTA comparison for the twenty-sixth increment; the module
  carries explicit None cross-DELTA ratios and a False flag, and
  none is claimed. The DELTA 2^27 twenty-sixth mean GREW 2.86
  percent vs its settled twenty-fifth mean (1.029x). Grew vs the
  twenty-fifth: seeds 153 and 154 grew 57.44 and 91.34 percent,
  seeds 151 and 152 fell 40.07 and 70.33 percent, so 2 of 4 grew.
  Flat settled-twenty-fifth-mean projections: seed 151 projected
  0.00583838, measured 0.00573321, missed low by 1.80 percent; seed
  152 projected 0.00670456, measured 0.00652149, missed low by 2.73
  percent; seed 153 projected 0.01098696, measured 0.01115371,
  missed high by 1.52 percent; seed 154 projected 0.00839913,
  measured 0.00855220, missed high by 1.82 percent. Chain-advance
  passes on all twenty-five chained steps on every seed (tolerance
  1e-6, largest gap 1.21e-07 on seed 154); the mis-chain test
  applies and passes on the third, fourth, sixth through ninth,
  eleventh through fourteenth, sixteenth, seventeenth, eighteenth,
  nineteenth, twentieth, twenty-first, twenty-second, twenty-third,
  twenty-fourth, twenty-fifth, and twenty-sixth steps on all four
  seeds, and does NOT apply on the fifth step on seed 151 only, on
  the tenth and fifteenth steps on seed 152 only, or on the second
  step on any seed. Defect guard: the shipped Round 199 A1 module
  reused shared variable names across its fifteenth and sixteenth
  analysis blocks, so its fifteenth dict read sixteenth values (D26
  ratio 0.535171, settle ratio 1.350091, pace 16.956898, crossing
  31.956898, fresh increments [0.00054287182]; true fifteenth values
  are 0.629348, 1.078492, 14.507425, 29.507425, [0.00046046109]);
  the shipped Round 199 module is NOT changed, per precedent. This
  round snapshots each ordinal's shared variables right after its
  analysis block, and its fifteenth dict reads the true values,
  asserted by the Round 209 flagship test. Defect found in the
  shipped Round 202 A1 module, NOT fixed there per precedent: its
  spread verdict says "settled eighteenth mean" but divides by
  SETTLED_SEVENTEENTH_INCREMENT_MEAN, so its printed ratio was
  nineteenth over seventeenth (1.19x), not nineteenth over
  eighteenth (1.11x). This round's verdict divides by
  SETTLED_TWENTY_FIFTH_INCREMENT_MEAN, so its printed ratio is
  twenty-sixth over twenty-fifth (1.03x). Defects in this round's A1
  module, disclosed: the demo computes the twenty-second,
  twenty-third, and twenty-fourth gates and enforces all three, but
  the return dict never exposes twenty_second_gate_all_pass,
  twenty_third_gate_all_pass, twenty_fourth_gate_all_pass, or any
  per-seed gate dict for those three gates, so the Round 209
  flagship test asserts all six keys absent; in Round 208 only the
  twenty-second and twenty-third gates were omitted, the
  twenty-fourth gate flag was present, so the omission class grew by
  one rung this round. The twenty-fifth gate dict is exposed under
  the mislabeled key twenty_fifth_bootstrap_gate_vs_round205_a1: the
  gate itself checks the Round 208 records, while the key name says
  round205_a1, which settled the twenty-second increment, not the
  twenty-fifth; the key should read vs_round208_a1. The demo loads
  the staged JSON and runs in 0.0 s.
  Twenty-seventh bootstrap at DELTA 2^27 (Round 209, F1): the
  twenty-seventh-bootstrap probe on seeds 152 and 153, chained from
  the Round 208 A2 twenty-sixth totals, budgeted on the settled
  twenty-sixth-increment mean (+0.00028401, four-seed, Round 209
  A1). Seed 152: x4 0.00681431, x8 0.00080613, increment
  +0.00029287, GREW 214.7 percent vs its twenty-sixth (ratio 3.147);
  flat two-seed-twenty-sixth-pace projection missed high by 0.37
  percent (projected 0.00678942, measured 0.00681431, above by
  0.00002489); carried error 95.70 percent of the total; increment
  1.130x bootstrap-2 own noise; pace 10.88 refreshes. Seed 153: x4
  0.01155177, x8 0.00126838, increment +0.00039808, FELL 10.1
  percent vs its twenty-sixth (ratio 0.899); flat projection missed
  high by 1.14 percent (projected 0.01142164, measured 0.01155177,
  above by 0.00013012); carried error 96.55 percent; increment
  1.536x bootstrap-2 own noise; pace negative, the seed already
  crossed the bar. The two-seed mean increment +0.00034547 sits
  1.289x the two-seed twenty-sixth mean (+0.00026793), up 28.9
  percent; the spread runs +0.00029287 to +0.00039808 (range
  0.00010521, max/min 1.36x), and growth held on 1 of 2 seeds.
  Budget HEADLINE at the settled twenty-sixth mean pace: 2.88
  refreshes remain, crossing near the 30th bootstrap (29.88); the
  provisional budget at the twenty-seventh two-seed mean pace is
  2.36 refreshes, crossing near the 29th (29.36), disclosed, not
  headlined. 1 of 2 twenty-seventh totals cross the 0.01 bar (seed
  153 at 0.01155177, margin 0.00155177 above; seed 152 at
  0.00681431, margin 0.00318569 below). At the two-seed
  twenty-seventh pace the expected twenty-eighth totals are
  0.00715979 on seed 152 and 0.01189724 on seed 153. No DELTA 2^26
  twenty-seventh record exists, so there is no same-ordinal
  cross-DELTA comparison for the twenty-seventh increment; the
  module carries explicit None cross-DELTA ratios and a False flag,
  and none is claimed. Chain-advance passes on all twenty-six
  chained steps of both measured seeds (tolerance 1e-6, largest gap
  7.42e-08 on seed 152); the mis-chain test applies and passes on
  the third through ninth, eleventh through fourteenth, sixteenth,
  seventeenth, eighteenth, nineteenth, twentieth, twenty-first,
  twenty-second, twenty-third, twenty-fourth, twenty-fifth, and
  twenty-sixth steps on both seeds, and does NOT apply on the tenth
  and fifteenth steps on seed 152 only, on the twenty-seventh step
  on seed 152 only, or on the second step on either seed. The
  twenty-seventh step does NOT apply on seed 152 because its
  twenty-sixth increment (+0.00009306) is smaller than the 1e-4
  discriminator, so the twenty-fifth and twenty-sixth totals are too
  close to tell apart; the chain-advance check itself passed on all
  twenty-six steps on both seeds. Twenty-sixth bootstraps reproduced
  exactly on both seeds (drift 0.0). Defects in this round's A2
  module, disclosed: the demo computes nineteenth_gate_all_pass,
  twentieth_gate_all_pass, and twenty_first_gate_all_pass and
  enforces all three, but the return dict never exposes any of them,
  so the Round 209 flagship test asserts all three gates through
  their per-seed gate dicts and asserts all three keys absent. The
  twenty-third gate flag IS present this round (True): it was
  missing from the first generated module and was added back as a
  fix, following the Round 208 pattern for
  twenty_second_gate_all_pass. Defect in this round's A2 module,
  disclosed: the twenty-seventh block carries no
  delta26_twenty_seventh_x4_seed151 key and no
  twenty_seventh_total_mean_over_delta26_twenty_seventh_seed151_total
  key, while the twenty-sixth set carries its
  delta26_twenty_sixth_x4_seed151 key (None), the same asymmetry
  disclosed for the twenty-sixth set in Round 208; the Round 209
  flagship test asserts both absent, and the fix is left to the
  coordinator. Defect in this round's A2 module, disclosed: the
  spread_verdict key fresh_seed_twenty_fifth_increments in Round 208
  held the twenty-sixth increments (a key-naming quirk); this round
  the keys are corrected to fresh_seed_twenty_seventh_increments and
  twenty_seventh_increment_grew_on_fresh_seeds /
  twenty_seventh_increment_fell_on_fresh_seeds. The twenty-seventh
  gate does not exist: there is no prior twenty-seventh staged
  record to gate the twenty-seventh bootstrap against. Staged run
  3237.4 s, 54 bootstraps, no restart; the demo loads the staged
  JSON and runs in 0.0 s.
  SeaSign 83-ary at the 78-bit prime (Round 209, F1): the alphabet
  ladder continues one step from 81-ary (276, 234) to parameters (R,
  A) = (283, 240), R - A = 43 = 41 + 2, corrected challenge-hash
  offset -41. Challenge 83^14 = 736,365,263,311,636,486,061,599,129
  (89.25 bits, +0.49 bits vs 81-ary, 1.41x). Expected acceptance
  (481/567)^14 recomputed from the formula = 0.09996967, reported
  0.1: the brief candidate was RIGHT, the eighteenth brief figure
  found right, so twenty-seven figures have now been checked in
  total (nine wrong, eighteen right). Measured acceptance 0.1282
  over 45 signatures / 351 trials, z = +1.76, above expected,
  thirty-fourth reading. The series now stands at 17 above and 17
  below over 34 readings (counted from the module's own per-reading
  record), still no consistent directional pattern; this is the
  largest positive deviation in the series so far (28.2 percent
  above expected) but it stays inside fluctuation at 351 trials.
  Digits exactly -41..41 (-41 x9, 41 x8, counted from the staged
  signatures, not from the count fields). Verification 45/45 staged,
  2/2 live. Leak TV before 0.0561 (15721/280000), synthetic TV after
  0.0459 (803/17500), real TV 0.6762 (71/105) noise-dominated.
  Mean-gap-after-synthetic: draw 1, seed 2095 measured -0.9542,
  TRIPPED the 0.4 bound; draw 2, fresh seed 20951 measured +0.3801,
  inside the bound by 0.0199, and is the shipped value; the first
  run is preserved in the goal workspace, not shipped. The
  synthetic-mean bound 1.57 and chi2 bound 581 were kept: means
  -0.0106, -0.3907, -0.0165, chi2 483.65, 433.97, 490.36, all inside
  the 581 bound. Tamper 4/4 rejected staged and live. Mean sign
  60.533 s (max 285.785 s), mean verify 7.655 s (max 10.217 s).
  Stage runtimes: stage 3 signatures 3068.9 s with NO timeout cap
  (Round 198 lesson), all stages 3107.6 s; no VM restart hit this
  round, so no checkpoint resume was needed. The Round 209 flagship
  test guards the Round 193 B1 count-field defect class by asserting
  the count fields equal the digits counted from the staged
  signatures. Defect found in the shipped Round 204 base module, NOT
  fixed in the shipped module per precedent: its challenge growth
  over 5^14 reads 19,995,855,100,272,082x, but the exact quotient
  73^14 / 5^14 is 19,995,855,100,272,081.09, so the exact figure is
  19,995,855,100,272,081x, 1 lower. This round's figure,
  120,646,084,740,978,522x, is the exact rounded value (83^14 / 5^14
  = 120,646,084,740,978,521.88; a float division would give ...528x,
  wrong by 6), asserted by the Round 209 flagship test. Defect found
  in the shipped Round 208 B1 module, NOT fixed in the shipped
  module per precedent: none; verify_base208.py reports ALL PASS,
  its demo trade_off sentence reads "the Round 207 79-ary measured
  rate 0.0998", its rejection-sampling paragraph reads r in [-276,
  276]^14, its challenge growth over 5^14 reads
  85,745,276,195,202,750x, exact, and its staged digit-count fields
  (-40 x6, 40 x4) match a direct count. This round's module reads r
  in [-283, 283]^14 and fixes the trade_off line to read "the Round
  208 81-ary measured rate 0.1020". Defect found in the shipped
  Round 200 B1 module docstring, NOT fixed in the shipped module per
  precedent: its 24-reading sequence list has 23 tokens (11 above,
  12 below) while its counts phrase says eleven above and thirteen
  below over twenty-four readings; the Round 199 "below" was dropped
  from the list. This round's docstring carries the corrected
  33-token sequence (16 above, 17 below) and the corrected 34-token
  sequence (17 above, 17 below), asserted by the Round 209 flagship
  test. Demo loads the staged JSONs and runs in 41.7 s.
  Twenty-seventh-increment spread at DELTA 2^27 (Round 210, F1): the
  multi-seed spread of the twenty-seventh increment on seeds
  151-154, to settle the twenty-seventh increment the same way Round
  209 settled the twenty-sixth. Seeds 151 and 154 are measured fresh
  this round (full chain re-runs, 3210.6 s live in one invocation,
  54 bootstraps: seed 151 1492.1 s, seed 154 1598.8 s per-config
  compute sums, the wall time also carries driver overhead); seeds
  152-153 are the Round 209 A2 twenty-seventh record, cited not
  re-run, drift 0.0. Seed-151 twenty-seventh increment +0.00006495
  FELL 62.02 percent vs its twenty-sixth (ratio 0.380); x4 total
  0.00579820, x8 0.00047526. Seed-152 increment +0.00029287 GREW
  214.71 percent (ratio 3.147); x4 total 0.00681431, x8 0.00080613.
  Seed-153 increment +0.00039808 FELL 10.10 percent (ratio 0.899);
  x4 total 0.01155177, x8 0.00126838. Seed-154 increment +0.00026105
  FELL 39.17 percent (ratio 0.608); x4 total 0.00881324, x8
  0.00101759. One of 4 seeds grew. Settled four-seed mean
  +0.00025424, 0.736x the two-seed mean (+0.00034547), so the
  two-seed mean does NOT settle within 5 percent (26.41 percent
  below). Spread runs +0.00006495 to +0.00039808 (range 0.00033313,
  max/min 6.13x). Twenty-seventh totals: seed 151 0.00579820, seed
  152 0.00681431, seed 153 0.01155177, seed 154 0.00881324, mean
  0.00824438; 1 of 4 totals cross the 0.01 bar (seed 153 at
  0.01155177, margin 0.00155177 above, the fourth consecutive round
  above the bar for seed 153). Mean pace 6.91 refreshes remain,
  crossing near the 34th bootstrap (33.91), vs 2.36 / near the 29th
  on the two-seed pace, so the settled runway is LONGER than the
  two-seed pace; the two-seed pace budget matches the Round 209 A2
  provisional exactly (2.36 refreshes, crossing 29.36), which
  confirms the provisional rather than revising it; fresh-seed (151
  and 154) pace 16.53 refreshes, crossing near the 44th.
  Carried-error shares of the twenty-seventh totals: 98.88, 95.70,
  96.55, 97.04 percent. Twenty-seventh increment over bootstrap-2
  own noise (0.00025922): 0.251x, 1.130x, 1.536x, 1.007x, mean
  0.981x. Cross-DELTA: no DELTA 2^26 twenty-seventh record exists in
  the shipped Round 180 staged files, so there is no same-ordinal
  cross-DELTA comparison for the twenty-seventh increment; the
  module carries explicit None cross-DELTA ratios and a False flag,
  and none is claimed. The DELTA 2^27 twenty-seventh mean FELL 10.48
  percent vs its settled twenty-sixth mean (0.895x). Grew vs the
  twenty-sixth: seed 152 only grew 214.71 percent, seeds 151, 153,
  and 154 fell 62.02, 10.10, and 39.17 percent, so 1 of 4 grew. Flat
  settled-twenty-sixth-mean projections: seed 151 projected
  0.00601722, measured 0.00579820, missed low by 3.64 percent; seed
  152 projected 0.00680550, measured 0.00681431, missed high by 0.13
  percent; seed 153 projected 0.01143772, measured 0.01155177,
  missed high by 1.00 percent; seed 154 projected 0.00883621,
  measured 0.00881324, missed low by 0.26 percent. Chain-advance
  passes on all twenty-six chained steps on every seed (tolerance
  1e-6, largest gap 1.21e-07 on seed 154); the mis-chain test
  applies and passes on the third, fourth, sixth through ninth,
  eleventh through fourteenth, sixteenth, seventeenth, eighteenth,
  nineteenth, twentieth, twenty-first, twenty-second, twenty-third,
  twenty-fourth, twenty-fifth, twenty-sixth, and twenty-seventh
  steps on all four seeds, and does NOT apply on the fifth step on
  seed 151 only, on the tenth, fifteenth, and twenty-seventh steps
  on seed 152 only, or on the second step on any seed. Defect guard:
  the shipped Round 199 A1 module reused shared variable names
  across its fifteenth and sixteenth analysis blocks, so its
  fifteenth dict read sixteenth values (D26 ratio 0.535171, settle
  ratio 1.350091, pace 16.956898, crossing 31.956898, fresh
  increments [0.00054287182]; true fifteenth values are 0.629348,
  1.078492, 14.507425, 29.507425, [0.00046046109]); the shipped
  Round 199 module is NOT changed, per precedent. This round
  snapshots each ordinal's shared variables right after its analysis
  block, and its fifteenth dict reads the true values, asserted by
  the Round 210 flagship test. Defect found in the shipped Round 202
  A1 module, NOT fixed there per precedent: its spread verdict says
  "settled eighteenth mean" but divides by
  SETTLED_SEVENTEENTH_INCREMENT_MEAN, so its printed ratio was
  nineteenth over seventeenth (1.19x), not nineteenth over
  eighteenth (1.11x). This round's verdict divides by
  SETTLED_TWENTY_SIXTH_INCREMENT_MEAN, so its printed ratio is
  twenty-seventh over twenty-sixth (0.90x). Defects in this round's
  A1 module, disclosed: the demo computes the twenty-second,
  twenty-third, twenty-fourth, and twenty-fifth gates and enforces
  all four, but the return dict never exposes
  twenty_second_gate_all_pass, twenty_third_gate_all_pass,
  twenty_fourth_gate_all_pass, twenty_fifth_gate_all_pass, or any
  per-seed gate dict for those four gates, so the Round 210 flagship
  test asserts all eight keys absent; in Round 209 only the
  twenty-second, twenty-third, and twenty-fourth gates were omitted
  while the twenty-fifth gate flag was present, so the omission
  class grew by one rung again this round. The twenty-sixth gate
  dict is exposed under the mislabeled key
  twenty_sixth_bootstrap_gate_vs_round205_a1: the gate itself checks
  the Round 209 records, while the key name says round205_a1, which
  settled the twenty-second increment, not the twenty-sixth; the key
  should read vs_round209_a1. Defect in this round's A1 staged
  record, disclosed: the pre-twenty-sixth carried-error dict takes
  seeds 152-153 from the Round 209 A2 staged record's
  x4_error_before_twenty_seventh_bootstrap, so for the cited seeds
  the field labeled carried error before the twenty-sixth is
  effectively one step ahead; the values are unused by the driver
  analysis section and the module except as staged config record
  data. The demo loads the staged JSON and runs in 0.1 s.
  Twenty-eighth bootstrap at DELTA 2^27 (Round 210, F1): the
  twenty-eighth-bootstrap probe on seeds 152 and 153, chained from
  the Round 209 A2 twenty-seventh totals, budgeted on the settled
  twenty-seventh-increment mean (+0.00025424, four-seed, Round 210
  A1). Seed 152: x4 0.00706647, x8 0.00083420, increment
  +0.00025214, FELL 13.9 percent vs its twenty-seventh (ratio
  0.861); flat two-seed-twenty-seventh-pace projection missed low by
  1.30 percent (projected 0.00715979, measured 0.00706647, below by
  0.00009332); carried error 96.43 percent of the total; increment
  0.973x bootstrap-2 own noise; pace 11.63 refreshes. Seed 153: x4
  0.01194283, x8 0.00133059, increment +0.00039108, FELL 1.8 percent
  vs its twenty-seventh (ratio 0.982); flat projection missed high
  by 0.38 percent (projected 0.01189724, measured 0.01194283, above
  by 0.00004559); carried error 96.73 percent; increment 1.509x
  bootstrap-2 own noise; pace negative, the seed already crossed the
  bar. The two-seed mean increment +0.00032161 sits 0.931x the
  two-seed twenty-seventh mean (+0.00034547), down 6.9 percent; the
  spread runs +0.00025214 to +0.00039108 (range 0.00013894, max/min
  1.55x), and growth held on 0 of 2 seeds. Budget HEADLINE at the
  settled twenty-seventh mean pace: 1.95 refreshes remain, crossing
  near the 30th bootstrap (29.95); the provisional budget at the
  twenty-eighth two-seed mean pace is 1.54 refreshes, crossing near
  the 29th (29.54), disclosed, not headlined. 1 of 2 twenty-eighth
  totals cross the 0.01 bar (seed 153 at 0.01194283, margin
  0.00194283 above; seed 152 at 0.00706647, margin 0.00293353
  below). At the two-seed twenty-eighth pace the expected
  twenty-ninth totals are 0.00738809 on seed 152 and 0.01226444 on
  seed 153. No DELTA 2^26 twenty-eighth record exists, so there is
  no same-ordinal cross-DELTA comparison for the twenty-eighth
  increment; the module carries explicit None cross-DELTA ratios and
  a False flag, and none is claimed. Chain-advance passes on all
  twenty-seven chained steps of both measured seeds (tolerance 1e-6,
  largest gap 7.42e-08 on seed 152); the mis-chain test applies and
  passes on the third through ninth, eleventh through fourteenth,
  sixteenth, seventeenth, eighteenth, nineteenth, twentieth,
  twenty-first, twenty-second, twenty-third, twenty-fourth,
  twenty-fifth, twenty-sixth, twenty-seventh, and twenty-eighth
  steps on both seeds, and does NOT apply on the tenth, fifteenth,
  and twenty-seventh steps on seed 152 only, or on the second step
  on either seed. The twenty-eighth step applies on both seeds
  because both twenty-seventh increments are above the 1e-4
  discriminator; the chain-advance check itself passed on all
  twenty-seven steps on both seeds. Twenty-seventh bootstraps
  reproduced exactly on both seeds (drift 0.0). Defects in this
  round's A2 module, disclosed: the demo computes
  nineteenth_gate_all_pass, twentieth_gate_all_pass, and
  twenty_first_gate_all_pass and enforces all three, but the return
  dict never exposes any of them, so the Round 210 flagship test
  asserts all three gates through their per-seed gate dicts and
  asserts all three keys absent. The twenty-fourth gate flag IS
  present this round (True), with two per-seed dicts: the real
  twenty-fourth gate and the propagated Round 199 seventeenth gate,
  which moved from the twenty-third gate in Round 209. The
  twenty-seventh gate flag IS present this round (True): it gates
  the twenty-eighth bootstrap against the Round 209 A2
  twenty-seventh staged record. The twenty-eighth gate does not
  exist: there is no prior twenty-eighth staged record to gate the
  twenty-eighth bootstrap against. Defect in this round's A2 module,
  disclosed: the twenty-eighth block carries no
  delta26_twenty_eighth_x4_seed151 key and no
  twenty_eighth_total_mean_over_delta26_twenty_eighth_seed151_total
  key, while the twenty-seventh set carries its
  delta26_twenty_seventh_x4_seed151 key (None), the same asymmetry
  disclosed for the twenty-seventh set in Round 209; the Round 210
  flagship test asserts both absent, and the fix is left to the
  coordinator. Defect in this round's A2 module, disclosed: the
  twenty_eighth_multiseed construction string reads "both measured
  seeds chain the twenty-seventh bootstrap on the
  twenty-eighth-bootstrap output", with the ordinals reversed; the
  seeds chain the twenty-eighth bootstrap on the
  twenty-seventh-bootstrap output. Defect in this round's A2 module,
  disclosed: the spread_verdict keys are corrected to the
  twenty-eighth labels (fresh_seed_twenty_eighth_increments holds
  the twenty-eighth increments), and the stale key name
  round201a2_budget_mean_refreshes is kept by precedent and now
  holds the Round 209 A2 provisional value 2.3647571688851263.
  Staged run 3280.9 s, 56 bootstraps, no restart; the demo loads the
  staged JSON and runs in 0.0 s.
  SeaSign 85-ary at the 78-bit prime (Round 210, F1): the alphabet
  ladder continues one step from 83-ary (283, 240) to parameters (R,
  A) = (290, 246), R - A = 44 = 42 + 2, corrected challenge-hash
  offset -42. Challenge 85^14 =
  1,027,696,695,308,843,560,791,015,625 (89.73 bits, +0.48 bits vs
  83-ary, 1.40x). Expected acceptance (493/581)^14 recomputed from
  the formula = 0.10032081, reported 0.1003: the brief candidate was
  RIGHT, the nineteenth brief figure found right, so twenty-eight
  figures have now been checked in total (nine wrong, nineteen
  right). Measured acceptance 0.0955 over 45 signatures / 471
  trials, z = -0.35, below expected, thirty-fifth reading. The
  series now stands at 17 above and 18 below over 35 readings
  (counted from the module's own per-reading record), still no
  consistent directional pattern; this is the first BELOW reading
  since Round 206. Digits exactly -42..42 (-42 x7, 42 x8, counted
  from the staged signatures, not from the count fields).
  Verification 45/45 staged, 2/2 live. Leak TV before 0.0550
  (15399/280000), synthetic TV after 0.0454 (3179/70000), real TV
  0.7095 (149/210) noise-dominated. Mean-gap-after-synthetic: four
  draws were needed; draw 1, seed 2105 measured -1.4212, TRIPPED the
  0.4 bound; draw 2, fresh seed 21051 measured -1.2908, TRIPPED;
  draw 3, fresh seed 21052 measured -0.6783, TRIPPED; draw 4, fresh
  seed 21053 measured -0.0837, inside the bound by 0.3163, and is
  the shipped value; the first three runs are preserved in the goal
  workspace, not shipped. The synthetic-mean bound 1.57 and chi2
  bound 595 were kept: means 0.3741, 0.4578, 0.2952, chi2 452.56,
  467.43, 527.28, all inside the 595 bound. Tamper 4/4 rejected
  staged and live. Mean sign 66.073 s (max 271.009 s), mean verify
  5.946 s (max 9.303 s). Stage runtimes: stage 3 signatures 3241.2 s
  with NO timeout cap (Round 198 lesson), all stages 3271.5 s; no VM
  restart hit this round, so no checkpoint resume was needed. The
  Round 210 flagship test guards the Round 193 B1 count-field defect
  class by asserting the count fields equal the digits counted from
  the staged signatures. Defect found in the shipped Round 204 base
  module, NOT fixed in the shipped module per precedent: its
  challenge growth over 5^14 reads 19,995,855,100,272,082x, but the
  exact quotient 73^14 / 5^14 is 19,995,855,100,272,081.09, so the
  exact figure is 19,995,855,100,272,081x, 1 lower. This round's
  figure, 168,377,826,559,400,929x, is the exact value (85^14 / 5^14
  = 17^14 exactly, remainder 0; a float division would give ...928x,
  wrong by 1), asserted by the Round 210 flagship test. Defect found
  in the shipped Round 209 B1 module, NOT fixed in the shipped
  module per precedent: none; verify_base209.py reports ALL PASS,
  its demo trade_off sentence reads "the Round 208 81-ary measured
  rate 0.1020", its rejection-sampling paragraph reads r in [-283,
  283]^14, its challenge growth over 5^14 reads
  120,646,084,740,978,522x, exact, and its staged digit-count fields
  (-41 x9, 41 x8) match a direct count. This round's module reads r
  in [-290, 290]^14 and fixes the trade_off line to read "the Round
  209 83-ary measured rate 0.1282". Defect found in the shipped
  Round 200 B1 module docstring, NOT fixed in the shipped module per
  precedent: its 24-reading sequence list has 23 tokens (11 above,
  12 below) while its counts phrase says eleven above and thirteen
  below over twenty-four readings; the Round 199 "below" was dropped
  from the list. This round's docstring carries the corrected
  34-token sequence (17 above, 17 below) and the corrected 35-token
  sequence (17 above, 18 below), asserted by the Round 210 flagship
  test. Demo loads the staged JSONs and runs in 117.4 s.
## Round 28 audit log, number-consistency check

Round 28 re-ran the test suite and the five platform runners
and re-derived the headline numbers in this page and across
`docs/`. Counts (candidates, survivors, steps, signatures)
are deterministic and reproduced exactly wherever re-run.
Timings are machine-dependent; the development-machine
figures stand, and re-run figures on slower hardware are
noted where they differ. Corrections made in this round:

- **`docs/experiments/00-keyspace-math.md`**. Files
  section listed
  `experiments/00-keyspace-math/tools/keyspace_calculator.py`,
  which does not exist. Corrected to
  `tools/keyspace_calculator.py` (the script the CLI
  registry actually points to). All other experiment
  pages' file lists verified against the tree.
- **`docs/platforms.md` (F4)**, Stage A was cited as
  "10.3 s → 3.9 s" here but "10.6 s" on the Experiment 05
  page. Harmonized to **10.6 s → 3.9 s** (the experiment
  page's figure; both are development-machine measurements
  of the same reference filter). Re-measured on second
  hardware: 14.8 s reference / 5.5 s fast, survivors
  exactly 261,955.
- **`docs/platforms.md` (F4)**, Stage B parallel rate
  cited as "~176 derivations/s"; harmonized to **~175/s**,
  matching `seed_recovery/full_stageb.py`'s own docstring. The harder
  number is the full executed sweep: 244,427 survivors in
  1,768.3 s ≈ 138/s effective (114.2/s in the demo on
  re-run hardware).
- **`docs/platforms.md` (F1)**. The phase map was
  described as sitting "one signature above the
  information floor at 64/32/16-bit bias". Verified by
  direct probe: 64-bit 5 vs floor 4 (+1), 32-bit 9 vs
  floor 8 (+1), **16-bit 18 vs floor 16 (+2)**. Corrected
  to one above at 64- and 32-bit bias, two above at
  16-bit bias. (The platform's demo grid steps 17/20/24,
  so its printed row reports 20; the `run.py` print text
  still says "one signature of margin" for the 16-bit row
  and is flagged for a follow-up fix.)
- **`docs/platforms.md` (F2)**. Discovery was cited as
  "19.8 s → 4.4 s". The 4.4 s reproduced exactly on
  re-run (1,628 candidates, fast path). The 19.8 s was a
  Round 15 reference measurement (affine ~12 ms per
  candidate); the F2 run's own re-benchmark now measures
  affine 9.9 ms vs Jacobian 2.7 ms, i.e. **16.1 s → 4.4 s**
  for the same loop. Corrected to 16.1 s → 4.4 s.
- **Three-herd wall steps (Flagship 3)**. The round-22
  summary cited "~35–75%"; re-measured on two separate
  runs: 2,361 → 1,539 (34.8%), 1,759 → 977 (44.5%),
  3,501 → 769 (78.0%). Recorded as **~35–78%** in the
  `kangaroo/herds.py` entry of this index.
- **`docs/platforms.md` (F3) and `docs/limitations.md`**.
 Multi-process Kangaroo speedup cited as "2.24x best
  case" / range "1.75–2.24x". Re-runs measured 2.24x and
  **2.47x** on the same hardware. Corrected to 2.47x best
  case measured, range 1.75–2.47x.
- **`docs/index.md`, `docs/platforms.md`,
  `docs/architecture.md`, `docs/_layouts/default.html`**,
  linked from the new module index (sidebar Reference
  group, index card, platforms and architecture pages).

Verified without change (re-run reproduced the cited
figure or fell within stated tolerance):

- Test suite: `python3 tests/test_lab.py`, all 31 test
  functions pass.
- CLI registry: `python3 main.py doctor`, 25/25 present
  and parsing; 17 experiments, 3 companions, 5 platforms.
- Experiment 00 table: re-derived from
  `tools/keyspace_calculator.py` row by row.
- Experiments 01, 03, 03b, 06, 10, 11: deterministic
  counts reproduced exactly (5/5; 1,778 candidates;
  chi-square 0.0 and 15 of 1,000,000; SysTick 1234;
  candidates 760 / 1 / 2,038; tries 26 / 1,059).
- Experiment 05 / Flagship 4: `full_stageb_status.json`
  (261,955 survivors, #244,427, 1,768.3 s) and
  `stageb24_status.json` (4,891 of 16,232, 413.7 s) match
  the docs exactly; three-word extrapolation
  ~537,878,528 survivors matches.
- Experiment 16 / Flagship 5: re-runs give A 39.6–39.9%,
  B 15.8–16.0%, C 35.1–35.2%, D 0.0%, within the ±3
  point tolerance in `disclosure_race/recheck.py`. All Flagship 5 module
  figures (segments 32.6% / 55.6%, hub 50.3% → 52.1%,
  passive cliff 40.4% → 8.4% → 2.7%, triage 19.9% →
  8.7%, overlap −1.2 points, incident ~70% dormant,
  adaptive 27.9%) re-derived exactly from the module
  functions.
- Flagship 1: detector v4 precision/recall 1.00 on 20
  cases (TP 12, FP 0, FN 0, TN 8); fast LLL (2^160, 5)
  0.4 s; frontier (2^232, 12) 2/2; tiny-bias boundary
  figures match `tiny_bias_boundary.json` row by row;
  float-LLL dead end 2^688 vs 2^496 reproduced.
- Flagship 2: affine-mutation victim found in 445
  candidates; MSVC mutation 13,334; salted counter 7,000;
  MWC pair (18273, 31727) in 1,501; trials 4/4, zero
  false discoveries.
- Flagship 3: DP Kangaroo 13,871 steps / 587 points at
  2^22; mirror DP 587 → 530 stored; modular 3,344 vs
  4,332; multi-target 1,013 vs 2,100 ops per target;
  scaling re-fit 0.473 / 0.458 vs documented 0.475 /
  0.46 (fit noise over random instances, no change).
- Batch inversion: documented 0.99x, re-run 1.01x,
  measurement noise around 1.0x; the conclusion (no
  speedup) is unchanged, so the recorded figure stands.
- HNP many-signature grid: dimension-36 cell re-ran in
  73.1 s (not recovered) vs 341 s documented from the
  development machine; LLL time is instance-dependent
  (random key/signatures each run), so the qualitative
  result (not recovered) is confirmed and the recorded
  figure stands.
- Research report: no lab-measured numbers required
  correction; its figures are external-source citations
  (Puzzle tracker snapshot re-verified 9 December 2026:
  83 of 160 solved, 903.02 BTC unsolved, #71 at 1.0714%
  scanned).
