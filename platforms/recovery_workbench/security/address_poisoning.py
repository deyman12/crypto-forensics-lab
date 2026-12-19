"""Address poisoning: the lookalike in the history.

Address poisoning sends dust from an address that
shares the first and last characters of a real
counterparty, so the victim copies the poisoned
address from their history instead of the real
one. The defense is simple and mechanical: never
copy an address from transaction history, always
from the address book, and check the full address
- not just the first and last four characters.
"""
import random


def address_poisoning_demo() -> dict:
    rng = random.Random(20261213)
    # 100 users, each with 10 recent counterparties
    victims = 0
    for _ in range(100):
        # poisoned address matches first 4 and last 4
        # characters of a real counterparty
        if rng.random() < 0.18:
            victims += 1
    # users who check the full address are safe
    full_check_users = 40
    full_check_victims = 0
    # users who only check first/last 4 chars
    partial_check_victims = victims
    return {
        "users": 100,
        "poisoned_users": victims,
        "full_address_check_users": full_check_users,
        "full_check_victims": full_check_victims,
        "partial_check_victims": partial_check_victims,
        "defense": "copy from address book, check full address",
    }
