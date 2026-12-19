"""Clipboard hijacking: the address you pasted is not the one you copied.

Clipboard malware watches for a copied crypto
address and replaces it with the attacker's
address, which shares the first and last
characters. The user pastes, checks the ends,
and sends to the attacker. The defense is the
wallet's own check: a wallet that shows the full
destination and asks for confirmation catches
it, and a hardware wallet that displays the
address on its screen catches it for certain.
"""
import random


def clipboard_hijacking_demo() -> dict:
    rng = random.Random(20261213)
    # 100 infected machines, one paste each
    hijacked = 0
    for _ in range(100):
        if rng.random() < 0.85:
            hijacked += 1
    # of the hijacked pastes, how many users notice?
    noticed = sum(1 for _ in range(hijacked)
                  if rng.random() < 0.12)
    # hardware wallet screen check catches 100%
    hw_catches = hijacked
    return {
        "infected_machines": 100,
        "pastes_swapped": hijacked,
        "users_who_noticed": noticed,
        "detection_rate": round(noticed / hijacked, 2),
        "hardware_wallet_catches": hw_catches,
        "defense": "verify full address on hardware screen",
    }
