"""Phishing defense: catching lookalike domains before the user signs.

Phishing wallets and dApps win by looking almost
right: a homoglyph, a swapped letter, a subdomain
that reads like the real thing. Defense is
layered: an allowlist of known-good domains, edit
distance against that list, and a warning when a
new domain is close to a known one but not on it.
No detector is perfect, so the last layer is the
user confirming the address on the device.
"""
import difflib


LEGITIMATE = [
    "app.uniswap.org",
    "opensea.io",
    "etherscan.io",
    "metamask.io",
    "ledger.com",
]


def _similarity(a: str, b: str) -> float:
    return difflib.SequenceMatcher(None, a, b).ratio()


def phishing_defense_demo() -> dict:
    candidates = [
        ("app.uniswap.org", True),
        ("app.uniswop.org", False),
        ("opensea.io", True),
        ("opensea-sea.io", False),
        ("etherscan.io", True),
        ("etherscan.com", False),
        ("metamask.io", True),
        ("metamask-app.io", False),
        ("ledger.com", True),
        ("ledger-wallet.com", False),
    ]
    flagged = 0
    missed = 0
    false_alarms = 0
    for domain, legitimate in candidates:
        if legitimate:
            if domain not in LEGITIMATE:
                false_alarms += 1
            continue
        best = max(_similarity(domain, legit)
                   for legit in LEGITIMATE)
        if best > 0.7:
            flagged += 1
        else:
            missed += 1
    return {
        "domains_checked": len(candidates),
        "phishing_flagged": flagged,
        "phishing_missed": missed,
        "false_alarms": false_alarms,
        "similarity_threshold": 0.7,
        "defense_layers": ["allowlist", "similarity",
                           "on-device confirmation"],
    }
