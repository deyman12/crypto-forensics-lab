#!/usr/bin/env python3
"""Experiment 09 - Auditing the vulnerability scanner.

Report section 14 explains how to read scanner output critically.
This experiment builds the three canonical cases on the lab's own
keys and classifies them with an honest scanner:

  Case A - nonce reuse: two signatures share one k (same r).
           Verdict: CRITICAL, and the key is *recovered*, not
           just flagged - proof, not adjectives.
  Case B - high-S only: signatures are valid but use s in the
           upper half (the (r, n-s) twin). No repeated r.
           Verdict: INFO - historical malleability, NOT a key
           leak, whatever a hype scanner prints next to it.
  Case C - clean deterministic signing: distinct nonces, low-S.
           Verdict: OK.

The lesson is calibration: a scanner earns trust when its
CRITICAL means 'here is the recovered key' and its INFO stays
INFO. All keys and signatures are the lab's own, created here.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
from secp256k1_lab import (N, ecdsa_sign, p2pkh_address,  # noqa: E402
                           recover_from_nonce_reuse)


def z_of(text):
    return int.from_bytes(hashlib.sha256(text.encode()).digest(), "big") % N


def honest_scan(name, priv, sigs):
    """sigs: list of (r, s, z). Returns findings with severities."""
    findings = []
    by_r = {}
    for r, s, z in sigs:
        by_r.setdefault(r, []).append((s, z))
    recovered = None
    for r, group in by_r.items():
        if len(group) > 1:
            (s1, z1), (s2, z2) = group[0], group[1]
            k, d = recover_from_nonce_reuse(r, s1, s2, z1, z2)
            if d == priv:
                recovered = d
                findings.append(("CRITICAL", f"nonce reuse at r={hex(r)[:14]}... "
                                             f"- private key RECOVERED and verified"))
    high_s = sum(1 for _, s, _ in sigs if s > N // 2)
    if high_s:
        findings.append(("INFO", f"{high_s} high-S signature(s) - malleability "
                                 f"history only, not a key leak"))
    if not findings:
        findings.append(("OK", "no nonce reuse, all low-S"))
    print(f"{name}: {p2pkh_address(priv)}")
    for sev, msg in findings:
        print(f"  [{sev}] {msg}")
    return findings


def main():
    priv_a = 0xA11CE
    z1, z2 = z_of("lab tx A1"), z_of("lab tx A2")
    r1, s1 = ecdsa_sign(priv_a, z1, 424242)
    r2, s2 = ecdsa_sign(priv_a, z2, 424242)  # same k -> same r
    assert r1 == r2
    if s1 > N // 2:  # normalize both to low-S (flipping both = nonce -k, key recovery unchanged)
        s1, s2 = N - s1, N - s2
    honest_scan("Case A (nonce reuse)", priv_a, [(r1, s1, z1), (r2, s2, z2)])

    priv_b = 0xB0B
    sigs_b = []
    for i in range(3):
        r, s = ecdsa_sign(priv_b, z_of(f"lab tx B{i}"), 1000 + i)
        s = s if s > N // 2 else N - s  # force the high-S twin
        sigs_b.append((r, s, z_of(f"lab tx B{i}")))
    honest_scan("Case B (high-S only)", priv_b, sigs_b)

    priv_c = 0xCAFE
    sigs_c = []
    for i in range(3):
        # deterministic distinct nonces, low-S enforced
        k = int.from_bytes(hashlib.sha256(
            priv_c.to_bytes(32, "big") + bytes([i])).digest(), "big") % (N - 1) + 1
        r, s = ecdsa_sign(priv_c, z_of(f"lab tx C{i}"), k)
        if s > N // 2:
            s = N - s
        sigs_c.append((r, s, z_of(f"lab tx C{i}")))
    honest_scan("Case C (clean)", priv_c, sigs_c)

    print("\nCalibration rule: CRITICAL must come with a recovered key;")
    print("high-S is a footnote; 'possible leak' without a lattice")
    print("construction is marketing. Demand the proof artifact.")


if __name__ == "__main__":
    main()
