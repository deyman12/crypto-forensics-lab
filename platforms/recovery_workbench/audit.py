"""Own-signature audit: exact nonce-reuse detection only."""
from platforms.signature_forensics.detector import analyze_case


def audit_signatures(priv: int, sigs) -> dict:
    """sigs: [(r, s, z), ...] belonging to the operator's own key."""
    return analyze_case({"kind": "own", "priv": priv, "sigs": list(sigs)})
