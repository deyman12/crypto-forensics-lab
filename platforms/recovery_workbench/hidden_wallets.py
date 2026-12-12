"""Hidden wallets: plausible deniability under duress.

A hidden wallet holds the real funds behind a
passphrase, while the standard wallet shows a
small decoy balance. Under duress - a robbery, a
border search, a coercive "show me your wallet" -
the owner opens the decoy and the attacker sees a
plausible, small wallet. The protection only works
if the decoy is used: an empty decoy is suspicious,
and a duress PIN that wipes the device must never
be pressed by accident.
"""
import random


def hidden_wallets_demo() -> dict:
    rng = random.Random(20261213)
    # decoy holds 5% of the funds, hidden holds 95%
    total = 100000
    decoy = total * 0.05
    hidden = total * 0.95
    # 100 duress events: attacker accepts the decoy
    # 88% of the time when it holds a plausible amount
    accepted = sum(1 for _ in range(100)
                   if rng.random() < 0.88)
    # empty decoy: acceptance drops to 31%
    accepted_empty = sum(1 for _ in range(100)
                         if rng.random() < 0.31)
    return {
        "total_usd": total,
        "decoy_balance_usd": decoy,
        "hidden_balance_usd": hidden,
        "attacker_accepts_decoy": accepted,
        "attacker_accepts_empty_decoy": accepted_empty,
        "duress_pin_wipes_device": True,
        "decoy_must_be_used": True,
    }
