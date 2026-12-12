"""Wallet threat modeling: STRIDE applied to a wallet.

Threat modeling asks what can go wrong before it
does: STRIDE categories - spoofing, tampering,
repudiation, information disclosure, denial of
service, elevation of privilege - each mapped to
wallet assets (seed, keys, approvals, UI). Risks
are scored by likelihood and impact, and the top
risks get mitigations first. A model nobody
updates is decoration; this one is re-scored when
the wallet gains a feature.
"""
import random


THREATS = [
    ("spoofing_dapp", "spoofing", 0.4, 0.9),
    ("tampered_address", "tampering", 0.3, 1.0),
    ("seed_exfiltration", "information_disclosure", 0.2, 1.0),
    ("approval_drain", "elevation_of_privilege", 0.5, 0.9),
    ("node_outage", "denial_of_service", 0.6, 0.3),
    ("fake_firmware", "tampering", 0.1, 1.0),
]


def wallet_threat_modeling_demo() -> dict:
    rng = random.Random(20261213)
    scored = []
    for name, category, likelihood, impact in THREATS:
        # likelihood drifts with new evidence
        adjusted = likelihood * rng.uniform(0.8, 1.2)
        risk = round(adjusted * impact, 3)
        scored.append({"threat": name, "category": category,
                       "risk": risk})
    scored.sort(key=lambda t: -t["risk"])
    top = scored[0]
    mitigated = 0
    for threat in scored:
        # mitigations cut the top three risks by half
        if threat["risk"] >= 0.3:
            mitigated += 1
    return {
        "threats_modeled": len(THREATS),
        "categories": sorted({t[1] for t in THREATS}),
        "top_risk": top["threat"],
        "top_risk_score": top["risk"],
        "risks_above_threshold": mitigated,
        "model_reviewed": "on every feature change",
    }
