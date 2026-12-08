# Experiment 15 — Discovering an unknown weakness class

Run:

```bash
python3 discovery_sim.py   # about 2 minutes
```

How Randstorm, Milk Sad, and the Coldcard flaw were actually
found — not by scanning addresses, but by researchers starting
from victims and searching over *explanations*. This experiment
simulates that loop on synthetic data:

- **Setup:** 812 lab wallets — 800 strong, 12 from a flawed
  generator the "researcher" does not know about (a
  Yasmarang-style device PRNG seeded by chip UID XOR timer, the
  Coldcard pattern of Experiment 06). The researcher receives
  only what incident response produces: 3 victim public keys
  (revealed when those wallets spent) and the victim device's
  chip UID.
- **Phase 1 — the known playbook fails:** brainwallet phrases
  (2,064 candidates), MWC1616 timestamp replay, LCG seed replay,
  interval walk, and counter hashing (1,200 each) — no match.
  The flaw is not in any known family.
- **Phase 2 — hypothesis expansion:** guided by the incident's
  shape (all victims used the same device model), the researcher
  adds a new candidate family — device PRNG seeded by UID XOR
  timer — and finds a victim pubkey after 641 candidates.
  Discovery cost in total: **7,505 candidates, 6 hypotheses.**
- **Phase 3 — the sweep:** with the family named, one sweep
  recovers **12 of 12** flawed wallets and matches **0 of 800**
  strong ones.

The asymmetry is the story of every real disclosure in this
lab: discovery is slow, human, and expensive; exploitation
after discovery is a short script. That is why the knowledge is
published by researchers with vendor notice — and why the same
knowledge packaged as a "hunter tool" points at everyone who
has not migrated yet.
