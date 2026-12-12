"""Wallet insurance: pooling risk the way insurers do.

Wallet insurance covers theft and smart-contract
failure up to a limit, for a premium priced on the
wallet's risk: hot wallets cost more than cold
ones, unlimited approvals cost more than clean
ones. Claims are paid only for covered events -
user error and phishing are usually excluded,
which is where most losses actually happen. The
honest finding is that insurance helps with
contract risk and barely helps with the common
losses.
"""
import random


def wallet_insurance_demo() -> dict:
    rng = random.Random(20261213)
    coverage_usd = 100000
    # premium: 2% of coverage per year for a clean
    # wallet, 5% for a risky one
    premium_clean = coverage_usd * 0.02
    premium_risky = coverage_usd * 0.05
    # 100 claims: 40 covered (contract failure, theft),
    # 60 excluded (phishing, user error)
    claims = 100
    covered = sum(1 for _ in range(claims)
                  if rng.random() < 0.40)
    excluded = claims - covered
    # payout: covered claims pay 80% of the loss on
    # average after deductibles
    avg_loss = 50000
    payout = covered * avg_loss * 0.80
    premiums_collected = 1000 * premium_clean
    return {
        "coverage_usd": coverage_usd,
        "premium_clean_usd_per_year": premium_clean,
        "premium_risky_usd_per_year": premium_risky,
        "claims": claims,
        "claims_covered": covered,
        "claims_excluded": excluded,
        "total_payout_usd": round(payout, 2),
        "premiums_collected_usd": premiums_collected,
        "insurer_profitable": premiums_collected > payout,
    }
