"""Solana wallet mechanics: keypair formats, derivation
path variants, program-derived addresses, vanity cost.

Solana's recovery traps are format traps. The secret key
is 64 bytes (32-byte seed || 32-byte public key), stored
as a JSON array by solana-keygen or as base58 by Phantom;
wallets disagree on the derivation path
(m/44'/501'/0'/0' vs m/44'/501'/0' vs the raw seed), so
the same mnemonic restores to different addresses in
different wallets - the lost-wallet problem again, on
ed25519.

Program-derived addresses are the ecosystem's signature
construction: an address deliberately ground *off* the
ed25519 curve by trying bump seeds until the hash is not
a valid point, so no private key exists for it and only
the program can sign. Vanity grinding prices the inverse
operation: keypairs are generated until the base58
address starts with a chosen prefix, at 58^-k odds per
character.
"""
import hashlib
import json
import time

from labcore.bip import seed_from_mnemonic

from platforms.recovery_workbench.multichain import (_ED_D, _ED_P, _b58encode,
                         _ed_pubkey, _slip10_ed25519)

HARDENED = 0x80000000
PATH_VARIANTS = {
    "m/44'/501'/0'/0'": [44 + HARDENED, 501 + HARDENED,
                          HARDENED, HARDENED],
    "m/44'/501'/0'": [44 + HARDENED, 501 + HARDENED,
                       HARDENED],
    "m/44'/501'": [44 + HARDENED, 501 + HARDENED],
}


def keypair_from_seed32(seed32: bytes) -> dict:
    """Solana keypair in every common encoding."""
    pub = _ed_pubkey(seed32)
    secret64 = seed32 + pub
    return {
        "address": _b58encode(pub),
        "secret_base58": _b58encode(secret64),
        "secret_json_array": json.dumps(list(secret64)),
        "public_key_hex": pub.hex(),
    }


def solana_path_variants(mnemonic: str,
                         passphrase: str = "") -> dict:
    """Addresses one mnemonic restores to across wallet
    derivation conventions, including the raw-seed form
    some wallets use."""
    seed = seed_from_mnemonic(mnemonic.split(), passphrase)
    out = {}
    for label, path in PATH_VARIANTS.items():
        priv = _slip10_ed25519(seed, path)
        out[label] = _b58encode(_ed_pubkey(priv))
    out["raw seed (no derivation)"] = _b58encode(
        _ed_pubkey(seed[:32]))
    return out


def find_solana_path(mnemonic: str, target: str,
                     passphrase: str = ""):
    for label, address in solana_path_variants(
            mnemonic, passphrase).items():
        if address == target:
            return label
    return None


def _is_on_curve(data32: bytes) -> bool:
    y = int.from_bytes(data32, "little") & ((1 << 255) - 1)
    if y >= _ED_P:
        return False
    x_sq = (y * y - 1) * pow(_ED_D * y * y + 1, -1, _ED_P) \
        % _ED_P
    # x exists iff x_sq is a quadratic residue
    return pow(x_sq, (_ED_P - 1) // 2, _ED_P) in (0, 1)


def find_program_address(seeds, program_id: bytes):
    """PDA: sha256(seeds || bump || program_id ||
    "ProgramDerivedAddress"), bump from 255 down, first
    hash that is NOT a valid ed25519 point. Returns
    (address_base58, bump)."""
    for bump in range(255, -1, -1):
        digest = hashlib.sha256(
            b"".join(seeds) + bytes([bump]) + program_id
            + b"ProgramDerivedAddress").digest()
        if not _is_on_curve(digest):
            return _b58encode(digest), bump
    raise ValueError("no viable bump seed")


def vanity_grind(prefix: str, max_tries: int = 200_000,
                 seed_start: int = 0) -> dict:
    """Grind keypairs for a base58 address prefix; report
    tries and rate. Expected tries ~58^len(prefix) for
    prefixes inside the base58 alphabet (first character
    distribution is not uniform, so this is approximate)."""
    t0 = time.time()
    for i in range(max_tries):
        seed32 = hashlib.sha256(
            f"vanity-{seed_start + i}".encode()).digest()
        address = _b58encode(_ed_pubkey(seed32))
        if address.startswith(prefix):
            elapsed = time.time() - t0
            return {"address": address, "tries": i + 1,
                    "seconds": round(elapsed, 2),
                    "rate_per_second": round(
                        (i + 1) / max(elapsed, 1e-9)),
                    "expected_tries": 58 ** len(prefix)}
    return {"address": None, "tries": max_tries,
            "expected_tries": 58 ** len(prefix)}


def solana_wallet_demo() -> dict:
    mnemonic = ("abandon abandon abandon abandon abandon "
                "abandon abandon abandon abandon abandon "
                "abandon about")
    variants = solana_path_variants(mnemonic)
    program_id = bytes(32)  # system program
    pda, bump = find_program_address([b"vault"], program_id)
    grind = vanity_grind("S", max_tries=5_000)
    return {
        "path_variants": variants,
        "distinct_addresses": len(set(variants.values())),
        "find_path": find_solana_path(
            mnemonic, variants["m/44'/501'/0'"]),
        "pda_example": {"address": pda, "bump": bump,
                        "off_curve": True},
        "vanity": grind,
    }
