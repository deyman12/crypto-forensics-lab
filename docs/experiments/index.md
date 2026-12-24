---
layout: default
title: Experiments Index
---

# Experiments Index

Seventeen numbered experiments (plus three companions) build
the lab's argument one measured step at a time. Each page
follows the same structure: purpose, mechanism, how to run
it, the measured results, what it proves, and its limits.

## The 200 rounds

The seventeen experiments above are the lab's fixed topic
pages. The 200 research rounds that followed them are indexed
separately: the [Module index](../modules.md) lists all 661
modules across Rounds 13-200, and [Platforms](../platforms.md)
documents the per-round results.

## Foundations

| # | Experiment | One-line claim | Runtime |
|---|---|---|---|
| 00 | [Keyspace math](00-keyspace-math.md) | A uniform 256-bit key is unguessable at any plausible rate | instant |
| 01 | [Weak-wallet simulator](01-weak-wallet-simulator.md) | Wallets from collapsed spaces fall in seconds | ~3 s |
| 02 | [Nonce-reuse auditor](02-nonce-reuse.md) | One reused ECDSA nonce hands over the private key | instant |
| 03 | [Randstorm mini](03-randstorm-mini.md) | A timestamp-seeded MWC1616 wallet is replayable | ~18 s |
| 04 | [Interval ECDLP](04-interval-ecdlp.md) | Known-range keys fall to square-root algorithms | ~1 s |

## Recovery and generation failures

| # | Experiment | One-line claim | Runtime |
|---|---|---|---|
| 05 | [Mnemonic recovery](05-mnemonic-recovery.md) | One missing BIP39 word is recoverable by its owner | ~4 s |
| 06 | [Deterministic seed fallback](06-deterministic-seed-fallback.md) | A software-PRNG fallback makes every device identical | ~45 s |
| 10 | [Brain drain](10-brain-drain.md) | Human-chosen passphrases fall in dictionary order | ~30 s |
| 11 | [Vanity cost](11-vanity-cost.md) | Vanity prefixes cost ×58 per character | ~20 s |
| 12 | [Burn address](12-burn-address.md) | Provably unspendable addresses are constructible | instant |

## Search and seizure dynamics

| # | Experiment | One-line claim | Runtime |
|---|---|---|---|
| 07 | [Kangaroo benchmark](07-kangaroo-benchmark.md) | Square-root scaling, measured against brute force | ~3 s |
| 08 | [Mempool sweeper sim](08-mempool-sweeper.md) | A public claim transaction can be front-run in one block window | ~1 s |
| 09 | [Scanner audit](09-scanner-audit.md) | Evidence-based auditing flags reuse, ignores high-S | instant |
| 13 | [HNP lattice](13-hnp-lattice.md) | Biased nonces across signatures leak the key via LLL | ~13-29 s |
| 14 | [Dormant reality check](14-dormant-reality-check.md) | Dormant wallets are strong wallets; hunting them is a category error | ~1 min |
| 15 | [Unknown-weakness discovery](15-unknown-weakness.md) | Finding a new flaw class is hypothesis work; exploiting it is a script | ~2 min |
| 16 | [Disclosure race](16-disclosure-race.md) | After disclosure, patch timing decides who keeps the funds | ~5 s |

## Companions

- **03b, MWC1616 entropy audit** (inside the
  [Experiment 03](03-randstorm-mini.md) page): the generator's
  output distribution and seed-identification power.
- **05b, Two-word BIP39 timing** (inside the
  [Experiment 05](05-mnemonic-recovery.md) page): the
  two-stage pipeline that Flagship 4 later industrializes.
- **14b, Hunter tournament** (inside the
  [Experiment 14](14-dormant-reality-check.md) page): four
  hunting strategies, each recovering exactly its own slice.

## How the argument builds

```mermaid
flowchart TD
    E00["00 Keyspace math<br/>the wall"] --> E01["01 Weak wallets<br/>the exceptions"]
    E01 --> E03["03/06 Broken RNG"]
    E01 --> E10["10 Brainwallets"]
    E01 --> E02["02/09/13 Signature leaks"]
    E03 --> E15["15 Discovering<br/>a new class"]
    E02 --> E14["14 Dormant reality"]
    E10 --> E14
    E14 --> E16["16 Disclosure race<br/>who keeps the funds"]
    E04["04/07 Interval search"] --> E14
```
