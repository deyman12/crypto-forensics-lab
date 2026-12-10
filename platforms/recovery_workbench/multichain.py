"""Multi-chain derivation: one seed, many chains.

The same BIP39 seed opens wallets on every chain that
shares secp256k1 (Bitcoin, Ethereum/EVM, Litecoin, Tron)
and, through SLIP-0010, on ed25519 chains (Solana) too.
Owners lose coins this way in practice: the seed is
restored into a Bitcoin wallet, shows empty, and the
funds were on another chain's derivation path all along.

This module derives the first address on each chain from
one seed - EVM (Keccak-256, EIP-55 checksum), Litecoin
(bech32 ltc1 and legacy), Tron (Base58Check 0x41), and
Solana (ed25519, SLIP-0010 hardened derivation) - and
searches across chains for a known address, the
cross-chain analogue of the lost-wallet search.

Keccak-256 is implemented from the Keccak-f[1600]
permutation: hashlib.sha3_256 is the NIST variant with
different padding and produces different hashes, a trap
that silently breaks every Ethereum address.
"""
import hashlib
import hmac as hmac_mod

from labcore.bip import ckd_priv, seed_from_mnemonic
from labcore.crypto import b58check, hash160, point_mul, pubkey_bytes

from .segwit import _convertbits, bech32_encode

HARDENED = 0x80000000

# ---------------- Keccak-256 (not SHA3-256) ----------------

_RC = [0x0000000000000001, 0x0000000000008082,
       0x800000000000808A, 0x8000000080008000,
       0x000000000000808B, 0x0000000080000001,
       0x8000000080008081, 0x8000000000008009,
       0x000000000000008A, 0x0000000000000088,
       0x0000000080008009, 0x000000008000000A,
       0x000000008000808B, 0x800000000000008B,
       0x8000000000008089, 0x8000000000008003,
       0x8000000000008002, 0x8000000000000080,
       0x000000000000800A, 0x800000008000000A,
       0x8000000080008081, 0x8000000000008080,
       0x0000000080000001, 0x8000000080008008]
_RHO = [0, 1, 62, 28, 27, 36, 44, 6, 55, 20, 3, 10, 43, 25,
        39, 41, 45, 15, 21, 8, 18, 2, 61, 56, 14]
_MASK = (1 << 64) - 1


def _rol(x, n):
    return ((x << n) | (x >> (64 - n))) & _MASK if n else x


def _keccak_f(state):
    for rc in _RC:
        c = [state[x] ^ state[x + 5] ^ state[x + 10]
             ^ state[x + 15] ^ state[x + 20] for x in range(5)]
        d = [c[(x - 1) % 5] ^ _rol(c[(x + 1) % 5], 1)
             for x in range(5)]
        for x in range(5):
            for y in range(5):
                state[x + 5 * y] ^= d[x]
        b = [0] * 25
        for x in range(5):
            for y in range(5):
                b[y + 5 * ((2 * x + 3 * y) % 5)] = _rol(
                    state[x + 5 * y], _RHO[x + 5 * y])
        for x in range(5):
            for y in range(5):
                state[x + 5 * y] = b[x + 5 * y] ^ (
                    (~b[(x + 1) % 5 + 5 * y] & _MASK)
                    & b[(x + 2) % 5 + 5 * y])
        state[0] ^= rc
    return state


def keccak256(data: bytes) -> bytes:
    rate = 136  # 1088 bits
    padded = bytearray(data)
    padded.append(0x01)
    while len(padded) % rate != rate - 1:
        padded.append(0x00)
    padded.append(0x80)
    state = [0] * 25
    for off in range(0, len(padded), rate):
        block = padded[off:off + rate]
        for i in range(rate // 8):
            state[i] ^= int.from_bytes(
                block[i * 8:(i + 1) * 8], "little")
        _keccak_f(state)
    out = b""
    while len(out) < 32:
        for i in range(rate // 8):
            out += state[i].to_bytes(8, "little")
        if len(out) < 32:
            _keccak_f(state)
    return out[:32]


# ---------------- secp256k1 chains ----------------

def _derive(seed, path):
    digest = hmac_mod.new(b"Bitcoin seed", seed,
                          hashlib.sha512).digest()
    k, c = int.from_bytes(digest[:32], "big"), digest[32:]
    for idx in path:
        k, c = ckd_priv(k, c, idx)
    return k


def _evm_address(key: int) -> str:
    x, y = point_mul(key)
    raw = keccak256(x.to_bytes(32, "big")
                    + y.to_bytes(32, "big"))[-20:]
    hex_addr = raw.hex()
    hash_hex = keccak256(hex_addr.encode()).hex()
    checksummed = "".join(
        ch.upper() if int(hash_hex[i], 16) >= 8 else ch
        for i, ch in enumerate(hex_addr))
    return "0x" + checksummed


def _tron_address(key: int) -> str:
    x, y = point_mul(key)
    raw = keccak256(x.to_bytes(32, "big")
                    + y.to_bytes(32, "big"))[-20:]
    return b58check(b"\x41" + raw)


def _litecoin_addresses(key84: int, key44: int) -> dict:
    pub84 = pubkey_bytes(key84, compressed=True)
    segwit = bech32_encode(
        "ltc", [0] + _convertbits(hash160(pub84), 8, 5),
        "bech32")
    legacy = b58check(b"\x30" + hash160(
        pubkey_bytes(key44, compressed=True)))
    return {"LTC-segwit": segwit, "LTC-legacy": legacy}


# ---------------- Solana (ed25519, SLIP-0010) ----------------

_ED_P = 2 ** 255 - 19
_ED_D = (-121665 * pow(121666, -1, _ED_P)) % _ED_P
_ED_I = pow(2, (_ED_P - 1) // 4, _ED_P)
_ED_B_Y = (4 * pow(5, -1, _ED_P)) % _ED_P
_ED_B_X = pow((_ED_B_Y ** 2 - 1)
              * pow(_ED_D * _ED_B_Y ** 2 + 1, -1, _ED_P),
              (_ED_P + 3) // 8, _ED_P)
if (_ED_B_X ** 2
        - (_ED_B_Y ** 2 - 1)
        * pow(_ED_D * _ED_B_Y ** 2 + 1, -1, _ED_P)) % _ED_P:
    _ED_B_X = (_ED_B_X * _ED_I) % _ED_P
if _ED_B_X & 1:
    _ED_B_X = _ED_P - _ED_B_X
_ED_B = (_ED_B_X, _ED_B_Y)


def _ed_add(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    t = _ED_D * x1 * x2 * y1 * y2 % _ED_P
    x = (x1 * y2 + x2 * y1) * pow(1 + t, -1, _ED_P) % _ED_P
    y = (y1 * y2 + x1 * x2) * pow(1 - t, -1, _ED_P) % _ED_P
    return x, y


def _ed_mul(scalar: int, point=None):
    """Scalar multiplication in extended coordinates
    (Hisil et al.): one field inversion at the end
    instead of two per addition - roughly 50x the affine
    version, which matters for vanity grinding."""
    if point is None:
        point = _ED_B
    # extended (X, Y, Z, T) with x = X/Z, y = Y/Z, T = XY/Z
    def to_ext(pt):
        return (pt[0], pt[1], 1, pt[0] * pt[1] % _ED_P)

    def add(p1, p2):
        x1, y1, z1, t1 = p1
        x2, y2, z2, t2 = p2
        a = (y1 - x1) * (y2 - x2) % _ED_P
        b = (y1 + x1) * (y2 + x2) % _ED_P
        c = 2 * _ED_D * t1 * t2 % _ED_P
        d = 2 * z1 * z2 % _ED_P
        e, f, g, h = b - a, d - c, d + c, b + a
        return (e * f % _ED_P, g * h % _ED_P,
                f * g % _ED_P, e * h % _ED_P)

    result = (0, 1, 1, 0)
    addend = to_ext(point)
    while scalar:
        if scalar & 1:
            result = add(result, addend)
        addend = add(addend, addend)
        scalar >>= 1
    x, y, z, _t = result
    z_inv = pow(z, -1, _ED_P)
    return x * z_inv % _ED_P, y * z_inv % _ED_P


def _ed_pubkey(priv32: bytes) -> bytes:
    h = hashlib.sha512(priv32).digest()
    a = int.from_bytes(h[:32], "little")
    a &= (1 << 254) - 8
    a |= 1 << 254
    x, y = _ed_mul(a)
    return (y | ((x & 1) << 255)).to_bytes(32, "little")


_B58 = ("123456789ABCDEFGHJKLMNPQRSTUVWXYZ"
        "abcdefghijkmnopqrstuvwxyz")


def _b58encode(raw: bytes) -> str:
    n = int.from_bytes(raw, "big")
    out = ""
    while n:
        n, r = divmod(n, 58)
        out = _B58[r] + out
    pad = len(raw) - len(raw.lstrip(b"\x00"))
    return "1" * pad + out


def _slip10_ed25519(seed: bytes, path) -> bytes:
    digest = hmac_mod.new(b"ed25519 seed", seed,
                          hashlib.sha512).digest()
    k, c = digest[:32], digest[32:]
    for idx in path:
        if idx < HARDENED:
            raise ValueError("SLIP-0010 ed25519 is "
                             "hardened-only")
        digest = hmac_mod.new(
            c, b"\x00" + k + idx.to_bytes(4, "big"),
            hashlib.sha512).digest()
        k, c = digest[:32], digest[32:]
    return k


def _solana_address(seed: bytes) -> str:
    priv = _slip10_ed25519(
        seed, [44 + HARDENED, 501 + HARDENED, HARDENED,
               HARDENED])
    return _b58encode(_ed_pubkey(priv))


# ---------------- public API ----------------

def multichain_addresses(mnemonic: str,
                         passphrase: str = "") -> dict:
    """First address on each chain from one BIP39 seed."""
    seed = seed_from_mnemonic(mnemonic.split(), passphrase)
    out = {}
    out["ETH/EVM"] = _evm_address(_derive(
        seed, [44 + HARDENED, 60 + HARDENED, HARDENED, 0, 0]))
    out.update(_litecoin_addresses(
        _derive(seed, [84 + HARDENED, 2 + HARDENED,
                       HARDENED, 0, 0]),
        _derive(seed, [44 + HARDENED, 2 + HARDENED,
                       HARDENED, 0, 0])))
    out["TRX"] = _tron_address(_derive(
        seed, [44 + HARDENED, 195 + HARDENED, HARDENED, 0, 0]))
    out["SOL"] = _solana_address(seed)
    return out


def find_chain(mnemonic: str, target: str,
               passphrase: str = ""):
    """Which chain does this known address belong to,
    under this seed? Returns the chain name or None."""
    for chain, address in multichain_addresses(
            mnemonic, passphrase).items():
        if address == target:
            return chain
    return None


def multichain_demo() -> dict:
    mnemonic = ("abandon abandon abandon abandon abandon "
                "abandon abandon abandon abandon abandon "
                "abandon about")
    addresses = multichain_addresses(mnemonic)
    return {
        "addresses": addresses,
        "keccak_empty_ok": keccak256(b"").hex() == (
            "c5d2460186f7233c927e7db2dcc703c0e500b653ca82273"
            "b7bfad8045d85a470"),
        "sha3_is_not_keccak": hashlib.sha3_256(b"").digest()
        != keccak256(b""),
        "find_chain_trx": find_chain(mnemonic,
                                     addresses["TRX"]),
    }
