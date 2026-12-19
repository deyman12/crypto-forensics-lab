# Flagship 4, Own-Wallet Recovery Workbench

Run: `python3 -m platforms.recovery_workbench.run` or
`python3 main.py run F4`.

Modules:

- `seed_recovery/estimator.py`, exact candidate and checksum-survivor counts
  for 1–3 missing BIP39 words, with an honest feasibility verdict
  before any search starts
- `seed_recovery/mnemonic.py`, checksum filtering and address-verified
  recovery of one missing word
- `crypto/audit.py`, the operator's own signatures checked with the
  Flagship 1 evidence-based detector
- `bitcoin/taptree.py`. Taproot script path: two-leaf taptree,
  tweaked output key, and control-block verification
- `segwit.py`. BIP84 (Bech32) and BIP86 Taproot (Bech32m)
  address templates, verified against public BIP test vectors
- `seed_recovery/stageb24.py`, two-word multi-format Stage B over
  the 24-word survivor set (quick two-leaf mode ~60 ms
  per survivor; full 24-leaf mode ~460 ms). Full
  quick-mode run COMPLETED: pair recovered at survivor
  4,891 of 16,232 in 413.7 s against a BIP84 target
- `seed_recovery/words24.py`, 24-word mnemonics: one-word recovery
  plus a measured Stage A - 16,232 two-word survivors
  (vs 261,955 at 12 words); the longer phrase is cheaper
  to recover
- `seed_recovery/unknown_position.py`, one mis-transcribed word at an
  unknown position: recovered after 1,046 derivations
  (~12x the known-position cost)
- `seed_recovery/passphrase.py`. BIP39 passphrase (25th word) recovery
  against a candidate list and a known owner address
- Batched leaf derivation in `seed_recovery/fastsegwit.py`
  (`derive_all_leaves_batched`): one inversion for all 24
  leaf pubs, outputs identical, ~15% per phrase, the
  multiplications dominate, as batch inversion taught in
  Round 16
- `seed_recovery/fastsegwit.py`. Jacobian CKD for BIP84/BIP86, byte-exact
  vs the reference and the BIP vectors; prefix-shared leaf
  derivation buys only ~15% in bulk (per-leaf floor)
- `seed_recovery/multipath2.py`, multi-format recovery: BIP44 + BIP84
  (SegWit) + BIP86 (Taproot) paths per survivor
- `seed_recovery/multipath.py`, recovery across all 12 BIP44 paths;
  finds funds planted at non-canonical paths
- `seed_recovery/full_stageb.py`, the complete two-word Stage B executed
  as a monitored background job over all ~262k survivors
- `seed_recovery/stageb_parallel.py`, multi-process Stage B derivations
  with measured throughput vs. the sequential loop
- `seed_recovery/three_word.py`, three-missing-word framework: measured
  slices, honest extrapolation, and the no-pruning fact
- `seed_recovery/stagea.py`, fast Stage A checksum filter over the entropy
  integer (survivor set identical to the reference filter)
- `fastderive.py`, fast BIP44 derivation (seed cache +
  Jacobian CKD) for search loops; addresses identical to the
  reference implementation
- `seed_recovery/two_word.py`, the two-word pipeline as a module: exact
  Stage A enumeration plus a measured Stage B sample
- `seed_recovery/paths.py`, derivation-path map (account/change/index) for a
  lab phrase, so recovery searches can be aimed at the right path
- `run.py`, feasibility table plus a one-word recovery demo on
  a lab wallet

Scope: the operator's own wallets only (see ETHICS.md).
Unifies Experiments 05, 02, and 09.

Round 29 (outside the premise): `seed_recovery/fastc.py` wraps the compiled `labcore/fastc.c` pipeline (PBKDF2 + CKD + pubkey in one C call) - ~2.2x the pure-Python derivation rate, byte-identical addresses; PBKDF2 is the floor in both.

Round 34 (new topics): three wallet standards implemented to their specifications and verified against their official test vectors. `seed_recovery/bip85.py` derives child secrets from one master key through the HMAC one-way step (spec vectors reproduced, including the 12/18/24-word child mnemonics). `bitcoin/silent_payments.py` implements BIP352 end to end - address encode/decode, sending, and receiver scanning with labels - reproducing all 31 official sending cases and all 32 receiving cases, including NUMS-point skips, malleated P2PKH extraction, and the K_max group limit. `seed_recovery/slip39.py` implements SLIP39 two-level Shamir sharing (GF(256) interpolation, Feistel-encrypted master secret, RS1024 checksums) and passes all 45 official test vectors.

Round 35: `seed_recovery/wif_recovery.py` recovers partially-unknown WIF strings by enumeration with checksum pruning and address verification (~420k candidates/s measured), and quantifies the feasibility cliff - 6 unknown characters about a day on one core, 8 about a decade, 12+ fiction.

Round 36: `seed_recovery/electrum.py` demonstrates the Electrum version-prefix system and same-phrase-different-wallet trap; `bitcoin/multisig.py` shows 2-of-3 P2WSH recovery semantics and why descriptor loss is fatal.
