# Experiment 02 — ECDSA nonce-reuse auditor

Run:

```bash
python3 auditor.py
```

The lab signs two messages with its OWN synthetic key while
deliberately reusing one nonce `k` — the mistake behind the Sony PS3
key recovery (2010) and the Android wallet thefts (2013).

The auditor then works from the signatures alone:

- both signatures carry the same `r`, because `r` depends only on `k`
- `k = (z1 - z2) * (s1 - s2)^-1 mod n`
- `d = (s1*k - z1) * r^-1 mod n`
- the recovered key is verified by re-deriving the lab's address

No search, no brute force — two equations, two unknowns.
This is the real mathematics behind the "Reused R Calculator"
feature advertised by hunter tools, demonstrated here on a key
the lab owns.
