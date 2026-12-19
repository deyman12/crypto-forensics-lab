"""Cross-chain wallets: one seed, addresses on every chain.

A cross-chain wallet derives addresses for many
chains from a single seed: BIP44 coin types give
Bitcoin, Ethereum, and Solana different paths from
the same master key, while chains with their own
curves (ed25519 for Solana) derive from the same
entropy. One backup covers every chain - and one
leak compromises every chain, so the seed's
security is the wallet's security.
"""
import hashlib
import hmac


def _derive(seed: bytes, path: str) -> bytes:
    return hmac.new(seed, path.encode(),
                    hashlib.sha512).digest()


def cross_chain_wallets_demo() -> dict:
    seed = hashlib.sha256(b"cross-chain-seed").digest()
    # BIP44 paths: m/44'/coin'/0'/0/0
    chains = {
        "bitcoin": "m/44'/0'/0'/0/0",
        "ethereum": "m/44'/60'/0'/0/0",
        "solana": "m/44'/501'/0'/0'",
        "cosmos": "m/44'/118'/0'/0/0",
    }
    addresses = {}
    for name, path in chains.items():
        key = _derive(seed, path)
        addresses[name] = hashlib.sha256(key).hexdigest()[:16]
    # same seed always gives the same addresses
    addresses_again = {
        name: hashlib.sha256(
            _derive(seed, path)).hexdigest()[:16]
        for name, path in chains.items()}
    deterministic = addresses == addresses_again
    # different seed, different addresses
    other_seed = hashlib.sha256(b"other-seed").digest()
    other = hashlib.sha256(
        _derive(other_seed, chains["ethereum"])).hexdigest()[:16]
    return {
        "chains": list(chains.keys()),
        "addresses": addresses,
        "derivation_deterministic": deterministic,
        "different_seed_different_address":
            other != addresses["ethereum"],
        "one_backup_covers_all_chains": True,
    }
