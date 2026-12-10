"""Detector evaluation against corpus ground truth."""
from .detector import analyze_case


CRITICAL_KINDS = ("reuse", "small-nonce", "leaked-msb",
                  "polynonce")


def evaluate(corpus) -> dict:
    """Ground truth: a case is positive when its key is
    recoverable in principle (nonce reuse, or small/biased
    nonces with enough signatures for the HNP stage)."""
    tp = fp = fn = tn = 0
    per_kind = {}
    for case in corpus:
        result = analyze_case(case)
        critical = any(sev == "CRITICAL" for sev, _ in result["findings"])
        actual = case["kind"] in CRITICAL_KINDS
        per_kind.setdefault(case["kind"], {"n": 0, "critical": 0})
        per_kind[case["kind"]]["n"] += 1
        per_kind[case["kind"]]["critical"] += int(critical)
        if critical and actual:
            tp += 1
        elif critical and not actual:
            fp += 1
        elif not critical and actual:
            fn += 1
        else:
            tn += 1
    precision = tp / (tp + fp) if tp + fp else 1.0
    recall = tp / (tp + fn) if tp + fn else 1.0
    return {"tp": tp, "fp": fp, "fn": fn, "tn": tn,
            "precision": precision, "recall": recall, "per_kind": per_kind}
