# Experiment 11 — Vanity address cost, measured

Run:

```bash
python3 vanity_lab.py
```

The measured companion to report section 13.1. A deterministic
key stream (SHA-256 of a counter, so runs are reproducible) is
filtered for addresses matching a pattern after the leading `1`:

- 1 pattern character: theory ~58 tries.
- 2 pattern characters: theory ~58² = 3,364 tries.

The script records the lab's actual keys/second and extrapolates
lengths 3–8 from the *measured* rate. Two lessons:

- The ×58-per-character law binds everyone equally — vanity is a
  legitimate, if expensive, filtering game at short lengths.
- The safe construction is generate-full-entropy-then-filter, as
  here. The catastrophic construction is seed-small-then-expand —
  the Profanity failure (report section 8.4), where a vanity
  tool's whole reachable space was ~2^32.
