"""EIP-712 typed-data signatures and the ERC-2612 permit.

Ethereum users sign more than transactions: typed data
structures whose hash is keccak256(0x1901 || domain
separator || struct hash). The domain separator binds
the signature to one contract on one chain - when it
does. A permit (ERC-2612) lets a spender move tokens
with nothing but the owner's signature, which is why
permit phishing is the ecosystem's signature crime: the
victim signs what looks like a login and authorizes a
drain, with no transaction of their own on-chain.

This module builds the domain separator and Permit
struct hash from the specifications, signs with a
synthetic key, recovers the signer with ecrecover
(including the recovery-id search over the two possible
R points), and shows the replay boundary: the same
signature verifies under its own chainId domain and
recovers a different, meaningless address under another
chain's - the protection EIP-155/EIP-712 chain binding
exists to provide, and that pre-155 legacy signatures
lacked.
"""
from labcore.crypto import N, P, point_add, point_mul

from platforms.recovery_workbench.multichain import keccak256

DOMAIN_TYPEHASH = keccak256(
    b"EIP712Domain(string name,string version,"
    b"uint256 chainId,address verifyingContract)")
PERMIT_TYPEHASH = keccak256(
    b"Permit(address owner,address spender,uint256 value,"
    b"uint256 nonce,uint256 deadline)")


def _u256(n: int) -> bytes:
    return n.to_bytes(32, "big")


def _address_word(address: bytes) -> bytes:
    return b"\x00" * 12 + address


def domain_separator(name: str, version: str, chain_id: int,
                     contract: bytes) -> bytes:
    return keccak256(
        DOMAIN_TYPEHASH
        + keccak256(name.encode())
        + keccak256(version.encode())
        + _u256(chain_id)
        + _address_word(contract))


def permit_struct_hash(owner: bytes, spender: bytes,
                       value: int, nonce: int,
                       deadline: int) -> bytes:
    return keccak256(
        PERMIT_TYPEHASH
        + _address_word(owner)
        + _address_word(spender)
        + _u256(value) + _u256(nonce) + _u256(deadline))


def typed_data_digest(domain_sep: bytes,
                      struct_hash: bytes) -> bytes:
    return keccak256(b"\x19\x01" + domain_sep + struct_hash)


def sign_digest(key: int, digest: bytes, k: int):
    """ECDSA sign with an explicit synthetic nonce.
    Returns (v, r, s) with v in {27, 28}, low-S."""
    z = int.from_bytes(digest, "big")
    r_point = point_mul(k)
    r = r_point[0] % N
    s = (pow(k, -1, N) * (z + r * key)) % N
    recovery = r_point[1] & 1
    if s > N // 2:
        s = N - s
        recovery ^= 1
    return 27 + recovery, r, s


def ecrecover(digest: bytes, v: int, r: int, s: int):
    """Recover the signer address from (v, r, s)."""
    if v not in (27, 28):
        raise ValueError("v must be 27 or 28")
    x = r
    if x >= P:
        return None
    y_sq = (pow(x, 3, P) + 7) % P
    y = pow(y_sq, (P + 1) // 4, P)
    if (y * y - y_sq) % P != 0:
        return None
    if (y & 1) != (v - 27):
        y = P - y
    z = int.from_bytes(digest, "big") % N
    # Q = r^-1 (sR - zG)
    s_r = _mul(s, (x, y))
    z_g = _mul(z, point_mul(1))
    diff = point_add(s_r, (z_g[0], P - z_g[1]))
    q = _mul(pow(r, -1, N), diff)
    raw = keccak256(q[0].to_bytes(32, "big")
                    + q[1].to_bytes(32, "big"))[-20:]
    return raw


def _mul(scalar: int, point):
    result = None
    addend = point
    while scalar:
        if scalar & 1:
            result = addend if result is None \
                else point_add(result, addend)
        addend = point_add(addend, addend)
        scalar >>= 1
    return result


def _address_of_key(key: int) -> bytes:
    x, y = point_mul(key)
    return keccak256(x.to_bytes(32, "big")
                     + y.to_bytes(32, "big"))[-20:]


def eip712_demo() -> dict:
    owner_key = 0xC0FFEE
    owner = _address_of_key(owner_key)
    spender = bytes.fromhex(
        "000000000000000000000000000000000000dEaD")
    contract = bytes.fromhex(
        "A0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48")
    struct_hash = permit_struct_hash(
        owner, spender, 10 ** 18, 0, 2 ** 256 - 1)
    digest_mainnet = typed_data_digest(
        domain_separator("USD Coin", "2", 1, contract),
        struct_hash)
    v, r, s = sign_digest(owner_key, digest_mainnet, 424242)
    recovered = ecrecover(digest_mainnet, v, r, s)
    # replay attempt: same signature, another chain's domain
    digest_other = typed_data_digest(
        domain_separator("USD Coin", "2", 137, contract),
        struct_hash)
    recovered_other = ecrecover(digest_other, v, r, s)
    return {
        "owner": "0x" + owner.hex(),
        "recovered_signer": "0x" + recovered.hex(),
        "permit_verifies": recovered == owner,
        "cross_chain_replay_recovers_owner":
            recovered_other == owner,
        "domain_binds_chain": digest_mainnet != digest_other,
    }
