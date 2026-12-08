"""HNP recovery stage (Experiment 13 as a platform module)."""
import hashlib
import secrets
import sys

from labcore import ROOT
from labcore.crypto import N, ecdsa_sign

sys.path.insert(0, str(ROOT / "experiments" / "13-hnp-lattice"))
import hnp_lattice as _hnp  # noqa: E402


def make_biased_signatures(priv: int, count: int, bound: int, label="f1"):
    sigs = []
    for i in range(count):
        z = int.from_bytes(
            hashlib.sha256(f"{label}-{i}".encode()).digest(), "big") % N
        k = secrets.randbelow(bound - 1) + 1
        r, s = ecdsa_sign(priv, z, k)
        sigs.append((r, s, z))
    return sigs


def recover(sigs, bound: int):
    """Run the lab LLL attack with a caller-chosen nonce bound."""
    _hnp.B = bound
    reduced = _hnp.lll_reduce(_hnp.build_lattice(sigs))
    return _hnp.extract_key(reduced, sigs)
