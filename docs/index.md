---
layout: default
title: Crypto Forensics Lab
---

# Crypto Forensics Lab

How Bitcoin wallets actually get compromised — and why normal
wallets do not.

Nobody breaks Bitcoin's cryptography. Every real-world "found
wallet" came from a **collapsed search space**: a deliberately
tiny puzzle key, a human-chosen brainwallet passphrase, a
broken random number generator, or a leaked signing nonce.
Never from guessing a normal 256-bit key. This lab proves
that claim by rebuilding every one of those failure modes —
synthetically, offline, and with measured numbers.

> **New here?** Start with the [Usage Guide](usage.md). It is
> the page this site is organized around: installation, the
> unified CLI, runtimes, and troubleshooting.

## Contents

<div class="cards">
  <a class="card" href="usage.html">
    <span class="card-title">Usage Guide</span>
    <span class="card-desc">Install, run, test — the complete operator's manual for the lab.</span>
  </a>
  <a class="card" href="architecture.html">
    <span class="card-title">Architecture</span>
    <span class="card-desc">How tools, experiments, labcore, and the five platforms fit together.</span>
  </a>
  <a class="card" href="experiments/">
    <span class="card-title">Experiments 00–16</span>
    <span class="card-desc">Every experiment in detail: what it proves, how it works, what it measured.</span>
  </a>
  <a class="card" href="platforms.html">
    <span class="card-title">Flagship Platforms</span>
    <span class="card-desc">Five deep research platforms: forensics, entropy, intervals, recovery, economics.</span>
  </a>
  <a class="card" href="modules.html">
    <span class="card-title">Module Index</span>
    <span class="card-desc">Every module in the lab: what it does, its measured numbers, and where it is documented.</span>
  </a>
  <a class="card" href="research-report.html">
    <span class="card-title">Technical Reference</span>
    <span class="card-desc">Weak-wallet hunting as a field: cases, tools, pools, and the primary sources.</span>
  </a>
  <a class="card" href="tools.html">
    <span class="card-title">Production Tools</span>
    <span class="card-desc">53 standalone offline tools graduated from the lab: recovery, signing, inspection, encryption.</span>
  </a>
  <a class="card" href="limitations.html">
    <span class="card-title">Limitations &amp; Scope</span>
    <span class="card-desc">What the lab refuses to do, where its models stop, and its published corrections.</span>
  </a>
</div>

## The shape of the evidence

```mermaid
flowchart LR
    A["Uniform 256-bit key<br/>2^256 possibilities"] -->|"guessing"| B["~10^21 years<br/>at 150 billion keys/s"]
    C["Collapsed space<br/>weak PRNG · brainwallet<br/>nonce leak · puzzle range"] -->|"the same tools"| D["Seconds to hours"]
    style B fill:#f8d7da,stroke:#b02a37
    style D fill:#d1e7dd,stroke:#146c43
```

The whole lab is an elaboration of that diagram: seventeen
experiments and five platforms measuring exactly where the
boundary between the two boxes sits.

## Quickstart

```bash
git clone https://github.com/deyman12/crypto-forensics-lab.git
cd crypto-forensics-lab
python3 main.py doctor     # verify the lab
python3 main.py run 00     # the keyspace math, instantly
python3 main.py suite quick
```

## Reading paths

- **"I want to run things."** → [Usage Guide](usage.md),
  then the [experiment pages](experiments/index.md) for
  whichever entry you run.
- **"I want to understand the field."** → the
  [Technical Reference](research-report.md), then
  [Limitations & Scope](limitations.md) for the caveats.
- **"I want to extend the code."** →
  [Architecture](architecture.md), then the
  [platform module maps](platforms.md).
- **"I want to check the claims."** → every experiment page
  lists its measured results and its files; the test suite
  (`python3 tests/test_lab.py`) re-derives them.
