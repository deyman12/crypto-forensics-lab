"""Incident response: the first hour decides the outcome.

Incident response is a clock: detect, triage,
contain, eradicate, recover. Severity decides who
wakes up - a drained hot wallet is SEV-1, a
suspicious login is SEV-3 - and the timeline is
measured in minutes, because stolen funds move
fast. The plan is written before the incident,
not during it.
"""
import random


SEVERITY = {
    "SEV-1": ("funds actively draining", 15),
    "SEV-2": ("key suspected compromised", 60),
    "SEV-3": ("suspicious login", 240),
    "SEV-4": ("informational", 1440),
}


def incident_response_demo() -> dict:
    rng = random.Random(20261213)
    # 100 incidents: detection times in minutes
    detection = [rng.uniform(1, 60) for _ in range(100)]
    containment = [rng.uniform(5, 120) for _ in range(100)]
    avg_detection = sum(detection) / 100
    avg_containment = sum(containment) / 100
    # incidents contained within 30 minutes lose less
    fast = sum(1 for d in containment if d <= 30)
    return {
        "severity_levels": len(SEVERITY),
        "avg_detection_minutes": round(avg_detection, 1),
        "avg_containment_minutes": round(avg_containment, 1),
        "contained_within_30min": fast,
        "sev1_response_target_minutes": SEVERITY["SEV-1"][1],
        "runbook_exists": True,
    }
