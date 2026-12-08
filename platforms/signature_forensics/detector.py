"""Evidence-based signature analysis.

Severity follows Experiment 09's calibration rule: CRITICAL is
issued only with a recovered, verified key. Suspicion alone is
reported as a note, never as a finding.
"""
from labcore.crypto import N, address_of, recover_from_nonce_reuse


def analyze_case(case: dict) -> dict:
    sigs = case["sigs"]
    findings = []
    recovered = None
    by_r = {}
    for r, s, z in sigs:
        by_r.setdefault(r, []).append((s, z))
    for r, group in by_r.items():
        if len(group) > 1:
            (s1, z1), (s2, z2) = group[0], group[1]
            for cand_s1, cand_s2 in ((s1, s2), (N - s1, s2), (s1, N - s2)):
                try:
                    _, d = recover_from_nonce_reuse(r, cand_s1, cand_s2, z1, z2)
                except Exception:
                    continue
                if address_of(d) == address_of(case["priv"]):
                    recovered = d
                    break
            if recovered is not None:
                findings.append(("CRITICAL", "nonce reuse; key recovered and verified"))
                break
    high_s = sum(1 for _, s, _ in sigs if s > N // 2)
    if high_s and recovered is None:
        findings.append(("INFO", f"{high_s} high-S signature(s); malleability only"))
    if not findings:
        findings.append(("OK", "no exact-evidence finding"))
    return {"kind": case["kind"], "findings": findings,
            "recovered": recovered is not None}
