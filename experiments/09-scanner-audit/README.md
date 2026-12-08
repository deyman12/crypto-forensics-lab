# Experiment 09 — Auditing the vulnerability scanner

Run:

```bash
python3 scanner_audit.py
```

The companion to report section 14. Three lab keys are signed and
then scanned with an *honest* classifier:

- **Case A — nonce reuse:** two signatures share one nonce.
  Verdict CRITICAL, and the scanner proves it by actually
  recovering the private key and verifying it against the key —
  the standard any real "reused R" finding can be held to,
  because the underlying data is public.
- **Case B — high-S only:** valid signatures in their `(r, n−s)`
  twin form. Verdict INFO. High-S is a historical malleability
  property, not a key leak — tools that print it in the same red
  as nonce reuse are inflating their findings.
- **Case C — clean:** deterministic distinct nonces, low-S.
  Verdict OK.

Calibration rule this experiment encodes: **CRITICAL must come
with a recovered key; "possible polynonce leak" without a lattice
construction and its reduction result is marketing.** Use it to
grade any scanner's output, including the ones bundled in
hunter suites.
