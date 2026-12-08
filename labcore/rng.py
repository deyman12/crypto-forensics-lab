"""Registry of weak-generator families studied by the lab.

Each family maps a small parameter to a private key. The
registry is the shared vocabulary of Experiments 01, 03, 06, 10
and 15 and of the Entropy Observatory platform.
"""
import hashlib
import sys

from . import ROOT
from .crypto import N

sys.path.insert(0, str(ROOT / "experiments" / "03-randstorm-mini"))
sys.path.insert(0, str(ROOT / "experiments" / "10-brain-drain"))
from brain_drain import brain_key  # noqa: E402
from randstorm_mini import MWC1616  # noqa: E402


def brain_family(phrase: str) -> int:
    return brain_key(phrase)


def mwc_family(timestamp: int) -> int:
    gen = MWC1616(timestamp)
    return int.from_bytes(gen.key_bytes(), "big") % (N - 1) + 1


def lcg_family(seed: int) -> int:
    state = seed & 0xFFFFFFFF
    out = bytearray()
    while len(out) < 32:
        state = (1103515245 * state + 12345) & 0xFFFFFFFF
        out += state.to_bytes(4, "big")
    return int.from_bytes(bytes(out[:32]), "big") % (N - 1) + 1


def counter_family(i: int) -> int:
    digest = hashlib.sha256(str(i).encode()).digest()
    return int.from_bytes(digest, "big") % (N - 1) + 1


FAMILIES = {
    "brainwallet": {
        "generate": brain_family,
        "parameter": "passphrase",
        "case": "Brainwallets (Brainflayer, DEF CON 23)",
    },
    "mwc1616-timestamp": {
        "generate": mwc_family,
        "parameter": "unix timestamp (seconds)",
        "case": "Randstorm (Unciphered, 2023)",
    },
    "lcg32": {
        "generate": lcg_family,
        "parameter": "32-bit seed",
        "case": "Milk Sad class (CVE-2023-39910)",
    },
    "counter-hash": {
        "generate": counter_family,
        "parameter": "small integer counter",
        "case": "Sequential / low-entropy deterministic seeds",
    },
}
