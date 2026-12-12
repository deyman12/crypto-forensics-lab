"""Seed phrase security: where twelve words actually leak.

A seed phrase is 128 bits of entropy written in
words - and it leaks through the most ordinary
channels: a photo in the camera roll, a note in
the cloud, a screenshot sent to support, a
keylogger on the computer where it was typed.
This module scores storage choices against the
attack vectors that actually steal seeds, and
shows why the paper in a drawer beats the photo
in the phone.
"""
import random


STORAGE = [
    ("paper_in_drawer", 0.02, 0.01),
    ("metal_plate", 0.01, 0.005),
    ("photo_on_phone", 0.35, 0.25),
    ("cloud_note", 0.45, 0.30),
    ("typed_into_computer", 0.30, 0.20),
]


def seed_phrase_security_demo() -> dict:
    rng = random.Random(20261213)
    results = {}
    for name, theft_rate, loss_rate in STORAGE:
        # 1000 users over 5 years
        stolen = sum(1 for _ in range(1000)
                     if rng.random() < theft_rate)
        lost = sum(1 for _ in range(1000)
                   if rng.random() < loss_rate)
        results[name] = {
            "stolen_per_1000": stolen,
            "lost_per_1000": lost,
        }
    best = min(results, key=lambda m: results[m]["stolen_per_1000"] +
               results[m]["lost_per_1000"])
    return {
        "entropy_bits": 128,
        "storage_options": results,
        "safest_storage": best,
        "worst_storage": max(
            results, key=lambda m: results[m]["stolen_per_1000"]),
        "never_photograph_seed": True,
    }
