"""Discreet log contracts: oracle-settled bets, privately.

A DLC locks funds in a 2-of-2 between two parties, with
one pre-signed contract execution transaction per
outcome. Each CET is adaptor-encrypted to the oracle's
announced nonce point for that outcome: when the oracle
attests by publishing its signature scalar for the true
outcome, only that CET's adaptor secret is revealed and
only that CET can be completed. The oracle never learns
the contract exists, cannot settle a different outcome
than it attests, and the losing CETs stay unspendable
forever. Built on the adaptor signatures of Round 44.
"""
import hashlib

from labcore.crypto import N, point_add, point_mul

from platforms.signature_forensics.round_044.adaptor import complete, extract, pre_sign, \
    verify_pre_signature, verify_signature


def oracle_announce(oracle_secret: int, event_id: str,
                    outcomes: list, nonce: int) -> dict:
    """Oracle publishes R = kG and, per outcome, the
    adaptor point T_outcome = H(R || outcome) style
    commitment the CETs encrypt to. Here T is derived
    from the oracle nonce scalar and outcome hash so
    attestation can reveal its discrete log."""
    r_point = point_mul(nonce)
    adaptor_points = {}
    for outcome in outcomes:
        t = _outcome_secret(nonce, event_id, outcome)
        adaptor_points[outcome] = point_mul(t)
    return {"r_point": r_point,
            "adaptor_points": adaptor_points,
            "event_id": event_id, "outcomes": outcomes}


def _outcome_secret(nonce: int, event_id: str,
                    outcome: str) -> int:
    digest = hashlib.sha256(
        nonce.to_bytes(32, "big") + event_id.encode()
        + outcome.encode()).digest()
    return int.from_bytes(digest, "big") % N


def build_cets(alice_secret: int, announcement: dict,
               payouts: dict) -> dict:
    """One adaptor pre-signature per outcome, encrypting
    Alice's CET signature to that outcome's adaptor
    point. Payouts ride in the signed message."""
    cets = {}
    for outcome, adaptor_point in \
            announcement["adaptor_points"].items():
        message = f"CET {announcement['event_id']} " \
                  f"{outcome} pays {payouts[outcome]}"
        r_point, s_pre = pre_sign(
            alice_secret, message.encode(), adaptor_point,
            k=1000 + len(outcome))
        cets[outcome] = {"message": message,
                         "r_point": r_point, "s_pre": s_pre}
    return cets


def oracle_attest(nonce: int, event_id: str,
                  outcome: str) -> int:
    return _outcome_secret(nonce, event_id, outcome)


def dlc_demo() -> dict:
    oracle_secret, nonce = 0x0ACE, 777
    outcomes = ["heads", "tails"]
    announcement = oracle_announce(
        oracle_secret, "coin-flip-1", outcomes, nonce)
    alice_secret = 0xA11CE
    alice_pub = point_mul(alice_secret)
    payouts = {"heads": "alice 100", "tails": "bob 100"}
    cets = build_cets(alice_secret, announcement, payouts)
    pre_ok = all(
        verify_pre_signature(
            alice_pub, cets[o]["message"].encode(),
            cets[o]["r_point"], cets[o]["s_pre"],
            announcement["adaptor_points"][o])
        for o in outcomes)
    # oracle attests heads
    attestation = oracle_attest(nonce, "coin-flip-1", "heads")
    cet = cets["heads"]
    s_final = complete(cet["s_pre"], attestation)
    heads_valid = verify_signature(
        alice_pub, cet["message"].encode(),
        point_add(cet["r_point"],
                  announcement["adaptor_points"]["heads"]),
        s_final)
    # the same attestation cannot complete tails
    tails = cets["tails"]
    s_tails = complete(tails["s_pre"], attestation)
    tails_valid = verify_signature(
        alice_pub, tails["message"].encode(),
        point_add(tails["r_point"],
                  announcement["adaptor_points"]["tails"]),
        s_tails)
    return {
        "pre_signatures_verify": pre_ok,
        "attested_cet_completes": heads_valid,
        "unattested_cet_stuck": not tails_valid,
        "outcomes": len(outcomes),
    }
