"""Wallet accessibility: wallets for everyone, not just power users.

Accessibility in wallets is a safety feature, not
a nicety: a user who cannot read the confirmation
screen cannot verify what they are signing. This
module audits a wallet against WCAG-style checks:
screen reader labels on every action, contrast
ratios, font scaling, keyboard navigation, and no
security-critical information conveyed by color
alone.
"""
import random


CHECKS = [
    ("screen_reader_labels", True),
    ("contrast_ratio_4_5", True),
    ("font_scaling_200pct", True),
    ("keyboard_navigation", False),
    ("no_color_only_security_info", True),
    ("focus_indicators", False),
]


def wallet_accessibility_demo() -> dict:
    rng = random.Random(20261213)
    # 100 users with accessibility needs attempt the
    # five core tasks with assistive technology
    tasks = ["create", "receive", "send", "backup",
             "recover"]
    results = {}
    for task in tasks:
        rate = 0.85 if task in ("create", "receive") else 0.60
        results[task] = sum(1 for _ in range(100)
                            if rng.random() < rate)
    passed = sum(1 for _, ok in CHECKS if ok)
    return {
        "checks": len(CHECKS),
        "checks_passed": passed,
        "failed_checks": [name for name, ok in CHECKS
                          if not ok],
        "task_success": results,
        "worst_task": min(results, key=results.get),
        "wcag_level": "AA" if passed >= 5 else "A",
    }
