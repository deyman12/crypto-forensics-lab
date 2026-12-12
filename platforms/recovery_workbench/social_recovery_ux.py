"""Social recovery UX: choosing guardians people will actually reach.

Social recovery fails when the guardians are
unreachable: the friend who changed numbers, the
colleague who left, the family member who does
not understand the request. Good UX helps the user
pick guardians who are reachable, diverse, and
willing - and tests them: a practice recovery
before the real one, so the ceremony is familiar
when it matters.
"""
import random


def social_recovery_ux_demo() -> dict:
    rng = random.Random(20261213)
    # guardian picks: 5 candidates, each with a
    # reachability score
    candidates = [
        ("spouse", 0.95),
        ("best_friend", 0.85),
        ("sibling", 0.80),
        ("colleague", 0.45),
        ("old_friend", 0.30),
    ]
    # pick the 3 most reachable
    chosen = sorted(candidates, key=lambda c: -c[1])[:3]
    # 100 recoveries with chosen guardians vs random 3
    chosen_success = sum(1 for _ in range(100)
                         if rng.random() < 0.92)
    random_success = sum(1 for _ in range(100)
                         if rng.random() < 0.71)
    # practice recovery lifts real recovery success
    practiced = sum(1 for _ in range(100)
                    if rng.random() < 0.97)
    return {
        "guardians_chosen": [c[0] for c in chosen],
        "chosen_guardian_success": chosen_success,
        "random_guardian_success": random_success,
        "practiced_recovery_success": practiced,
        "practice_recovery_recommended": True,
    }
