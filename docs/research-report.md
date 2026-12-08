---
layout: default
title: Weak-Wallet Hunting — A Technical Reference
---

# Weak-Wallet Hunting: A Technical Reference

- Scope: a technical reference on the class of tools that claim to
  "find" Bitcoin wallets — how they work, which of their claims are
  real, and which are mathematically impossible.
- Method: public disclosures, CVEs, papers, specifications, and
  on-chain records only.
- Ethics: this document describes attack classes defensively. Every
  experiment in the accompanying repository runs on synthetic keys,
  test vectors, or the lab's own wallets.

## Contents

- 1. Executive summary
- 2. Foundations: private keys, secp256k1, addresses, WIF
- 3. The "database of all private keys" myth
- 4. The mathematics of random brute force
- 5. Randstorm (2011–2015 browser wallets)
- 6. The Bitcoin Puzzle (the 1000 BTC challenge)
- 7. Brainwallets and passphrase search
- 8. Milk Sad, Trust Wallet, Android SecureRandom, Profanity, Coldcard
- 9. Deterministic master seeds chosen by hand
- 10. ECDSA nonce reuse, R/S/Z/K, lattice attacks, polynonce claims
- 11. WIF recovery (missing characters)
- 12. Mnemonic recovery vs. mnemonic lottery
- 13. Vanity addresses, burn addresses, solo mining claims
- 14. Transaction vulnerability scanners
- 15. Multi-chain finders (ETH, LTC, SOL, TRX, EVM)
- 16. Directory: sites
- 17. Directory: wallet generators, historical and modern
- 18. Directory: open-source tools
- 19. Directory: communities, pools, and researchers
- 20. Sweeper bots
- 21. Verdict framework: real software, real techniques, false framing
- 22. Legality and the gray zone
- 23. Glossary
- 24. Sources
- 25. Open questions and unverified claims

---

## 1. Executive summary

- No one has broken Bitcoin's cryptography. The secp256k1 curve is
  intact, SHA-256 is intact, and no database stores all private keys.
- A recognizable category of commercial and hobbyist tools bundles
  nearly every known technique for finding **weakly created**
  wallets into one interface:
  - keys that are small integers or inside a known interval
    (the special case of the Bitcoin Puzzle),
  - keys derived from human passphrases (brainwallets),
  - keys produced by broken PRNGs in specific eras (Randstorm
    2011–2015, Milk Sad 2023, and similar),
  - keys derived from short or patterned hand-chosen master seeds,
  - keys leaked by broken ECDSA signatures (nonce reuse and
    partially leaked nonces),
  - partially damaged key material that can be completed
    (a few missing WIF characters or mnemonic words — legitimate
    when the wallet is your own).
- Every technique above is real as a research field. The open-source
  tools are real, the communities are real, and historical victims
  are real.
- What is fictional is the framing:
  - the impression that a browsable "complete database" can reach
    anyone's wallet,
  - the impression that random scanning in a browser (typically
    ~1,400–2,200 keys/second in demos of this tool class) has any
    meaningful chance,
  - stage features such as browser solo mining, "500 BTC recovery"
    from a dozen missing WIF characters, and one-click polynonce
    scanners whose output far exceeds the evidence shown,
  - "jackpot found" pop-ups, which are trivially produced from
    long-known weak keys.
- Legally: building and studying such tools for research and for
  recovering your own wallet is generally lawful. Using them to
  take the contents of someone else's wallet — including old or
  dormant wallets — is theft and unauthorized access, and an
  "educational purposes only" disclaimer changes nothing.
- The one "hunting" arena in this document that is open by design
  is the Bitcoin Puzzle, whose creator deliberately placed funds
  on reduced-range keys as a public challenge.

## 2. Foundations

### 2.1 A private key is just a number

- A Bitcoin private key is an integer `k` with `1 ≤ k < n`, where
  `n` is the order of the secp256k1 curve:
  `n = 115792089237316195423570985008687907852837564279074904382605163141518161494336`,
  slightly below 2^256.
- Written in hex it is 64 characters; in decimal, 78 digits; in
  binary, 256 bits. All three are the same number. Hex is a
  *representation*, not a source of keys, and it shrinks nothing.
- There is no registry and no issuing server. A wallet is "created"
  by choosing this number. The entire security of the system rests
  on the number being chosen uniformly at random from the full
  space and never leaking.

### 2.2 From private key to address (forward: easy)

- Public key: `P = k · G`, a point multiplication on secp256k1,
  giving coordinates (X, Y).
- Compressed form: prefix `02`/`03` plus X (33 bytes). Uncompressed
  form: prefix `04` plus X and Y (65 bytes). One private key yields
  both, and both are valid.
- Legacy address (P2PKH): `Base58Check(0x00 || RIPEMD160(SHA256(public key)))`,
  starting with `1`.
- Nested SegWit (P2SH-P2WPKH): starts with `3`.
- Native SegWit (P2WPKH, Bech32): starts with `bc1q`.
- Taproot (P2TR, Bech32m): starts with `bc1p`; uses Schnorr
  signatures (BIP340) rather than ECDSA.
- Because the forward direction is cheap, anyone can build a
  "directory": pick a number, compute its addresses. That is the
  entire trick behind directory sites.

### 2.3 The reverse direction (infeasible)

- Recovering a private key from a public key is the elliptic-curve
  discrete logarithm problem (ECDLP). For a full-entropy key, no
  classical algorithm is feasible.
- An address is a one-way hash of the public key; the public key is
  only revealed publicly when the owner spends, because it appears
  in the spending transaction's script.
- Important research exception: if the public key *is* revealed and
  the key is known to lie in a small interval, Pollard's Kangaroo
  solves the ECDLP in roughly the square root of the interval
  width (section 6).

### 2.4 WIF and encodings

- WIF (Wallet Import Format) is Base58Check of: version byte `0x80`
  + the 32-byte key + an optional `0x01` compressed marker + a
  4-byte checksum. Uncompressed WIF usually starts with `5`;
  compressed WIF with `K` or `L`.
- Hex ↔ WIF converters are encoding calculators. They contain no
  secret and no advantage.
- The WIF checksum matters for recovery: it rejects most wrong
  candidates during a missing-character search, so candidates can
  be verified offline (section 11).

### 2.5 Four address formats per key

- "Real-time balance for 4 address types" means: for each candidate
  key, derive P2PKH compressed, P2PKH uncompressed, P2SH-P2WPKH,
  and P2WPKH (Bech32), then ask a public blockchain API for each
  balance. Batch tools in this class commonly check dozens of
  candidates per request — for example 75 candidates × 4 formats =
  300 addresses per request.
- This is standard practice for every scanner, not a special
  capability.

## 3. The "database of all private keys" myth

### 3.1 How directory sites actually work

- Directory sites do not store keys. They compute a page when you
  request it.
- On keys.lol, whose design is publicly documented, each page holds
  128 keys and the first key of page `p` is `(p − 1) × 128`. Page 10
  starts at key 1152 and ends at key 1279.
- "Go to page", "random page", "lucky draw", "auto start", "custom
  range scan", "start/end page" — all of these are navigation on
  the number line.

### 3.2 Why literal storage is impossible

- There are ≈ 1.16 × 10^77 valid keys.
- Storing one byte per key would take ~10^77 bytes.
- Analysts of these sites summarize it well: a directory site is a
  pocket calculator that computes the page you ask for. Computing a
  page is easy; *choosing* the page that holds a target wallet is
  the impossible part.

### 3.3 Why some pages show real balances

- Very small keys (1, 2, 3, …) were the first keys everyone tried
  from 2009 onward. Their addresses are famous, documented, and
  have received joke payments and dust for years.
- Example: private key `1` produces the uncompressed address
  `1EHNa6Q4Jz2uvNExL497mE43ikXhwF6kZm`, whose transaction history is
  very busy.
- A single early page can therefore total a visible balance across
  its addresses. Displaying that page proves only that the page's
  location was already known.

### 3.4 The Large Bitcoin Collider (LBC)

- The LBC (lbc.cryptoguru.org) is a long-running distributed
  community effort that scans sequential key ranges and checks for
  collisions with funded addresses, modeled on the Large Hadron
  Collider.
- After scanning trillions of keys over years, its finds were
  dominated by puzzle addresses and keys already suspected of weak
  generation — not by normal random wallets. It is the largest
  public empirical demonstration that blind scanning finds almost
  nothing except collapsed-entropy targets.

## 4. The mathematics of random brute force

Numbers to hold onto whenever any "hunter" claim appears:

- Full keyspace: 2^256 ≈ 1.16 × 10^77 candidates.
- Address space (hash160): 2^160 ≈ 1.46 × 10^48 possibilities.
- Addresses that have ever held a balance: on the order of tens of
  millions (~58 million non-zero addresses in 2026 analyses).
- Probability that one uniform random guess hits a funded address:
  ~58,000,000 / 2^160 ≈ 3.97 × 10^-41.
- At ~2,000 keys/second (a typical browser tool): exhausting 2^256
  takes ~10^66 years.
- At ~150 billion keys/second (a large collaborative puzzle pool):
  the full space still takes ~10^58 years. Pool speeds only matter
  because puzzle ranges were narrowed by their creator.
- Conclusion: **every real find in history came from a narrowed
  space** — narrowed by a creator (Puzzle), by human passphrase
  habits (brainwallets), by a PRNG bug (Randstorm, Milk Sad,
  Android SecureRandom 2013, Profanity 2022), by signature leakage
  (nonce reuse / bias), or by the owner supplying recovery hints.

## 5. Randstorm (2011–2015 browser wallets)

### 5.1 Summary

Randstorm is the name the recovery firm Unciphered gave, in
November 2023, to a set of bugs that made BitcoinJS-based browser
wallets created around 2011–2015 produce far more predictable
private keys than intended. The root cause: BitcoinJS used the
`SecureRandom()` function of the JSBN library, which on the
browsers of that era filled its entropy pool from `Math.random()` —
in Chrome/V8 at the time a weak MWC1616 generator — and mixed it in
ways that discarded most of the entropy. Keys already created with
that weakness stay weak forever, until the funds are moved.

### 5.2 Timeline

- 2011–2015: popular web wallets (above all Blockchain.info, now
  Blockchain.com, and sites built on BitcoinJS / era bitaddress.org)
  generate keys in the browser with this JavaScript stack.
- March 2014: BitcoinJS stops using JSBN. Fixing the library does
  not fix keys already made.
- 2015: weaknesses in that generation of browser `Math.random()`
  are discussed by researchers.
- 2018: a researcher using the handle "ketamine" publicly reports
  several `SecureRandom()` weaknesses in BitcoinJS/JSBN.
- January 2022: Unciphered rediscovers the chain while working on
  a client's own locked 2014 Blockchain.info wallet.
- Over ~22 months: coordinated disclosure to Blockchain.com,
  BitGo, BitPay, Blockstream, Dogechain.info / Block.io,
  Bitaddress.org, Coinkite, and related projects; exploitation
  demonstrated on several pre-March-2012 wallets.
- 14 November 2023: public Randstorm disclosure. There is no CVE;
  it is a cross-library, cross-browser bug collection.
- A checker for wallet owners is provided at Keybleed
  (keybleed.com), so owners can test their own old wallets and
  move funds.

### 5.3 Mechanism, layer by layer

- Layer 1 — requirement: key generation needs cryptographic random
  bytes. Modern browsers provide Web Crypto
  `crypto.getRandomValues()`; in the early 2010s that API was
  unavailable or unused on the code path these libraries took.
- Layer 2 — JSBN `SecureRandom()`: maintains a byte pool, fills it
  from available sources, then stirs it through an RC4/Arcfour
  stage to produce output bytes.
- Layer 3 — pool filling: under the browser conditions of the time,
  pool filling depended heavily on `Math.random()`.
- Layer 4 — V8 `Math.random()` of that era (MWC1616): a
  multiply-with-carry generator whose effective internal state is
  small (two 16-bit-ish states; seed on the order of 32 bits) and
  which was never designed for cryptography. Its output sequence
  is far easier to reconstruct than assumed.
- Layer 5 — additional loss: the way the pool was partially filled,
  stirred, and consumed cut effective entropy further. Some
  secondary analyses put effective entropy for certain outputs as
  low as ~48 bits. Read that as "tens of bits, not 256", not as a
  universal constant — it varies by browser, version, creation
  time, and extra entropy sources (some generators of the era added
  mouse/keyboard entropy).
- Result: a private key that *looks* like a random 256-bit number
  was actually chosen from a much smaller, time-structured set.

### 5.4 Why Randstorm scanners take timestamps

- Scanners for this class take a start and end Unix timestamp
  (the classic window is 2011-01-01 to 2015-12-31), a batch size,
  and a delay; for each tried second they replay the era's PRNG
  pipeline to derive candidate keys, expand each into the four
  address formats, and check balances.
- That design mirrors the legitimate research model: many
  implementations seeded or structured generation around creation
  time and session PRNG state. A truly faithful reproduction is
  per-site and per-browser-version work; a generic one-size scanner
  produces masses of false negatives and misses variants.
- Difficulty is uneven, per Unciphered's own assessment:
  - pre-March-2012 wallets: easiest to attack,
  - 2013–2015 wallets: progressively harder as some paths gained
    entropy,
  - only ~3–5% of *potentially* affected wallets were assessed as
    practically attackable, out of an estimated ~1.4 million BTC
    sitting in potentially affected wallets (Unciphered's estimate
    at ~36,500 USD/BTC at disclosure, i.e. roughly 1.5–2.5 billion
    USD at risk).

### 5.5 Legitimate research vs. hunting

- Legitimate path (Unciphered): discovered through a client's own
  case, held for ~22 months, notified providers, published a
  checker for owners, and withheld a full proof of concept because
  it would have endangered tens of thousands of wallets.
- Hunting path: reuse the same time window and replay idea, wrap
  it as a balance scanner, and let the operator decide whose
  addresses to check.
- The mathematics is identical. Authorization, purpose, and
  handling of results are what differ.

### 5.6 Mitigation for owners of old wallets

- If you hold a wallet created on a website between 2011 and 2015,
  treat its key as potentially weak without needing to prove it.
- Create a new wallet with maintained modern software or a
  hardware wallet, using a seed the device generates itself.
- Move the funds to the new wallet's addresses. Opening an old
  backup in a new app does **not** repair the old key; moving the
  funds to a new key is what saves them.
- Never type an old seed or private key into a random "checker"
  site. A legitimate checker needs only the public address.

## 6. The Bitcoin Puzzle (the 1000 BTC challenge)

### 6.1 What it is

- On 15 January 2015, 18:07 UTC, in block 339,085, one transaction
  paid 256 addresses. Address number `n` received `n × 0.001` BTC,
  and its private key was deliberately chosen inside
  `[2^(n−1), 2^n)`.
- Initial total: 32.896 BTC.
- The creator is anonymous; on the Bitcointalk forum they later
  appeared as `saatoshi_rising`. The main discussion thread was
  opened by user Bulista on 28 December 2015 and remains active
  years later, with tens of thousands of replies.
- The creator's stated purpose: a demonstration of how large
  Bitcoin's keyspace is, with prizes that grow with bit length.

### 6.2 Prize changes and status

- 2017: funds from unreachable addresses #161–#256 were moved to
  raise prizes on lower addresses; the active set became 160
  addresses.
- 2019: the creator spent 1,000 satoshis from the every-fifth
  addresses (#65, #70, …, #160). Those spends **revealed the
  public keys** of those addresses — which changes the attack
  strategy for them (section 6.3).
- 16 April 2023: prizes on unsolved addresses were raised roughly
  tenfold again. Trackers put the series total at 988.498 BTC
  across solved and unsolved prizes.
- Status consistent across public trackers in late 2026: about
  903 BTC remain unclaimed across 77 unsolved addresses (of 160).
  Re-verified against live trackers on 9 December 2026: still
  83 of 160 solved, 903.02 BTC unsolved across 77 addresses, and
  Puzzle #71 at 1.0714% scanned (359,509 of 33,554,432 ranges),
  with pool speed fluctuating roughly 117–152 billion keys/second
  between checks. No number has been solved since the snapshot.
- Solved numbers include #1–#69 (with #66, #67, #68, #69 solved in
  sequence during 2024–2025) and every fifth number up to #135.

### 6.3 Two different search regimes

- **No public key (e.g. #71, #72, #73): brute-force addresses.**
  For each candidate key in the interval, compute the address and
  compare. Interval #71 is 2^70 ≈ 1.18 × 10^21 keys wide. The
  collaborative pool btcpuzzle.info reports speeds on the order of
  150 billion keys/second, splits the #71 interval into 33,554,432
  ranges of ~35 trillion keys each, and had scanned only about 1%
  of the interval by late November 2026; projections quoted in the
  press put exhausting the interval at that pace at ~320 years.
- **Public key revealed (every fifth: #75, #80, …, and any spent
  address): Pollard's Kangaroo.** With the public key known, the
  problem becomes interval ECDLP, solvable in about
  `2 × √(interval width)` operations. That is why #120–#135 fell
  despite far larger raw intervals than #71: they were attacked
  through their public keys, not their addresses. Known public
  implementations: `Kangaroo` by Jean-Luc Pons, and `RCKangaroo`
  by RetiredCoder (credited in tracker chronicles with solving
  #135 in 2026).

### 6.4 Mempool drama: finding is not claiming

- When a solver spends a puzzle prize through the public mempool,
  the spend exposes enough information for monitoring bots to
  compute or copy the key and replace the transaction with a
  higher-fee one paying themselves.
- Documented cases:
  - Puzzle #66 (12 Sep 2024, 6.6 BTC): the finder's transaction
    was replaced in the mempool; most of the prize went elsewhere
    and the original finder kept only a fraction (~0.66 BTC per
    tracker chronicles).
  - Puzzles #67 and #68 (Feb–Apr 2025): solvers submitted their
    transactions directly to miners instead of broadcasting them.
  - Puzzle #69 (Apr 2025): contested again, with the prize moving
    through several replacement transactions per tracker records.
- Lesson: bots watch the mempool around the clock specifically to
  hijack puzzle claims and sweep weak addresses (section 20).

### 6.5 Ecosystem

- Trackers: privatekeys.pw (per-number status, prize, hex range,
  claiming transaction), btcpuzzle.info (pool + tracker),
  writteninbitcoin.com (chronicle), cryptographyserver.online
  (history mirror).
- Pools at btcpuzzle.info:
  - *Solo pool* for #71 (queue: #72, #73): the server partitions
    the interval so no work is duplicated; the finder keeps the
    whole prize and the server never learns the key.
  - *Shared pool* for #140 (Kangaroo): the prize is split by
    contributed work, with a finder bonus and a pool fee (terms
    shown on the site: 95% to contributors including a 2.5% + 2.5%
    finder bonus, 5% pool fee).
  - A *test pool* for Puzzle #38 lets newcomers run the whole
    flow and find a key within minutes — the sanctioned way to
    learn.
- Forum: Bitcointalk topic 1306983 is the main archive since 2015;
  topic 5454194 covers the solo pool.
- Software: BitCrack, VanitySearch, KeyHunt, Kangaroo, RCKangaroo,
  bitcrackrandomiser (pool client).

### 6.6 Browser "puzzle solvers"

- A browser menu solving puzzles at a few thousand keys/second has
  no measurable chance at any unsolved number (#71 alone needs
  ~10^21 checks).
- Serious solving is native GPU code (CUDA) running for weeks to
  years, usually pooled, with checkpointing and an anti-hijack
  claiming strategy. Nothing of that kind runs as a web page.

## 7. Brainwallets and passphrase search

### 7.1 Definition

- Classic brainwallet: private key = `SHA256(passphrase)` — one
  hash round over a human-memorized phrase. No salt, no key
  stretching, no RNG.
- Variants hash repeatedly or feed the result into BIP32, but the
  core weakness is identical: total security equals the
  guessability of a human phrase.

### 7.2 Why it collapses completely

- Humans choose from a tiny, extremely skewed set: dictionary
  words, names, dates, famous song lyrics, famous quotes, slogans,
  and passwords leaked from other breaches.
- SHA-256 is designed to be fast. Modern GPUs compute billions of
  hashes per second, and the research demonstration is a decade
  old:
  - Ryan Castellucci presented **Brainflayer** at DEF CON 23
    (August 2015), an open-source brainwallet cracker.
  - The companion study ("The Bitcoin Brain Drain", Vasek et al.)
    tested hundreds of billions of candidates and found hundreds
    of brainwallets that had held funds; follow-up studies
    concluded that nearly all identified brainwallets (~98%) had
    been drained by attackers.
- Derivation is deterministic and the blockchain is public, so the
  work is fully offline: build the list of brainwallet addresses
  that ever received funds, then test giant dictionaries against
  it. No victim server is ever touched.

### 7.3 What passphrase scanners in the wild look like

- A typical desktop scanner of this class reads a wordlist file
  (millions of lines), processes candidates in batches (e.g. 75
  candidates × 4 address formats per API request, with a small
  delay between batches), logs each candidate's derived addresses
  and balances, and optionally stops on the first hit.
- The research-grade approach (Brainflayer) is faster: it tests
  candidates offline against a bloom filter of target addresses
  instead of asking an API per batch, which is also rate-limited.
- Giant combined wordlists (dictionaries + leaked-password corpora
  + phrase lists, in the tradition of `rockyou.txt`) are the
  standard ammunition.

### 7.4 Phrases that historically always lose

- Any single dictionary word.
- Famous lyrics, verses, or quotes — all present in attacker
  wordlists in many languages.
- Any phrase that appears in any published work.
- Any password reused from another service that later leaked.

### 7.5 Status today

- The security community considers the classic brainwallet **dead
  and unusable**. Modern wallets use 128–256 bits of machine
  entropy encoded as a BIP39 mnemonic — a 12/24-word phrase is
  *not* a brainwallet, because the words are chosen by the machine
  from strong entropy, not invented by a human.

## 8. Milk Sad, Trust Wallet, Android SecureRandom, Profanity

The same pattern repeats through history. Four documented cases
everyone in this field should know:

### 8.1 Milk Sad — Libbitcoin Explorer `bx seed` (CVE-2023-39910)

- Libbitcoin Explorer (`bx`) versions 3.0.0–3.6.0 shipped a
  `bx seed` command for generating entropy.
- It used a Mersenne Twister PRNG (mt19937) seeded from 32-bit
  system time. Whatever output length was requested, real entropy
  was capped at 2^32 ≈ 4,294,967,296 possibilities.
- The discovering team named the case after the mnemonic that a
  seed time of 0 always produces ("milk sad wage cup reward
  umbrella raven visa give list decorate bulb …"), found while
  investigating mysterious thefts.
- Exploitation in the wild is recorded around June–July 2023;
  reported losses are on the order of 900,000 USD across thousands
  of affected wallets on several blockchains.
- The vendor's recorded position in the CVE is that documentation
  warned `bx seed` was not for cryptographic security; the command
  was later removed/fixed. For victims the distinction is moot:
  never use a developer tool's output as wallet entropy.

### 8.2 Trust Wallet browser extension (2022–2023, CVE-2023-31290)

- Ledger Donjon analyzed the entropy generator of early versions
  of the Trust Wallet browser extension, which used a WebAssembly
  Mersenne Twister seeded with 32 bits.
- Wallets created by affected versions in the affected window
  could be reconstructed from their public addresses by testing
  the ~2^32 seeds.
- The vendor published an advisory and affected users were told
  to move funds.

### 8.3 Android SecureRandom (August 2013)

- A bug in Android's SecureRandom caused ECDSA nonce (`k`)
  collisions across signatures in Android wallet apps of the era.
- The result was a wave of thefts via nonce reuse (section 10)
  and emergency fixes across the ecosystem — the earliest proof
  that RNG failure, not curve failure, is what actually kills
  wallets.

### 8.4 Profanity — an Ethereum vanity generator (2022)

- The popular "Profanity" tool generated patterned Ethereum
  addresses.
- Researchers found it planted a 32-bit seed and expanded it
  deterministically; its entire reachable keyspace was ~2^32 and
  GPU-scannable in a short time.
- The most famous attributed loss: the Wintermute exploit
  (September 2022, ~160 million USD), whose address had been made
  with Profanity.
- Lesson for vanity features everywhere: a vanity generator that
  *filters* full-entropy keys is safe but slow; one that *seeds
  small* is a weak-wallet factory.

### 8.5 Coldcard seed generation flaw (2021–2026, disclosed 2026)

- In late July 2026, wallets created by Coinkite's COLDCARD
  hardware devices began being drained. Coinkite confirmed the
  defect on 30 July 2026, shipped fixed firmware on 31 July, and
  published a full postmortem on 24 November 2026.
- Root cause: from the first affected signed firmware (v4.0.1,
  29 March 2021), a configuration error — a macro set to zero
  (`MICROPY_HW_ENABLE_RNG`) combined with a guard that tested
  whether the macro was *defined* rather than *enabled* — caused
  seed generation to resolve to MicroPython's Yasmarang software
  PRNG instead of the STM32 hardware RNG. The intended hardware
  path existed in the firmware; it was simply never reached.
- Effective entropy, per Coinkite's estimates: ~40 bits for
  Mk2/Mk3; ~72 bits for Mk4/Mk5/Q (their secure-element
  contribution was hashed and truncated to a 32-bit reseed, which
  limited its protection). Design target was 128 bits. The vendor
  notes the 72-bit figure is not independently established.
- Impact: Galaxy Research figures cited in the postmortem put
  thefts at ~1,778.84 BTC across more than 8,600 addresses
  (~107 million USD at the reported estimate). At least 15
  security reviews between 2021 and 2026 missed the defect;
  statistical output tests could not distinguish the faulty
  generator's output from a secure one.
- No firmware update can repair seeds already created on affected
  firmware; holders must migrate funds to a newly generated seed.
  Users who supplied their own entropy (sufficient dice rolls, or
  a strong BIP39 passphrase) were not exposed in the same way.
- This incident also resolves, in substance, a claim that
  circulated in social-media discussions of weak-wallet hunting —
  a hardware-wallet "leak" described in garbled terms (see
  section 25). The real event is this one: a documented vendor
  postmortem, not a rumor. The specific "leaps of one million"
  phrasing in the circulating claim matches no detail in the
  primary sources.

### 8.6 The common thread

- None of the four broke a curve or a hash.
- All four are **entropy bottlenecks at creation time**: 256 bits
  on paper, 32 bits (or a few dozen) in fact.
- A scanner "hunting" this class is replaying the broken
  generator over its small seed space and matching addresses —
  which is why timestamps and seeds are the primary parameters of
  such scanners.

## 9. Deterministic master seeds chosen by hand

- Some developers deliberately skip mnemonics: they pick or type a
  master seed in hex themselves and derive wallets along BIP32
  paths, hoping a non-standard path is a "hidden path" that seed
  phrase brute force will never find.
- Technical assessment:
  - BIP32 does accept raw seed bytes; a BIP39 mnemonic is only a
    human-friendly encoding (with checksum) of such a seed.
  - A non-standard derivation path (anything other than the
    standard BIP44 `m/44'/0'/0'`, BIP49 `m/49'/0'/0'`, BIP84
    `m/84'/0'/0'`, BIP86 paths) indeed evades scanners that only
    check standard paths. That is security through obscurity —
    fragile, not cryptographic.
  - Everything still rests on the master seed's entropy. A
    patterned seed (repeating hex blocks such as `1111aaaaaa…`) has
    very low entropy and is among the first patterns an attacker
    targeting this class will try, across the BIP32 root and all
    plausible standard paths and first indices.
  - Choosing a seed from a small space (pretty hex numbers, dates,
    hashes of common words) gains nothing by avoiding words; the
    attacker simply scans the patterned-seed class instead.
- Verdict: the observation "a hidden path still leaks if the seed
  is small or patterned" is correct, and a generator of this kind
  is most useful as a demonstration of exactly that danger, on
  wallets you create yourself.

## 10. ECDSA nonce reuse, R/S/Z/K, lattice attacks, polynonce claims

### 10.1 Anatomy of one ECDSA signature

- The signer holds private key `d`. To sign a message/transaction
  with hash `z`:
  - choose a secret one-time nonce `k` uniformly in `[1, n−1]`,
  - compute the point `R = k·G`; `r` is the x-coordinate of `R`
    modulo `n`,
  - compute `s = k⁻¹ · (z + r·d) mod n`,
  - publish the signature `(r, s)`.
- One signature is one equation in two secrets (`k` and `d`). It
  is safe while `k` is secret, unique, and unbiased.

### 10.2 The same k twice — the key falls to school algebra

- Two signatures made with the same `k` carry the same `r`,
  because `r` depends only on `k`. The repetition is visible to
  anyone from public data.
- From the two equations:
  - `s1 = k⁻¹(z1 + r·d)` and `s2 = k⁻¹(z2 + r·d)` (mod n)
  - subtract: `k = (z1 − z2) · (s1 − s2)⁻¹ mod n`
  - substitute back: `d = (s1·k − z1) · r⁻¹ mod n`
- No search, no brute force — two modular inversions, microseconds.
- This is the entire function of "reused R calculators" and "RSZK
  calculators" in hunter tool suites, and of the loudest alarms in
  their vulnerability scanners.
- Famous precedent outside Bitcoin: Sony's PlayStation 3 signing
  key (2010) fell because a static `k` was used. Inside Bitcoin:
  the Android wave of 2013 (section 8.3).

### 10.3 Partially leaked or biased k — Hidden Number Problem, lattices

- If many signatures leak that `k` was always small, or that some
  top bits were always zero, or that nonces are linearly related,
  each signature gives a partial hint about `d`.
- Collected, those hints form the Hidden Number Problem
  (Boneh–Venkatesan), solved with lattice reduction (LLL/BKZ) —
  the meaning of scanner labels like "Short Nonce (Lattice)" and
  "Polynonce (Linear)".
- Real research exists here (nonce-bias analyses of specific
  implementations; the Minerva and TPM-Fail timing attacks on
  other devices), but its data requirements are strict: many
  signatures from one key with a consistent leak pattern. A
  one-shot "POSSIBLE LEAK" label from scanning an address does not
  prove a key is recoverable.

### 10.4 High-S and malleability — the overstated finding

- For any signature `(r, s)`, the pair `(r, n − s)` is also
  mathematically valid. That property once let third parties
  change the TXID of unconfirmed transactions (transaction
  malleability).
- Modern wallets always emit low-S (`s ≤ n/2`) under standardness
  rules descended from BIP62.
- Finding many high-S transactions on an old address is **not** a
  private-key leak. Scanners that mark it "CRITICAL" next to nonce
  reuse are mixing a cosmetic/historical finding with a fatal one.

### 10.5 RSZ extraction

- Tools that extract `(r, s)` from a raw transaction and compute
  `z` (the signed hash, which depends on transaction format and
  sighash type) are prerequisites for all analysis above.
- Extraction is parsing of public data; many open-source libraries
  do the same (section 18).

### 10.6 Modern mitigations

- RFC6979 deterministic nonces, derived from the private key and
  the message, remove signing-time RNG dependence.
- Modern wallets use RFC6979, or BIP340 Schnorr (Taproot) with
  carefully constructed nonces.
- The population of addresses with exploitable nonce reuse is
  therefore mostly old addresses from old software — once again,
  the target is a history of bad implementation, not present-day
  Bitcoin.

## 11. WIF recovery (missing characters)

- The legitimate case: a wallet owner printed or copied a WIF and
  a few characters were damaged, while the target address is
  known. This is the exact scenario of BTCRecover and community
  "WIF solver" tools.
- The math is pure combinatorics over the 58-symbol Base58
  alphabet:
  - 1 missing character: 58 candidates.
  - 2 missing: 58² = 3,364.
  - 3 missing: 58³ = 195,112 — seconds at the ~17,000/second CPU
    rates typical of desktop recovery tools.
  - 6 missing: 58⁶ ≈ 3.8 × 10¹⁰ — days to years at those rates.
  - 12 missing: 58¹² ≈ 1.6 × 10²¹ — at 17,000/second, roughly
    3 × 10⁹ years. Tools may *display* a 12-character attempt;
    success at that size is not credible, and "500 BTC recovery"
    claims built on completing a dozen WIF characters with such a
    tool fail this arithmetic (section 13.3).
- The Base58Check checksum plus a known target address make
  candidate verification cheap and certain.
- Ethical boundary: this tool class is legitimate and useful for
  your own WIF with small damage. It is not an entry point into
  wallets whose WIF you do not possess at all.

## 12. Mnemonic recovery vs. mnemonic lottery

### 12.1 BIP39 structure

- A 12-word mnemonic encodes 128 bits of entropy + a 4-bit
  checksum; 24 words encode 256 bits + 8 bits. Words come from
  the official 2048-word list.
- The BIP32 seed is derived from the mnemonic (plus an optional
  passphrase) via PBKDF2-HMAC-SHA512 with 2048 rounds —
  deliberately slower than a brainwallet hash, but no rescue for
  a phrase whose entropy was small to begin with.

### 12.2 Recovery (legitimate, realistic)

- You hold almost all of **your own** phrase:
  - 1 word missing of 12: at most 2048 candidates, and the
    checksum discards ~15/16 of them, leaving ~128 valid ones to
    check across standard derivation paths. Very doable — this is
    BTCRecover's core function, reproduced in this repository's
    Experiment 05.
  - 2 words missing: ~4 million raw combinations before
    checksum/path filtering — GPU territory, still feasible.
  - Known positions with uncertain spelling, or transposed order:
    small, structured spaces that BTCRecover is designed for
    (typos, similar words, swapped order).

### 12.3 Lottery (not realistic)

- Generating random valid phrases and hoping one belongs to a
  funded stranger's wallet has odds equivalent to guessing a
  private key (~1 in 2^128 per ticket for 12 words).
- "Mnemonic lottery" and "seed phrase balance finder" features,
  used on random phrases, are lotteries with those odds.

### 12.4 Other chains

- EVM and Solana recovery follow the same principle; only the
  derivation differs (per-coin BIP44 paths; for Solana, the
  characteristic `m/44'/501'/0'/0'` path and variants used by
  popular wallets). A cross-chain "seed recovery" feature is only
  realistic when nearly the whole phrase is already known to its
  owner.

## 13. Vanity addresses, burn addresses, solo mining, "BTC 500"

### 13.1 Vanity address search

- Generate keys continuously and discard those whose address does
  not match a desired pattern.
- Each additional forced Base58 character multiplies the average
  cost by ~58; Bech32 patterns have their own alphabet and cost.
- Known community tools: VanitySearch (GPU), oclvanitygen /
  vanitygen classics, VanitySearch-Bitcrack forks.
- Safe only when the generator uses full entropy and merely
  *filters* results (contrast Profanity, section 8.4).

### 13.2 Burn addresses

- A burn address is a valid-format address with no known private
  key, usually hand-crafted from an obvious string with the
  checksum completed afterward, or a hash output with no known
  key.
- Most famous example: `1BitcoinEaterAddressDontSendf59kuE`.
- BTC sent there is unspendable by anyone, including "hunters",
  and explorers flag it. Counting it as a "found balance" in a
  directory listing is visually true and economically false.

### 13.3 Solo mining from a browser

- Bitcoin mining is a double-SHA256 race against a global network
  hashrate in the hundreds of exahashes per second.
- A browser client displaying 0 H/s has, for all practical
  purposes, zero probability of finding a block; a "full block
  reward" label does not change that probability.
- "Real-time mining winners" lists in such tools are public block
  data from explorers, not results of the client itself.
- Real solo mining uses ASIC hardware and Stratum software (for
  example solo pools) — still a lottery, but with tickets that are
  actually printed.

### 13.4 The "500 BTC" claim

- Claim: recovering a legendary 500 BTC address from a partially
  missing WIF, with a CPU tool running at tens of thousands of
  keys per second.
- With a dozen missing characters the candidate space is ~10²¹
  (section 11). No checksum property changes that order of
  magnitude; checksums filter, they do not predict.
- No trustworthy primary source (disclosure, claiming
  transaction, or a cryptographer's publication) corroborating
  the specific "500 BTC" claim was found in this research. Treat
  it as marketing legend until on-chain evidence plus a verifiable
  methodology appears.

## 14. Transaction vulnerability scanners

A scanner of this class, given an address, typically:

- downloads the address's transaction history from a public
  explorer/API,
- parses each outgoing transaction's signature, extracts `r` and
  `s`, and computes `z`,
- checks whether the same `r` repeats for the same key (nonce
  reuse — fatal, section 10.2), whether `s` is in the upper half
  (high-S — historical/cosmetic, section 10.4), whether `r` values
  suggest very small or patterned nonces (lattice candidates —
  needs follow-up analysis), and whether nonces appear linearly
  related (polynonce claims — the most speculative label).

Reading a typical result critically:

- A repeated `R` across two transaction IDs, if the displayed data
  is genuine, is verifiable by anyone from public records and
  does mean the key is computable. Note that long-leaked addresses
  of this kind are usually already empty; a scanner often finds
  the *history* of a leak, not a waiting treasure.
- A high count of high-S transactions is not a key leak.
- A "0 lattice candidates" line means the scanner itself found
  nothing to reduce.
- A "possible polynonce leak" label without a lattice construction
  and its reduction result is not evidence, in the standard that
  real papers are held to.

Used on your own addresses, such a scanner is a legitimate
defensive audit ("did my old wallet leak?"). Used to select other
people's addresses as targets, it is the first step of a theft
chain. Context of use determines its character.

## 15. Multi-chain finders (ETH, LTC, SOL, TRX, EVM)

- Most popular chains share the same curve (secp256k1 for Bitcoin,
  Ethereum/EVM, Litecoin, Tron; ed25519 for Solana, with its own
  derivation scheme).
- "Adding a chain" to a scanner of this class mostly means adding
  an address format (hex `0x…` for EVM, Base58 for Tron/Solana,
  the `L` prefix for Litecoin, and so on), per-chain derivation
  paths, and per-chain balance API endpoints.
- The weakness classes searched stay identical: weak creation
  entropy, human passphrases, partially missing seeds belonging
  to the owner.
- The real cross-chain cases — Milk Sad and Trust Wallet — hit
  many chains at once because they attacked the *shared entropy*
  before per-chain derivation. That is why per-chain finder lists
  always look long while the engine behind them is one.

## 16. Directory: sites

Note: listings are research references. Never type a seed phrase
or a private key you own into any website.

### 16.1 Private-key directories

- **keys.lol** — by Sjors Ottjes (a Bitcoin Core contributor).
  128 keys per page, first key of page `p` = `(p−1)×128`, with
  balance/history markers per address (compressed and
  uncompressed). Inspired by the now-defunct Directory.io.
  Educational in intent.
- **privatekeys.pw** — a similar directory for Bitcoin and
  Ethereum, plus the Bitcoin Puzzle tracker that the press cites
  when a number is solved, and statistics pages.
- **Numerous clone directories** — copycat sites with advertising
  or invite models. Quality and honesty vary; some simply re-skin
  the directory concept and add dramatic pop-ups.

### 16.2 Puzzle trackers and pools

- **btcpuzzle.info** — solo pool (#71; queue #72/#73) and shared
  Kangaroo pool (#140), per-range progress tracking, FAQ, and a
  Puzzle #38 test pool for practice. Its pool client is open
  source (bitcrackrandomiser).
- **privatekeys.pw puzzle pages** — per-number status: hex range,
  address, prize, solved status, claiming transaction.
- **writteninbitcoin.com** — an archive/chronicle of the puzzle
  and other on-chain artifacts, with a fact page per number.
- **cryptographyserver.online** — a chronicle page for the
  "~1000 BTC challenge" summarizing the creator's transactions
  (2015, 2017, 2019, 2023) and the solved list.

### 16.3 Explorers and balance APIs (the engine behind every "real-time checker")

- **mempool.space** — explorer and public API; also associated
  with private transaction submission to miners, which puzzle
  solvers use to avoid mempool hijacking.
- **blockstream.info** — explorer and Esplora API.
- **blockchain.com/explorer** (formerly blockchain.info) — the
  explorer of the provider whose historical web wallet is central
  to the Randstorm story.
- **blockchair.com** — multi-chain explorer with API and bulk
  lookup.
- **Etherscan / Solana explorers / Tronscan** — the counterparts
  used by multi-chain finders.

### 16.4 Vulnerability checkers for wallet owners

- **keybleed.com** — provided alongside the Randstorm disclosure
  so owners of 2011–2015-era wallets can check their own wallets
  (public-address based).
- **milksad.info** — the official Milk Sad disclosure site:
  CVE-2023-39910 summary, technical write-up, migration FAQ, and
  affected-version list.
- **BTCRecover documentation** — not a checker site, but the most
  complete documentation of legitimate own-wallet recovery.

## 17. Directory: wallet generators

### 17.1 Historical generators tied to vulnerabilities

- **bitaddress.org** — browser paper-wallet generator, extremely
  popular in 2011–2015. Historical versions used the JavaScript
  stack discussed under Randstorm; later versions added
  mouse/keyboard entropy and Web Crypto. Named in Unciphered's
  notification list.
- **BrainWallet.org (defunct)** — the classic brainwallet
  generator that popularized SHA256(passphrase). Gone; its name
  survives as a warning.
- **Blockchain.info web wallet (2011–2015 era)** — the largest web
  wallet of its time; in-browser key generation with BitcoinJS is
  the main Randstorm context. Its modern successor is a different
  generation of product.
- **Coinpunk, QuickCoin, and BitcoinJS contemporaries** — named in
  Randstorm coverage as fellow users of the affected library;
  most are defunct.
- **Libbitcoin Explorer `bx`** — a developer command-line tool;
  its `bx seed` command is the Milk Sad subject (section 8.1).
  Not an end-user generator, but used by some to create wallets.

### 17.2 Modern reference points for mitigation

- **Bitcoin Core** — the reference implementation; keys generated
  with operating-system randomness.
- **Electrum** — long-maintained desktop wallet; seeds generated
  locally from system entropy.
- **Sparrow Wallet, BlueWallet, Blockstream Green** — maintained
  modern wallets.
- **Hardware wallets (Ledger, Trezor, Coldcard, and others)** —
  keys generated and kept on-device. Not automatically safe: the
  2026 Coldcard incident (section 8.5) shows a hardware wallet is
  only as strong as the firmware path that actually generates
  its seeds.
- **Ian Coleman's BIP39 tool** — a well-known derivation education
  tool; safe only offline and for learning. Never type a funded
  seed into its online form.

## 18. Directory: open-source tools

A map of the landscape, not usage instructions. Every tool below
has legitimate research/recovery uses; some are also misused,
which is why this document stresses authorization context.

### 18.1 Own-wallet recovery

- **BTCRecover** — the open-source standard: wallet passwords
  (Bitcoin Core, Electrum, many formats) and BIP39 seeds with
  missing / mistyped / transposed words, and partially forgotten
  BIP39 passphrases. GPU acceleration supported.
- **hashcat** — generic hash cracker; wallet-hash modes are used
  by owners to test their own wallet-password candidates.
- **John the Ripper (jumbo)** — the counterpart for many formats,
  including Bitcoin wallet hash extraction scripts.

### 18.2 Brainwallet / low-entropy research

- **Brainflayer** — the DEF CON 23 brainwallet cracker by Ryan
  Castellucci, using a bloom filter of target addresses for fast
  offline testing. The basis of "Bitcoin Brain Drain" research.

### 18.3 Range and puzzle search (GPU)

- **BitCrack** — GPU key search (CUDA/OpenCL) for target addresses
  in a chosen range; many forks exist, including pool forks.
- **VanitySearch** — GPU search usable for vanity patterns and for
  targeted range search; the basis of several puzzle solvers.
- **KeyHunt** — CPU/GPU search with brute-force, BSGS
  (baby-step giant-step), and puzzle modes.
- **Kangaroo** (Jean-Luc Pons) — Pollard's Kangaroo for interval
  ECDLP; the main weapon for puzzle numbers whose public keys are
  exposed.
- **RCKangaroo** (RetiredCoder) — a faster GPU Kangaroo
  implementation (pool literature cites on the order of 8 billion
  operations/second on an RTX 4090), used for the recent
  high-number solutions.
- **bitcrackrandomiser** — the btcpuzzle.info pool client, which
  partitions and randomizes range assignments.

### 18.4 Signature and curve analysis

- **CryptoDeepTools** — a script collection for blockchain
  cryptanalysis: RSZ extraction, pubkey-to-address conversion,
  Kangaroo, secp256k1 endomorphism work, brainwallet analysis,
  and ECDSA attack modules known from the literature.
- **albertobsd's ecctools / BSGS utilities** — curve tools for
  interval-ECDLP research.
- **SageMath / PARI-GP with lattice libraries (fplll)** — what
  real Hidden Number Problem / lattice-reduction work uses; a
  long way from "one click".

### 18.5 Vanity generators

- **VanitySearch** (above), **oclvanitygen**, and successors —
  contrasted with **Profanity** (section 8.4), now the canonical
  anti-pattern.

## 19. Directory: communities, pools, and researchers

- **Bitcointalk — Bitcoin Puzzle thread (topic 1306983)** — the
  main discussion archive since December 2015; where the creator
  (`saatoshi_rising`) appeared in 2017 and where solvers announce
  and debate results. Tens of thousands of replies.
- **Bitcointalk — solo pool thread (topic 5454194)** — the
  btcpuzzle.info announcement and Q&A for #66/#67/#68.
- **btcpuzzle.info community** — pool operator `ilkerccom`;
  workers contribute GPU hashrate and receive range assignments.
- **Unciphered** — the commercial recovery firm that found and
  responsibly disclosed Randstorm; also operates Keybleed.
- **The Milk Sad team** — independent researchers who documented
  CVE-2023-39910 at milksad.info with coordinated disclosure.
- **Ledger Donjon** — Ledger's hardware security team; authors of
  the Trust Wallet analysis and other entropy-generator analyses.
- **Ryan Castellucci** — brainwallet researcher (Brainflayer,
  DEF CON 23).
- **Jean-Luc Pons** — developer of VanitySearch and Kangaroo, the
  backbone tooling of the puzzle community.
- **RetiredCoder** — developer of RCKangaroo; credited in tracker
  chronicles with high-number solutions, including #135 per 2026
  reporting.
- **Large Bitcoin Collider (LBC)** — the distributed scanning
  community (section 3.4).

## 20. Sweeper bots

- Weak wallets whose addresses are public knowledge (famous
  brainwallets, small keys, a puzzle address mid-claim, leaked
  Milk Sad addresses) are monitored continuously by many parties'
  bots.
- The moment funds arrive at such an address, a bot holding (or
  able to compute) its key issues a sweeping transaction with a
  competitive fee. For popular brainwallets, deposit-to-swept is
  measured in seconds.
- Practical consequences:
  - "Finding" an old weak wallet almost always means finding an
    address that is already empty and has been contested for
    years.
  - Weak addresses that still hold funds usually hold dust that
    people deliberately send or leave there — a known spectacle
    in this scene.
  - Any puzzle claim or sweep broadcast to the public mempool
    risks front-running (section 6.4).

## 21. Verdict framework: real software, real techniques, false framing

Apply these layers to any tool of this class:

- **Real as software:** the sites and desktop programs exist, run,
  derive cryptographically correct addresses, and check balances
  through public APIs. There is no indication their interfaces are
  mere images.
- **Real as a compilation of public techniques:** nearly every
  menu item has an open-source or published counterpart in
  sections 16–19. Tools of this class demonstrate no technique
  the community does not already know.
- **Unproven as an effective finder:** the marketing materials of
  this tool class do not provide independently verifiable evidence
  of a *random* find (as opposed to a known weak-class find): no
  address, claiming transaction, and reproducible methodology
  together. Pop-ups and screenshots are not that evidence.
- **Misleading as marketing:** "database", "complete", "every BTC
  is in it", browser solo mining, "500 BTC recovery", and
  one-click polynonce scanning all inflate perceived capability
  far beyond the physics of the 2^256 keyspace and the
  combinatorics that actually apply.
- **Most plausible origin of displayed "finds":** small keys and
  early directory pages; brainwallets from long-contested
  passphrases; famous weak addresses that still receive dust; and
  (for vulnerability scanners) old addresses whose R reuse is a
  matter of public record. All consistent with the available
  visual evidence, without assuming any new capability.

## 22. Legality and the gray zone

Note: a general summary, not legal advice.

- **Building, studying, and publishing research** on these
  techniques, with synthetic data, your own data, or permission,
  is legitimate security activity under the research norms of
  most jurisdictions.
- **Accessing and spending the contents of a wallet without
  authorization** generally satisfies unauthorized-access and
  theft offenses:
  - Indonesia: the unauthorized-access provisions of the ITE Law
    (Article 30 and its sanctions, as amended) and the theft
    provisions of the Criminal Code (KUHP) can apply; handling
    proceeds adds money-laundering (TPPU) exposure.
  - Other jurisdictions have direct equivalents (computer fraud /
    unauthorized access, and theft).
- **Dormant status changes nothing about ownership.** There is no
  blockchain doctrine of "ownerless wallet" that transfers title
  to whoever finds a private key. The Bitcoin Puzzle is different
  precisely because its creator *deliberately and publicly*
  offered the funds as a solving prize — that offer is the
  authorization.
- **A seller's disclaimer does not bind the law.** "For legitimate
  recovery only; misuse is not our responsibility" protects
  neither a seller marketing the hunting of other people's
  wallets nor a buyer who uses it that way.
- **Selling invite-only access** worsens the seller's position:
  from "sharing research" toward "operating / facilitating a
  means", in the less favorable reading.
- **The clearly lawful zone:** recovering your own wallet;
  auditing your own addresses or with written permission;
  testnet/regtest and synthetic-data experiments; challenges
  deliberately published as prizes (the Puzzle); and reporting
  vulnerabilities to owners/vendors (responsible disclosure).

## 23. Glossary

- **Address:** the hash-based representation of a public key (or
  script) used as a payment destination.
- **Base58Check:** the checksummed encoding used by legacy
  addresses and WIF; its alphabet excludes the ambiguous
  characters `0 O I l`.
- **Bech32 / Bech32m:** the encodings of SegWit (`bc1q…`) and
  Taproot (`bc1p…`) addresses.
- **BIP32:** hierarchical deterministic (HD) wallet derivation
  from one master seed.
- **BIP39:** the mnemonic standard — 12/18/24 words from a
  2048-word list, plus checksum, plus PBKDF2 seed derivation.
- **BIP44 / 49 / 84 / 86:** standard derivation paths for Legacy /
  Nested SegWit / Native SegWit / Taproot.
- **Bloom filter:** a probabilistic set-membership structure for
  very fast lookups (used by Brainflayer for target addresses).
- **Brainwallet:** a wallet whose private key is the hash of a
  human-chosen phrase.
- **Brute force:** systematically trying every candidate in a
  space.
- **BSGS (baby-step giant-step):** an interval-ECDLP algorithm
  using about √width time and memory.
- **Burn address:** an address with no known private key; funds
  sent there are permanently lost.
- **Checksum:** short verification data that filters out wrong
  candidates (4 bytes in WIF; 4–8 bits in BIP39).
- **CSPRNG:** a random generator suitable for cryptography.
- **Derivation path:** the BIP32 index route, e.g.
  `m/84'/0'/0'/0/0`.
- **Directory (key directory):** a site displaying keys per
  "page", computed on request.
- **Dormant wallet:** an address that has not moved in a long
  time; the status says nothing about key strength or ownership.
- **ECDLP:** the elliptic-curve discrete logarithm problem; the
  foundation of Bitcoin's reverse-direction security.
- **ECDSA:** Bitcoin's pre-Taproot signature scheme, using a nonce
  `k` and producing `(r, s)`.
- **Entropy:** the true unpredictability, in bits, of the process
  that created a secret.
- **Front-running / mempool replacement:** a third party copying
  and replacing your unconfirmed transaction with a higher-fee
  one.
- **Hash160:** `RIPEMD160(SHA256(x))`, the hash behind P2PKH
  addresses.
- **Hidden Number Problem:** recovering a secret from many partial
  hints about nonces; solved with lattices.
- **High-S:** a signature with `s` in the upper half of the range;
  a historical malleability issue, not a key leak.
- **Kangaroo (Pollard's lambda):** an interval-ECDLP algorithm for
  a key known to lie in an interval, given its public key.
- **Lattice / LLL / BKZ:** mathematical methods for finding short
  vectors in multi-dimensional grids; used in nonce-bias attacks.
- **Legacy (P2PKH):** the oldest address format, prefix `1`.
- **Low-S:** the `s ≤ n/2` normalization used by modern wallets.
- **Mempool:** the queue of broadcast, unconfirmed transactions.
- **Mersenne Twister (mt19937):** a fast PRNG that is not
  cryptographically secure; the Milk Sad subject.
- **Mnemonic:** see BIP39.
- **MWC1616:** the multiply-with-carry generator behind V8's
  `Math.random()` in the Randstorm era.
- **Nonce (`k`):** the one-time secret in ECDSA signing.
- **P2PKH / P2SH / P2WPKH / P2TR:** the address formats:
  Pay-to-Public-Key-Hash, Pay-to-Script-Hash,
  Pay-to-Witness-Public-Key-Hash, Pay-to-Taproot.
- **Passphrase (BIP39 passphrase):** an optional extra password on
  top of a mnemonic — entirely different from a brainwallet,
  because the mnemonic itself carries strong entropy.
- **Pollard's Rho:** a family of collision algorithms for discrete
  logarithm / factorization problems.
- **Polynonce:** a claimed polynomial/linear relation among nonces
  across many signatures; a scanner label that requires lattice
  proof.
- **Private key:** the secret integer `k` in `[1, n)`.
- **PRNG:** a pseudo-random number generator (not necessarily
  cryptographically secure).
- **Public key:** the curve point `P = k·G`, coordinates (X, Y).
- **Puzzle (Bitcoin Puzzle):** the 2015 public challenge with
  deliberately reduced-range keys per number.
- **R / S / Z:** signature components — `r` from the nonce, `s`
  the signature value, `z` the hash of the signed message.
- **Randstorm:** the 2011–2015 BitcoinJS/JSBN/browser entropy bug
  collection (section 5).
- **RFC6979:** deterministic, safe ECDSA nonce generation.
- **Schnorr (BIP340):** the Taproot signature scheme.
- **secp256k1:** Bitcoin's elliptic curve, `y² = x³ + 7` over a
  prime field, with order `n` and generator `G`.
- **Seed:** the master bytes from which an HD wallet is derived.
- **Stratum:** the miner-to-pool/server mining protocol.
- **Sweeper bot:** a monitoring program that automatically empties
  a weak address the moment it holds funds.
- **Testnet / Regtest / Signet:** Bitcoin test networks with no
  economic value; the correct place for experiments.
- **UTXO:** an unspent transaction output; an address's "balance"
  is the sum of its UTXOs.
- **Vanity address:** an address searched for until it matches a
  desired pattern.
- **WIF:** Wallet Import Format, the Base58Check encoding of a
  private key.
- **Wordlist:** a candidate word/phrase list for dictionary
  testing (e.g. leaked-password corpora).

## 24. Sources

Primary and secondary sources behind this document (accessed
December 2026):

- Unciphered — the Randstorm disclosure publication (Nov 2023)
  and its FAQ; coverage of the same disclosure by Kaspersky Daily,
  Dark Reading, TechTarget, and The Hacker News.
- The Milk Sad disclosure site — milksad.info (CVE-2023-39910
  summary, technical explanation, FAQ); the CVE-2023-39910 entries
  at Tenable / OSV / VulnDB; Zellic's analysis of CSPRNGs and
  Milk Sad.
- Bitcoin Puzzle chronicles — privatekeys.pw (per-number tracker),
  btcpuzzle.info (pool status and range progress),
  writteninbitcoin.com (per-number pages), CoinTribune ("The hunt
  for keys since 2015"), cryptographyserver.online (creator
  transaction history).
- Bitcointalk threads — topic 1306983 (the Puzzle), topic 5454194
  (the solo pool), topic 5147514 (keys.lol and the Large Bitcoin
  Collider).
- Directory analyses — drwx.zip, "The Database of All Bitcoin
  Private Keys Is a Magic Trick"; CryptoNews on keys.lol; Arnaud
  Brousseau's notes on keys.lol; CryptoSlate on keys.lol and the
  LBC.
- Brainwallet research — Ryan Castellucci's DEF CON 23
  presentation (Brainflayer); "The Bitcoin Brain Drain" (Vasek et
  al.); Fast Company coverage; the Spark and Nuri glossaries.
- ECDSA nonce material — ecdsa.com's nonce-reuse explanation; the
  Universitas Scholarium essay "The Number Used Once"; Hidden
  Number Problem algorithm references.
- Tool documentation — the GitHub repositories of BTCRecover,
  Brainflayer, BitCrack, VanitySearch, Kangaroo, KeyHunt,
  CryptoDeepTools, and bitcrackrandomiser.
- Coldcard incident — Coinkite's post-incident review
  (24 November 2026) as republished in full by GCSA's Daily
  Security Insights (25 November 2026), the independent Keylabs
  review referenced therein, and coverage by ETHNews and other
  outlets of the same postmortem (Galaxy Research loss figures
  as cited by the vendor).

## 25. Open questions and unverified claims

- A claim circulating in social-media discussions of this tool
  class described a hardware-wallet leak as involving "leaps of
  one million". Re-checking (December 2026) found that the claim
  maps in substance to a real, primary-documented event: the
  Coldcard seed-generation flaw, confirmed by the vendor's
  postmortem of 24 November 2026 (section 8.5). The specific
  "leaps of one million" detail matches nothing in the primary
  sources and should be treated as a garbled retelling detail,
  not as a mechanism.
- The "500 BTC" claim: no primary evidence found (section 13.4).
- Randstorm's "~48-bit effective entropy" figure comes from
  secondary analyses of specific paths; Unciphered itself stresses
  wide variation by version and era and publishes no single
  number. The robust statement is the order of magnitude: tens of
  bits, not 256.
- Transaction IDs and R values shown in scanner screenshots of
  this tool class were not re-verified one by one against an
  explorer in this round; assessments here are conditional ("if
  genuine, they are verifiable by anyone").
- Prices, puzzle status, and pool statistics are a December 2026
  snapshot and will change; always re-check live trackers before
  quoting them.
