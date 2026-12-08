# Experiment 10 — The brain drain, measured by phrase tier

Run:

```bash
python3 brain_drain.py
```

The measured companion to report section 7. Three lab
brainwallets (`key = SHA256(passphrase)`) are attacked in the
order a real attacker enumerates human habits:

- **Tier 1 — a single dictionary word**, using the 2048-word
  BIP39 list itself as the dictionary: seconds.
- **Tier 2 — a famous quotation**: present verbatim in every
  phrase list ever compiled: effectively instant.
- **Tier 3 — two words from a 200-word common list** (40,000
  pairs): the entire tier is minutes at pure-Python lab speed.

Attackers do this offline, against a precomputed list of every
brainwallet address that ever held funds, at GPU rates — which
is why the DEF CON 23 research (Brainflayer) found nearly every
funded brainwallet already drained. A phrase outside all tiers
(many words of genuine randomness) is no longer a classic
brainwallet; the tiers exist because almost nobody's memorized
phrase is outside them.
