"""Ethereum account mechanics: CREATE and CREATE2
addresses, salt vanity mining, counterfactual accounts.

Ethereum has two account kinds: externally owned
accounts (a private key) and contract accounts (code).
A contract's address is not a key at all - it is a hash
of who deployed it. CREATE derives it from the deployer
and their nonce; CREATE2 from the deployer, a chosen
salt, and the init-code hash, which makes the address
computable before the contract exists. That one fact
powers counterfactual smart accounts (ERC-4337 wallets
that receive funds before deployment) and vanity salt
mining (grinding salts for a chosen address prefix,
the CREATE2 analogue of Solana keypair grinding).
"""
import time

from platforms.recovery_workbench.multichain import keccak256


def _rlp_encode(item) -> bytes:
    """Minimal RLP for bytes and lists of bytes."""
    if isinstance(item, list):
        payload = b"".join(_rlp_encode(x) for x in item)
        if len(payload) < 56:
            return bytes([0xC0 + len(payload)]) + payload
        length = len(payload).to_bytes(
            (len(payload).bit_length() + 7) // 8, "big")
        return bytes([0xF7 + len(length)]) + length + payload
    if len(item) == 1 and item[0] < 0x80:
        return item
    if len(item) < 56:
        return bytes([0x80 + len(item)]) + item
    length = len(item).to_bytes(
        (len(item).bit_length() + 7) // 8, "big")
    return bytes([0xB7 + len(length)]) + length + item


def _checksum(raw20: bytes) -> str:
    hex_addr = raw20.hex()
    hash_hex = keccak256(hex_addr.encode()).hex()
    return "0x" + "".join(
        ch.upper() if int(hash_hex[i], 16) >= 8 else ch
        for i, ch in enumerate(hex_addr))


def create_address(sender: bytes, nonce: int) -> str:
    """CREATE: keccak256(rlp([sender, nonce]))[-20:]."""
    nonce_bytes = b"" if nonce == 0 else nonce.to_bytes(
        (nonce.bit_length() + 7) // 8, "big")
    digest = keccak256(_rlp_encode([sender, nonce_bytes]))
    return _checksum(digest[-20:])


def create2_address(sender: bytes, salt: bytes,
                    init_code: bytes) -> str:
    """CREATE2 (EIP-1014): keccak256(0xff || sender ||
    salt || keccak256(init_code))[-20:]."""
    if len(salt) != 32:
        raise ValueError("salt must be 32 bytes")
    digest = keccak256(b"\xff" + sender + salt
                       + keccak256(init_code))
    return _checksum(digest[-20:])


def mine_create2_salt(sender: bytes, init_code: bytes,
                      prefix: str,
                      max_tries: int = 200_000) -> dict:
    """Grind salts until the CREATE2 address starts with
    the hex prefix (case-insensitive). Expected tries
    16^len(prefix); each try is two Keccak hashes."""
    prefix = prefix.lower().removeprefix("0x")
    init_hash = keccak256(init_code)
    t0 = time.time()
    for i in range(max_tries):
        salt = i.to_bytes(32, "big")
        digest = keccak256(b"\xff" + sender + salt + init_hash)
        if digest[-20:].hex().startswith(prefix):
            elapsed = time.time() - t0
            return {"salt": salt.hex(),
                    "address": _checksum(digest[-20:]),
                    "tries": i + 1,
                    "seconds": round(elapsed, 2),
                    "rate_per_second": round(
                        (i + 1) / max(elapsed, 1e-9)),
                    "expected_tries": 16 ** len(prefix)}
    return {"salt": None, "tries": max_tries,
            "expected_tries": 16 ** len(prefix)}


def ethereum_demo() -> dict:
    sender = bytes.fromhex(
        "6ac7ea33f8831ea9dcc53393aaa88b25a785dbf0")
    # EIP-1014 worked example
    example = create2_address(bytes(20), bytes(32),
                              b"\x00")
    init_code = bytes.fromhex("608060405234801561001057600080fd5b50")
    counterfactual = create2_address(sender, bytes(32),
                                     init_code)
    grind = mine_create2_salt(sender, init_code, "ca",
                              max_tries=500_000)
    return {
        "create_nonce0": create_address(sender, 0),
        "create_nonce1": create_address(sender, 1),
        "eip1014_example": example,
        "counterfactual_smart_account": counterfactual,
        "salt_mining": grind,
    }
