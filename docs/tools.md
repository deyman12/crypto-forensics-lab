---
layout: default
title: Production Tools Catalog
---

# Production Tools Catalog

The lab's experiments graduate into standalone production tools:
62 small, offline, standard-library-only Python packages, each
with its own repository, tests, CI, and release. Nothing here
touches the network, and every tool that handles secrets reads
them with hidden input and never stores them.

Install any of them the same way:

```bash
pip install git+https://github.com/deyman12/<tool>.git
```

## Wallet recovery and backup

- **[Seed Rescue](https://github.com/deyman12/seed-rescue)** v1.2.0.
  Recover your own BIP39 mnemonic with one or two missing
  words, a forgotten passphrase, or typos. 12/18/24 words,
  resumable search, feasibility estimates.
- **[SeedSplit](https://github.com/deyman12/seedsplit)** v1.0.0.
  Split a seed phrase into SLIP39 shares and recombine them,
  with groups and passphrase support.
- **[SeedForge](https://github.com/deyman12/seedforge)** v1.0.0.
  BIP85 deterministic child entropy: derive mnemonics, WIF
  keys, xprvs, hex, and passwords from one master seed.
- **[WIF Rescue](https://github.com/deyman12/wif-rescue)** v1.0.0.
  Recover your own private key from a damaged WIF string with
  missing characters, with measured feasibility limits.
- **[Electrum Seed](https://github.com/deyman12/electrum-seed)** v1.0.0.
  Generate and validate Electrum seed phrases (legacy and
  SegWit versions) and derive the first address. BIP39
  phrases are correctly rejected.
- **[Shamir Secret](https://github.com/deyman12/shamir-secret)** v1.0.0.
  Split any secret into k-of-n Shamir shares over GF(256);
  a checksum makes wrong share sets fail loudly.
- **[Keystore Tool](https://github.com/deyman12/keystore-tool)** v1.0.0.
  Decrypt, create, and inspect Ethereum Web3 Secret Storage
  keystore files. AES-128-CTR and Keccak-256 from spec.
- **[Brainwallet Auditor](https://github.com/deyman12/brainwallet-auditor)** v1.0.0.
  See what your own brainwallet passphrase derives and how
  grindable it is, so you can move funds off it.

- **[Kangaroo Solver](https://github.com/deyman12/kangaroo-solver)** v1.0.0.
  Pollard kangaroo and BSGS discrete-log solver for a known
  interval, for recovering your own key with a known range.
- **[HNP Lattice](https://github.com/deyman12/hnp-lattice)** v1.0.1.
  Hidden Number Problem lattice attack: recover your own key
  from signatures with biased nonces, with an exact Fraction
  LLL.

## Addresses and derivation

- **[ChainKeys](https://github.com/deyman12/chainkeys)** v1.0.0.
  First address on Bitcoin, Ethereum, Litecoin, Tron,
  Solana, XRP, and Cosmos from one mnemonic, for auditing
  your own wallet.
- **[Xpub Toolkit](https://github.com/deyman12/xpub-toolkit)** v1.0.0.
  Watch-only address derivation from extended public keys,
  plus xpub/ypub/zpub conversion. Private keys refused.
- **[Descriptor Toolkit](https://github.com/deyman12/descriptor-toolkit)** v1.0.0.
  BIP380 descriptor checksums and a multisig descriptor
  builder for wsh, sh-wsh, and Taproot.
- **[Solana Wallet](https://github.com/deyman12/solana-wallet)** v1.0.0.
  Keypair generation, every address a mnemonic restores to
  across wallet conventions, and PDA derivation.
- **[Monero Address](https://github.com/deyman12/monero-address)** v1.0.0.
  Derive a Monero address and subaddresses from a spend
  secret; parse and validate addresses.
- **[Vanity Address](https://github.com/deyman12/vanity-address)** v1.0.0.
  Bitcoin legacy addresses with a chosen prefix. Expected
  tries computed exactly; impossible prefixes rejected.
- **[OnionGen](https://github.com/deyman12/oniongen)** v1.0.0.
  Tor v3 onion addresses with optional vanity prefix.

- **[Burn Address](https://github.com/deyman12/burn-address)** v1.0.0.
  Construct provably unspendable burn addresses with proof
  of unspendability, plus a list of known burn addresses.

## Signing and transactions

- **[BTC Tx Signer](https://github.com/deyman12/btc-tx-signer)** v1.0.0.
  Build and sign a P2WPKH transaction offline from a JSON
  spec of UTXOs and outputs. Broadcast-ready hex out.
- **[ETH Tx Signer](https://github.com/deyman12/eth-tx-signer)** v1.0.0.
  Sign Ethereum transactions offline: EIP-1559 and legacy
  EIP-155.
- **[Sign Message](https://github.com/deyman12/sign-message)** v1.0.0.
  Sign and verify Bitcoin messages with BIP322 for P2WPKH
  addresses.
- **[PSBT Inspector](https://github.com/deyman12/psbt-inspector)** v1.0.0.
  Look before you sign: inputs, amounts, script types,
  partial signature counts, outputs, and fee.
- **[HTLC Builder](https://github.com/deyman12/htlc-builder)** v1.0.0.
  Hash-time-locked contract scripts and P2WSH addresses for
  atomic swaps, with claim/refund witness layouts.
- **[Taproot Tree](https://github.com/deyman12/taproot-tree)** v1.0.0.
  TapLeaf hashes, sorted TapBranch merkle root, and
  inclusion proofs with BIP341 tagged hashing.
- **[Miniscript Policy](https://github.com/deyman12/miniscript-policy)** v1.0.0.
  Compile spending policies to script fragments and
  enumerate every satisfaction path.

## Inspection and privacy

- **[SigAudit](https://github.com/deyman12/sigaudit)** v1.0.0.
  Audit signatures for nonce reuse and related failures.
  CRITICAL only when a key is actually recovered and
  verified.
- **[Silent Pay](https://github.com/deyman12/silent-pay)** v1.0.0.
  BIP352 silent payments: address, decode, send, and scan,
  offline with user-supplied transaction data.
- **[Bolt11 Inspector](https://github.com/deyman12/bolt11-inspector)** v1.0.0.
  Decode a Lightning invoice before paying: amount,
  description, expiry, payment hash, expired flag.
- **[CoinJoin Analyzer](https://github.com/deyman12/coinjoin-analyzer)** v1.0.0.
  Equal-output anonymity sets, guessing probability, and
  subset-sum fingerprints from transaction amounts.

## Encryption and data

- **[SealBox](https://github.com/deyman12/sealbox)** v1.0.0.
  Encrypt files to a public key (X25519) or passphrase
  (scrypt), ChaCha20-Poly1305 authenticated encryption.
- **[TimeCapsule](https://github.com/deyman12/timecapsule)** v1.0.0.
  Encrypt a message to the future with an RSW timelock
  puzzle. No trusted party.
- **[Merkle Tree](https://github.com/deyman12/merkle-tree)** v1.0.0.
  Merkle root, inclusion proofs, and verification; single
  or double SHA256.

- **[CKKS Bootstrap Bench](https://github.com/deyman12/ckks-bootstrap-bench)** v1.0.0.
  Measure CKKS bootstrap noise growth on the lab's
  pure-Python toy engine, with the settled DELTA 2^27
  ladder as reference. Not OpenFHE or SEAL.


## Wallet operations

- **[Address Validator](https://github.com/deyman12/address-validator)** v1.0.0.
  Validate and classify addresses across chains, with
  checksum verification wherever the format carries one.
- **[Tx Decoder](https://github.com/deyman12/tx-decoder)** v1.0.0.
  Decode a raw Bitcoin transaction into readable JSON.
- **[Descriptor Addresses](https://github.com/deyman12/descriptor-addresses)** v1.0.0.
  Derive watch-only addresses from pkh/wpkh/sh(wpkh)/tr
  descriptors.
- **[Multisig Address](https://github.com/deyman12/multisig-address)** v1.0.0,
  m-of-n multisig script plus P2SH and P2WSH addresses.
- **[Coin Selection](https://github.com/deyman12/coin-selection)** v1.0.0.
  Fee-aware UTXO selection, changeless exact match first.
- **[Diceware Generator](https://github.com/deyman12/diceware-generator)** v1.0.0.
  Passphrases with exact entropy accounting, 11 bits
  per word.

## Threshold and advanced signing

- **[MuSig2 Coordinator](https://github.com/deyman12/musig2-coordinator)** v1.0.0.
  BIP327 key aggregation and n-of-n signing sessions.
- **[FROST Dealer](https://github.com/deyman12/frost-dealer)** v1.0.0,
  k-of-n threshold Schnorr with Feldman share checks.
- **[Adaptor Swap](https://github.com/deyman12/adaptor-swap)** v1.0.0.
  Adaptor pre-sign, complete, and extract for atomic
  swaps.
- **[DLC Oracle](https://github.com/deyman12/dlc-oracle)** v1.0.0.
  Oracle announcement and attestation for discreet log
  contracts.
- **[VRF Tool](https://github.com/deyman12/vrf-tool)** v1.0.0.
  Verifiable random function prove and verify.
- **[Pedersen Commit](https://github.com/deyman12/pedersen-commit)** v1.0.0.
  Homomorphic commitments with opening proofs.

- **[SeaSign](https://github.com/deyman12/seasign)** v1.0.0.
  SeaSign isogeny signatures in pure Python: keygen, sign,
  and verify at the 78-bit prime with the 65-ary challenge.
- **[CSIDH Tool](https://github.com/deyman12/csidh-tool)** v1.0.0.
  CSIDH key exchange in pure Python at the 62-bit and
  78-bit primes: keygen, shared-secret derivation, and an
  Alice/Bob demo.

## Other chains

- **[Cardano Address](https://github.com/deyman12/cardano-address)** v1.0.0.
  Shelley base, enterprise, and reward addresses.
- **[XRP Toolkit](https://github.com/deyman12/xrp-toolkit)** v1.0.0.
  Classic addresses and family seeds.
- **[Cosmos Toolkit](https://github.com/deyman12/cosmos-toolkit)** v1.0.0.
  Account addresses across Cosmos chain prefixes.
- **[Tron Toolkit](https://github.com/deyman12/tron-toolkit)** v1.0.0.
  Tron address derivation and validation.
- **[Zcash Transparent](https://github.com/deyman12/zcash-transparent)** v1.0.0.
  Transparent addresses and the Sapling key hierarchy.
- **[Lightning Keys](https://github.com/deyman12/lightning-keys)** v1.0.0.
  BOLT3 commitment and revocation key derivation.

## Forensics and utilities

- **[Entropy Auditor](https://github.com/deyman12/entropy-auditor)** v1.0.0.
  Monobit, chi-square, runs, and entropy statistics for
  RNG samples.
- **[Nonce Bias Detector](https://github.com/deyman12/nonce-bias-detector)** v1.0.0.
  Screen signature sets for nonce reuse and bias.
- **[Puzzle Calculator](https://github.com/deyman12/puzzle-calculator)** v1.0.0.
  Bitcoin Puzzle interval sizes, scan times, economics.
- **[Hash Toolkit](https://github.com/deyman12/hash-toolkit)** v1.0.0.
  SHA-2, SHA-3, Keccak-256, Blake2, Hash160.
- **[Base Converter](https://github.com/deyman12/base-converter)** v1.0.0.
  Hex, base64, base58check, and bech32 conversion with
  checksum verification.
- **[TOTP Tool](https://github.com/deyman12/totp-tool)** v1.0.0.
  RFC 6238 two-factor codes: generate, verify, provision.

- **[Randstorm Auditor](https://github.com/deyman12/randstorm-auditor)** v1.0.0.
  Audit your own keys, entropy, and seeds for
  Randstorm-vulnerable RNG: MWC1616 windows, CryptoJS
  WordArray.random, and Yasmarang timer windows.
- **[Wallet Dat Auditor](https://github.com/deyman12/wallet-dat-auditor)** v1.0.0.
  Scan your own wallet.dat for the known mass-produced
  fake-file marker and Berkeley DB sanity.
- **[Coldcard Entropy Auditor](https://github.com/deyman12/coldcard-entropy-auditor)** v1.0.0.
  Audit your own seed against the vulnerable Coldcard
  firmware entropy model (Yasmarang software PRNG,
  firmware 29 Mar 2021 to 30 Jul 2026).

## Desktop GUI

- **[Crypto Tools GUI](https://github.com/deyman12/crypto-tools-gui)**.
  All 62 tools in one offline desktop window: searchable
  sidebar by category, masked secret fields, and the same
  commands the CLIs run.

## How these relate to the lab

Every tool above started as a lab experiment and was
extracted, hardened, and packaged on its own: real CLI,
known-answer tests, honest limits in the README, and a
release only after CI passes on the exact head. The lab
keeps the research; these are the parts you can install.
