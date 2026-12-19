# Flagship 1, Lattice & Signature Forensics

Run: `python3 -m platforms.signature_forensics.run` or
`python3 main.py run F1`.

Modules:

- `phase_map.py`, the HNP phase map: the measured
  recovery boundary sits one signature above the
  information floor at 64/32/16-bit bias
- `round_026/hnp_many.py`, the many-signature scaling grid,
  measured: dimension 12 recovers in ~16 s; dimension 36
  runs 341 s and does not recover - the exact-arithmetic
  wall, located
- `round_025/bkz_wide.py`, the progressive ladder widened to beta
  16, measured at the (2^240, 17) frontier: rescued 1/4
  plain-LLL failures at ~57 s per attempt; past beta 12
  block size is not the binding constraint here
- `tiny_bias.py` + `tiny_bias_boundary.json`, Round 25
  tiny-bias HNP dive (Breitner-Heninger regime): 8-bit bias
  recovers at 44 signatures (352 leaked bits, dimension 46,
  ~40 s) and fails at 40; 4-bit bias fails at 68/76/84,
  2-bit fails at 136 (653 s), 1-bit times out at 272
  (dimension 274, 25-minute time box). The working reducer
  is a fixed-precision Decimal LLL (300 digits, stdlib
  only), ~6x the exact LLL on the control with identical
  shortest vectors; the plain double-precision float LLL is
  a measured dead end (shortest vector 2^688 vs 2^496)
- `round_024/schnorr.py`, the detector's second scheme: Schnorr
  sign/verify and nonce-reuse recovery (one modular
  inverse; the failure is scheme-independent)
- Flake hunt (Round 23): 36 executions across the 11 most
  probabilistic suite tests, zero failures locally, the
  two CI 3.12 first-run failures remain unreproduced;
  `tools/flake_hunt.py` keeps the hunt reproducible, and
  the single-draw ladder tests now assert the modules'
  stated high-probability claim with bounded retries
- Detector v4 (Round 22): the unknown-bound ladder is a
  detector stage; cases at unannounced bounds (2^200 demo)
  are flagged CRITICAL with a verified key
- `round_021/unknown_bound.py`, recovery when the bias bound is not
  given: a 16-bit ladder settles on the first rung above the
  truth (2^208 for a true 2^200, ~15 s at 9 signatures)
- Detector v3 (Round 20): the corpus gains a `leaked-msb`
  kind and the detector screens known-MSB cases through the
  shifted HNP lattice with the fast LLL; precision/recall
  remain 1.00 on the enlarged corpus
- `corpus.py`, synthetic ECDSA signature corpus with ground
  truth: nonce reuse, high-S only, small-nonce (HNP class), clean
- `detector.py`, evidence-based analysis (v2): reuse algebra
  plus an HNP screening stage on the fast LLL; CRITICAL is issued
  only with a recovered, verified key
- `evaluator.py`, precision/recall of CRITICAL findings against
  the corpus labels
- `hnp.py`, the Experiment 13 LLL attack as a callable stage
  with a caller-chosen nonce bound
- `round_019/bkz_progressive.py`, progressive ladder: cheap rungs
  first, BKZ widening 8 -> 10 -> 12 with rescue after each
- `round_018/bkz.py`. BKZ with projected-block enumeration (beta <= 8,
  substitution lemma, exact verification); composed with the
  combo rescue it recovers most sampled (2^240, 17) instances
- `round_017/multistart.py`, multi-start LLL with randomized unimodular
  preconditioning; rescues some frontier failures at full
  price per draw
- `round_016/frontier.py`, the HNP feasibility frontier: success rates
  by (bound, signatures) with a small-combination rescue;
  BKZ-with-enumeration scoped as future work
- `round_014/fastlattice.py`, incremental exact LLL (Cohen 2.6.3);
  ~33x faster than the naive version at (2^160, 5) and unlocks
  bounds up to 2^240 with enough signatures
- `round_013/leak.py`, partial-nonce-leakage variant: full-size nonces
  with leaked top bits are shifted into the same HNP form
- `curve.py`. HNP success curve across (nonce bound, signature
  count) configurations; dimension dominates exact-LLL cost
- `run.py`, corpus evaluation, an HNP recovery, and the curve

Unifies Experiments 02, 09, and 13.

Round 29 (outside the premise): `bkz_fpylll.py` binds the production fpylll reducer - ~50x faster than the lab's Decimal LLL on the 8-bit control, while 4-bit bias at dimension 86+ exposes the lab's embedding, not the reducer, as the binding constraint.

Round 30: `round_030/centered.py` adds the centered HNP embedding (nonces shifted by B/2; one free bit of target-vs-heuristic gap). The 8-bit control recovers under the lab's own Decimal LLL; at 4-bit bias the frontier holds against BKZ-30 even centered - see docs/platforms.md for the measurements.

Round 31: `sieving.py` binds G6K (sieving-class reduction). Dimension 72 tours finish ~15x faster than BKZ-40 and still do not recover; dimension 86 crashes numerically under every pre-reduction tried. The same round's other lever lands instead: fpylll BKZ-40 on the centered embedding recovers the 4-bit/84 instance (4,934.5 s) that every earlier reducer failed - see sieving.py for the full record.

Round 33 (quick wins): `round_033/bip340.py` implements BIP340 Schnorr to the specification (tagged hashes, even-Y, x-only keys), byte-exact against the official test vectors, with the nonce-reuse extraction shown against real BIP340 signatures. `round_033/bip32_leak.py` demonstrates the BIP32 non-hardened leak: a parent xpub plus one child private key recovers the parent key, climbing two levels in the demo. The phase map gains its 8-bit row (measured minimum 42 signatures against a floor of 32), and the platform's stale margin wording and embedding notes are corrected.

Round 35: `musig2.py` implements MuSig2 (BIP327) to the specification - key aggregation, nonce generation, partial signing, aggregation - byte-exact against the official vectors, and measures the two-nonce reuse defense: two replayed sessions extract nothing (underdetermined), a third surrenders the key. `round_035/polynonce.py` recovers keys from polynomial-nonce ECDSA signers (arithmetic progression: 3 signatures; quadratic: 4) with public-key-verified screening.

Round 36: `round_036/schnorr_bias.py` recovers keys from BIP340 signatures with 128-bit nonces through the ECDSA HNP lattice (4 signatures); detector v5 adds polynonce screening and MuSig2 session analysis (corpus precision/recall still 1.0); `round_036/quantum.py` models Shor resource requirements and the exposed-key set.
