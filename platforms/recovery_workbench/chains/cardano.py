"""Cardano addresses: payment and stake credentials.

A Cardano base address carries two credentials: a
payment credential that controls spending and a stake
credential that controls delegation and rewards. Each
is the Blake2b-224 hash of a public key (28 bytes), and
the address is bech32 over a header byte - address type
in the high nibble, network in the low - followed by
both credentials. Enterprise addresses drop the stake
credential (no delegation), reward addresses carry only
the stake credential under a different prefix. Losing
track of which key is which is the Cardano recovery
trap: the payment key alone cannot claim rewards, and
the stake key alone cannot spend.
"""
import hashlib

from platforms.recovery_workbench.segwit import _convertbits, bech32_encode


def credential(pubkey: bytes) -> bytes:
    return hashlib.blake2b(pubkey, digest_size=28).digest()


def base_address(payment_pub: bytes, stake_pub: bytes,
                 network: int = 1) -> str:
    header = bytes([(0 << 4) | network])
    payload = header + credential(payment_pub) \
        + credential(stake_pub)
    return bech32_encode("addr", _convertbits(payload, 8, 5))


def enterprise_address(payment_pub: bytes,
                       network: int = 1) -> str:
    header = bytes([(6 << 4) | network])
    payload = header + credential(payment_pub)
    return bech32_encode("addr", _convertbits(payload, 8, 5))


def reward_address(stake_pub: bytes,
                   network: int = 1) -> str:
    header = bytes([(14 << 4) | network])
    payload = header + credential(stake_pub)
    return bech32_encode("stake", _convertbits(payload, 8, 5))


def cardano_demo() -> dict:
    from platforms.signature_forensics.ed25519 import (
        public_key)
    payment_pub = public_key(b"\x01" * 32)
    stake_pub = public_key(b"\x02" * 32)
    base = base_address(payment_pub, stake_pub)
    enterprise = enterprise_address(payment_pub)
    reward = reward_address(stake_pub)
    # same payment key, different stake key: different
    # base address, same enterprise address
    other_stake = public_key(b"\x03" * 32)
    base_other = base_address(payment_pub, other_stake)
    return {
        "base_address": base,
        "base_len": len(base),
        "enterprise_len": len(enterprise),
        "reward_starts_stake1": reward.startswith("stake1"),
        "stake_key_changes_base": base != base_other,
        "credential_len": len(credential(payment_pub)),
    }
