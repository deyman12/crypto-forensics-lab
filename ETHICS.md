# Ethics and scope

This lab exists to understand and demonstrate wallet-compromise
mechanics **defensively**. Its scope is fixed:

## In scope

- Synthetic keys and wallets created by the lab itself, clearly
  labelled, holding no funds, never funded.
- Publicly documented test vectors (for example, private key 1).
- Recovery techniques applied to wallets you own.
- Read-only auditing of addresses you own or are authorised to audit.
- Testnet, signet and regtest experimentation.
- The Bitcoin Puzzle, whose creator deliberately published reduced-
  range keys as a public challenge with the funds as the prize.
- Responsible disclosure of vulnerabilities to owners and vendors.

## Out of scope — will not be built here

- Scanners that enumerate mainnet keys or passphrases in order to
  find and take funds from third-party wallets.
- Target lists of other people's funded addresses.
- Sweeping / draining automation of any kind.
- Tools marketed for accessing wallets "via invite" or otherwise
  aimed at wallets the user does not own.

## Why "dormant" does not mean "ownerless"

A wallet that has not moved for years still belongs to its owner.
Finding its private key through a weakness transfers no title.
The only funds in this field that are offered to whoever can solve
for them are the Bitcoin Puzzle prizes, by their creator's explicit
design.

## If you find a real vulnerability

Tell the owner or the vendor first, give them time to move funds,
and publish the research — not the keys. That is the difference
between Unciphered's Randstorm disclosure and a hunting tool.
