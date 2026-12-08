"""secp256k1 primitives, re-exported from the verified lab tools."""
import sys

from . import ROOT

sys.path.insert(0, str(ROOT / "tools"))
from secp256k1_lab import (  # noqa: E402,F401
    G,
    N,
    P,
    b58check,
    ecdsa_sign,
    hash160,
    p2pkh_address,
    point_add,
    point_mul,
    pubkey_bytes,
    recover_from_nonce_reuse,
    wif,
)


def address_of(key: int) -> str:
    return p2pkh_address(key)


def pub_of(key: int):
    return point_mul(key)
