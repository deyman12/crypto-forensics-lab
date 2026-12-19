"""Evidence-based signature analysis.

Severity follows Experiment 09's calibration rule: CRITICAL is
issued only with a recovered, verified key. Suspicion alone is
reported as a note, never as a finding.

Detector v2 (Round 15) adds an HNP screening stage: a case with
at least four signatures and no reuse finding is tested for
small/biased nonces with the fast incremental LLL. In Round 11
this stage was impractical inside a detector (13 s per attempt
with the naive LLL, and small-nonce cases were reported OK);
at ~0.4 s per attempt it belongs in the pipeline. The
calibration rule is unchanged - the HNP stage only speaks
when it produces a verified key.

Detector v4 (Round 22) adds the unknown-bound ladder as the
final stage: cases whose bias bound is not the screening
bound (2^160) are retried across the 16-bit ladder, plain and
shifted, until a verified key appears. This is the stage
that catches real-world cases, which never announce their
bound.

Detector v5 (Round 36) folds in the Round 35 findings: a
polynonce screening stage (exact linear algebra, runs before
the lattice stages) and a MuSig2 partial-signature reuse
analysis for session cases. Same calibration rule.
"""
from labcore.crypto import N, address_of, recover_from_nonce_reuse

from platforms.signature_forensics.round_014.fastlattice import lll_fast, recover_fast
from platforms.signature_forensics.round_013.leak import build_shifted_lattice, extract_from_pairs, shift_signatures

HNP_BOUND = 2 ** 160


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
    if recovered is None and len(sigs) >= 3:
        # Detector v5 (Round 36): polynonce screening.
        # Polynomial-progression nonces surrender the key to
        # a linear solve; try it before any lattice work.
        from labcore.crypto import pub_of

        from platforms.signature_forensics.round_035.polynonce import screen
        _kind, candidate = screen(sigs, pub_of(case["priv"]))
        if candidate is not None:
            recovered = candidate
            findings.append(("CRITICAL",
                             f"polynonce ({_kind} progression); "
                             "key recovered and verified"))
    if recovered is None and len(sigs) >= 4:
        try:
            candidate = recover_fast(sigs, HNP_BOUND)
        except Exception:
            candidate = None
        if candidate is not None and \
                address_of(candidate) == address_of(case["priv"]):
            recovered = candidate
            findings.append(("CRITICAL",
                             "small/biased nonce (HNP); key recovered and verified"))
    if recovered is None and "known" in case:
        # Detector v3 (Round 20): known-MSB leakage screening.
        # Side-channel cases carry the leaked nonce tops; the
        # shifted HNP instance is solved with the fast LLL.
        try:
            pairs = shift_signatures(sigs, case["known"])
            bound = 2 ** 160
            reduced = lll_fast(build_shifted_lattice(pairs, bound))
            candidate = extract_from_pairs(reduced, pairs, bound)
        except Exception:
            candidate = None
        if candidate is not None and \
                address_of(candidate) == address_of(case["priv"]):
            recovered = candidate
            findings.append(("CRITICAL",
                             "known-MSB nonce leakage (HNP); key recovered and verified"))
    if recovered is None and len(sigs) >= 5:
        # Detector v4 (Round 22): unknown-bound ladder. Real
        # cases do not announce their bias bound; when the
        # fixed-bound stages miss, climb the ladder (and, for
        # leaked cases, the shifted ladder) until a verified
        # key appears or the ladder runs out.
        from platforms.signature_forensics.round_021.unknown_bound import LADDER, recover_unknown_bound
        target = address_of(case["priv"])
        candidate, _bits = recover_unknown_bound(sigs, target)
        if candidate is None and "known" in case:
            try:
                pairs = shift_signatures(sigs, case["known"])
                for bits in LADDER:
                    bound = 2 ** bits
                    reduced = lll_fast(build_shifted_lattice(pairs, bound))
                    candidate = extract_from_pairs(reduced, pairs, bound)
                    if candidate is not None and \
                            address_of(candidate) == target:
                        break
                    candidate = None
            except Exception:
                candidate = None
        if candidate is not None and address_of(candidate) == target:
            recovered = candidate
            findings.append(("CRITICAL",
                             "biased nonce, bound unknown (HNP ladder); "
                             "key recovered and verified"))
    high_s = sum(1 for _, s, _ in sigs if s > N // 2)
    if high_s and recovered is None:
        findings.append(("INFO", f"{high_s} high-S signature(s); malleability only"))
    if not findings:
        findings.append(("OK", "no exact-evidence finding"))
    return {"kind": case["kind"], "findings": findings,
            "recovered": recovered is not None}


def analyze_musig2_sessions(sessions, pubkeys, victim_pk) -> dict:
    """Detector v5: MuSig2 partial-signature reuse.
    sessions: [(psig, aggnonce, msg), ...] from one signer.
    CRITICAL only when three or more sessions share one
    secnonce and the extracted key verifies."""
    from .musig2 import extract_from_reused_nonce, individual_pk
    key = extract_from_reused_nonce(sessions, pubkeys, victim_pk)
    if key is not None and individual_pk(key) == victim_pk:
        return {"findings": [("CRITICAL",
                              "MuSig2 secnonce reused across "
                              "3+ sessions; key recovered and "
                              "verified")],
                "recovered": True}
    return {"findings": [("OK", "no exact-evidence finding")],
            "recovered": False}
