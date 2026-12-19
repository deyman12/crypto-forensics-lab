"""Wallet security audits: a self-check that scores the wallet's hygiene.

A wallet audit is a checklist, not a pentest:
seed stored offline, firmware current, no
unlimited approvals, recovery tested, no keys in
cloud notes. Each check passes or fails, and the
score tells the user where the next hour of
security work should go. Audits are only useful
when repeated - a wallet that scored 100 last year
may score 60 today after a year of approvals.
"""
import random


CHECKS = [
    ("seed_stored_offline", 20),
    ("firmware_current", 15),
    ("no_unlimited_approvals", 15),
    ("recovery_tested_this_year", 20),
    ("no_keys_in_cloud_notes", 15),
    ("hardware_wallet_for_large_amounts", 15),
]


def wallet_security_audits_demo() -> dict:
    rng = random.Random(20261213)
    # a typical user: 4 of 6 checks pass
    results = {}
    score = 0
    for name, weight in CHECKS:
        passed = rng.random() < 0.66
        results[name] = passed
        if passed:
            score += weight
    failed = [name for name, passed in results.items()
              if not passed]
    return {
        "checks": len(CHECKS),
        "checks_passed": sum(results.values()),
        "score": score,
        "max_score": 100,
        "failed_checks": failed,
        "grade": "A" if score >= 90 else
                 "B" if score >= 70 else
                 "C" if score >= 50 else "F",
    }
