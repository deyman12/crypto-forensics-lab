"""Cosmos addresses: one key, many bech32 names.

Cosmos SDK chains reuse Bitcoin's secp256k1 account keys
(BIP44 coin type 118) but name them differently: the
address is bech32 over RIPEMD160(SHA256(compressed
pubkey)) - the same hash160 as a legacy Bitcoin address,
without the version byte or Base58Check - and the
human-readable part carries the chain and role:
cosmos1... for accounts, cosmosvaloper1... for
validators, osmo1... on Osmosis. The same key therefore
has a different valid address on every chain, and
sending to the right bytes with the wrong prefix is a
real, common loss mode. Validator consensus keys are
ed25519 instead, addressed by the first 20 bytes of
SHA256(pubkey) in uppercase hex (Tendermint style).
"""
import hashlib

from labcore.crypto import hash160, point_mul, pubkey_bytes

from platforms.recovery_workbench.segwit import _convertbits, bech32_encode


def account_address(secret: int, hrp: str = "cosmos") -> str:
    pub = pubkey_bytes(secret)
    return bech32_encode(hrp, _convertbits(hash160(pub), 8, 5))


def address_variants(secret: int) -> dict:
    return {
        "cosmos": account_address(secret, "cosmos"),
        "cosmosvaloper": account_address(
            secret, "cosmosvaloper"),
        "osmo": account_address(secret, "osmo"),
    }


def validator_consensus_address(ed25519_pub: bytes) -> str:
    return hashlib.sha256(ed25519_pub).digest()[:20] \
        .hex().upper()


def cosmos_demo() -> dict:
    # private key 1: hash160 of its compressed pubkey is
    # the well-known 751e76e8199196d454941c45d1b3a323f1433bd6
    variants = address_variants(1)
    from platforms.signature_forensics.ed25519 import (
        public_key)
    val_pub = public_key(bytes(range(32)))
    val_addr = validator_consensus_address(val_pub)
    return {
        "cosmos_address_key1": variants["cosmos"],
        "valoper_address_key1": variants["cosmosvaloper"],
        "osmo_address_key1": variants["osmo"],
        "prefixes_differ": variants["cosmos"].startswith(
            "cosmos1")
        and variants["cosmosvaloper"].startswith(
            "cosmosvaloper1")
        and variants["osmo"].startswith("osmo1"),
        "validator_address": val_addr,
        "validator_address_len": len(val_addr),
    }
