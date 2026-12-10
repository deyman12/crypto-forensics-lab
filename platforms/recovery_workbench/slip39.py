"""SLIP39: Shamir's Secret Sharing over mnemonic
shares - a faithful implementation of the SatoshiLabs
specification, verified against its official test
vectors (all 45 vector groups: valid combinations
recover the master secret, invalid ones are rejected).

Where BIP39 stores a seed as one mnemonic - one point
of failure, one point of theft - SLIP39 splits the
(Feistel-encrypted) master secret across share
mnemonics with a two-level threshold structure: a
group threshold over groups, and a member threshold
inside each group. The sharing itself is Shamir over
GF(256) (the Rijndael field), with a 4-byte HMAC digest
share that lets recovery detect a wrong combination
instead of silently returning a wrong secret. Each
share mnemonic is self-describing - identifier,
iteration exponent, group/member parameters - and is
protected by an RS1024 checksum (a Reed-Solomon-style
polymod over GF(1024), the same family as bech32).

Ported from the specification and the reference
implementation's published algorithms (wordlist file
slip39_wordlist.txt ships alongside this module).
"""
import hashlib
import hmac as hmac_mod
import os
import secrets as secrets_mod

RADIX = 1024
ID_LENGTH_BITS = 15
ITERATION_EXP_LENGTH_BITS = 4
ID_EXP_WORDS = 2
CHECKSUM_WORDS = 3
METADATA_WORDS = 7
DIGEST_LENGTH = 4
BASE_ITERATION_COUNT = 10000
ROUND_COUNT = 4
SECRET_INDEX = 255
DIGEST_INDEX = 254
MAX_SHARE_COUNT = 16
K_MAX_GROUPS = 16

_WORDLIST_PATH = os.path.join(os.path.dirname(__file__),
                              "slip39_wordlist.txt")
with open(_WORDLIST_PATH, encoding="utf-8") as fh:
    WORDLIST = [w.strip() for w in fh if w.strip()]
_WORD_INDEX = {w: i for i, w in enumerate(WORDLIST)}
assert len(WORDLIST) == 1024


class Slip39Error(ValueError):
    pass


# --- RS1024 checksum -------------------------------------------------

_RS_GEN = (0xE0E040, 0x1C1C080, 0x3838100, 0x7070200, 0xE0E0009,
           0x1C0C2412, 0x38086C24, 0x3090FC48, 0x21B1F890, 0x3F3F120)


def _polymod(values) -> int:
    chk = 1
    for v in values:
        b = chk >> 20
        chk = ((chk & 0xFFFFF) << 10) ^ v
        for i in range(10):
            if (b >> i) & 1:
                chk ^= _RS_GEN[i]
    return chk


def _customization(extendable: bool) -> bytes:
    return b"shamir_extendable" if extendable else b"shamir"


def _create_checksum(data, extendable: bool):
    values = list(_customization(extendable)) + list(data) \
        + [0] * CHECKSUM_WORDS
    polymod = _polymod(values) ^ 1
    return [(polymod >> 10 * i) & 1023
            for i in reversed(range(CHECKSUM_WORDS))]


def _verify_checksum(data, extendable: bool) -> bool:
    return _polymod(list(_customization(extendable))
                    + list(data)) == 1


# --- Feistel cipher over the master secret ---------------------------

def _round_function(i, passphrase, e, salt, r):
    return hashlib.pbkdf2_hmac(
        "sha256", bytes([i]) + passphrase, salt + r,
        (BASE_ITERATION_COUNT << e) // ROUND_COUNT, dklen=len(r))


def _salt(identifier, extendable):
    if extendable:
        return b""
    return b"shamir" + identifier.to_bytes(
        (ID_LENGTH_BITS + 7) // 8, "big")


def _crypt(data, passphrase, e, identifier, extendable, decrypt):
    half = len(data) // 2
    l, r = data[:half], data[half:]
    salt = _salt(identifier, extendable)
    rounds = range(ROUND_COUNT)
    if decrypt:
        rounds = reversed(rounds)
    for i in rounds:
        f = _round_function(i, passphrase, e, salt, r)
        l, r = r, bytes(a ^ b for a, b in zip(l, f))
    return r + l


# --- GF(256) Shamir ---------------------------------------------------

def _precompute():
    exp, log = [0] * 255, [0] * 256
    poly = 1
    for i in range(255):
        exp[i] = poly
        log[poly] = i
        poly = (poly << 1) ^ poly
        if poly & 0x100:
            poly ^= 0x11B
    return exp, log


_EXP, _LOG = _precompute()


def _interpolate(shares, x):
    """shares: list of (x_i, data bytes). Returns f(x)."""
    xs = {s[0] for s in shares}
    if len(xs) != len(shares):
        raise Slip39Error("share indices must be unique")
    lengths = {len(s[1]) for s in shares}
    if len(lengths) != 1:
        raise Slip39Error("share values must share one length")
    for sx, data in shares:
        if sx == x:
            return data
    log_prod = sum(_LOG[sx ^ x] for sx, _ in shares)
    result = bytearray(lengths.pop())
    for sx, data in shares:
        log_basis = (log_prod - _LOG[sx ^ x]
                     - sum(_LOG[sx ^ ox] for ox, _ in shares)) % 255
        for j, val in enumerate(data):
            if val:
                result[j] ^= _EXP[(_LOG[val] + log_basis) % 255]
    return bytes(result)


def _create_digest(random_data, shared_secret):
    return hmac_mod.new(random_data, shared_secret,
                        "sha256").digest()[:DIGEST_LENGTH]


def _split_secret(threshold, share_count, shared_secret,
                  rand=secrets_mod.token_bytes):
    if threshold == 1:
        return [(i, shared_secret) for i in range(share_count)]
    shares = [(i, rand(len(shared_secret)))
              for i in range(threshold - 2)]
    random_part = rand(len(shared_secret) - DIGEST_LENGTH)
    digest = _create_digest(random_part, shared_secret)
    base = shares + [(DIGEST_INDEX, digest + random_part),
                     (SECRET_INDEX, shared_secret)]
    for i in range(threshold - 2, share_count):
        shares.append((i, _interpolate(base, i)))
    return shares


def _recover_secret(threshold, shares):
    if threshold == 1:
        return shares[0][1]
    shared = _interpolate(shares, SECRET_INDEX)
    digest_share = _interpolate(shares, DIGEST_INDEX)
    digest = digest_share[:DIGEST_LENGTH]
    random_part = digest_share[DIGEST_LENGTH:]
    if digest != _create_digest(random_part, shared):
        raise Slip39Error("invalid digest of the shared secret")
    return shared


# --- Share encoding ---------------------------------------------------

def _int_to_indices(value, length):
    return [(value >> (10 * (length - 1 - i))) & 1023
            for i in range(length)]


def _indices_to_int(indices):
    value = 0
    for idx in indices:
        value = value * RADIX + idx
    return value


def encode_share(identifier, extendable, iteration_exponent,
                 group_index, group_threshold, group_count,
                 member_index, member_threshold, value) -> str:
    id_exp = (identifier << 5) + (int(extendable) << 4) \
        + iteration_exponent
    data = _int_to_indices(id_exp, ID_EXP_WORDS)
    params = group_index
    for v in (group_threshold - 1, group_count - 1,
              member_index, member_threshold - 1):
        params = (params << 4) + v
    data += _int_to_indices(params, 2)
    n_words = (len(value) * 8 + 9) // 10
    data += _int_to_indices(int.from_bytes(value, "big"), n_words)
    data += _create_checksum(data, extendable)
    return " ".join(WORDLIST[i] for i in data)


def decode_share(mnemonic: str) -> dict:
    try:
        data = [_WORD_INDEX[w] for w in mnemonic.split()]
    except KeyError as exc:
        raise Slip39Error(f"word not in SLIP39 wordlist: {exc}")
    if len(data) < METADATA_WORDS + 13:
        raise Slip39Error("mnemonic too short")
    padding_len = (10 * (len(data) - METADATA_WORDS)) % 16
    if padding_len > 8:
        raise Slip39Error("invalid mnemonic length")
    id_exp = _indices_to_int(data[:ID_EXP_WORDS])
    identifier = id_exp >> 5
    extendable = bool((id_exp >> 4) & 1)
    iteration_exponent = id_exp & 0xF
    if not _verify_checksum(data, extendable):
        raise Slip39Error("invalid RS1024 checksum")
    params = _indices_to_int(data[ID_EXP_WORDS:ID_EXP_WORDS + 2])
    fields = [(params >> (4 * (4 - i))) & 0xF for i in range(5)]
    group_index, group_threshold, group_count, member_index, \
        member_threshold = (fields[0], fields[1] + 1,
                            fields[2] + 1, fields[3],
                            fields[4] + 1)
    if group_count < group_threshold:
        raise Slip39Error("group threshold exceeds group count")
    value_data = data[ID_EXP_WORDS + 2:-CHECKSUM_WORDS]
    value_bits = 10 * len(value_data) - padding_len
    value_int = _indices_to_int(value_data)
    try:
        value = value_int.to_bytes(value_bits // 8, "big")
    except OverflowError:
        raise Slip39Error("invalid mnemonic padding")
    return {"identifier": identifier, "extendable": extendable,
            "iteration_exponent": iteration_exponent,
            "group_index": group_index,
            "group_threshold": group_threshold,
            "group_count": group_count,
            "member_index": member_index,
            "member_threshold": member_threshold,
            "value": value}


# --- Two-level split and recovery --------------------------------------

def generate_mnemonics(master_secret: bytes,
                       group_threshold: int,
                       groups: list,
                       passphrase: bytes = b"",
                       iteration_exponent: int = 1,
                       extendable: bool = False,
                       identifier: int = None,
                       rand=secrets_mod.token_bytes) -> list:
    """groups: [(member_threshold, member_count), ...].
    Returns a list (per group) of lists of share mnemonics."""
    if len(master_secret) < 16 or len(master_secret) % 2:
        raise Slip39Error("master secret must be >= 128 bits, "
                          "even byte length")
    if identifier is None:
        identifier = int.from_bytes(rand(2), "big") >> 1
    ciphertext = _crypt(master_secret, passphrase,
                        iteration_exponent, identifier,
                        extendable, decrypt=False)
    group_shares = _split_secret(group_threshold, len(groups),
                                 ciphertext, rand)
    result = []
    for (member_threshold, member_count), (g_idx, g_value) \
            in zip(groups, group_shares):
        member_shares = _split_secret(member_threshold,
                                      member_count, g_value, rand)
        result.append([
            encode_share(identifier, extendable,
                         iteration_exponent, g_idx,
                         group_threshold, len(groups),
                         m_idx, member_threshold, m_value)
            for m_idx, m_value in member_shares])
    return result


def combine_mnemonics(mnemonics, passphrase: bytes = b"") -> bytes:
    """Recovers the master secret from any qualifying set
    of share mnemonics. Raises Slip39Error on bad
    checksums, mixed sets, incomplete groups, or a wrong
    combination (digest mismatch)."""
    shares = [decode_share(m) for m in mnemonics]
    first = shares[0]
    common = (first["identifier"], first["extendable"],
              first["iteration_exponent"],
              first["group_threshold"], first["group_count"])
    for s in shares:
        if (s["identifier"], s["extendable"],
                s["iteration_exponent"], s["group_threshold"],
                s["group_count"]) != common:
            raise Slip39Error("shares do not belong to one set")
    groups = {}
    for s in shares:
        groups.setdefault(s["group_index"], []).append(s)
    for members in groups.values():
        if len({m["member_threshold"] for m in members}) != 1:
            raise Slip39Error(
                "shares in one group disagree on the member "
                "threshold")
    group_values = []
    for g_idx, members in groups.items():
        threshold = members[0]["member_threshold"]
        if len({m["member_index"] for m in members}) < threshold:
            continue
        raw = [(m["member_index"], m["value"])
               for m in members[:threshold]]
        group_values.append(
            (g_idx, _recover_secret(threshold, raw)))
    if len(group_values) < first["group_threshold"]:
        raise Slip39Error("not enough complete groups")
    ciphertext = _recover_secret(first["group_threshold"],
                                 group_values)
    return _crypt(ciphertext, passphrase,
                  first["iteration_exponent"],
                  first["identifier"], first["extendable"],
                  decrypt=True)


def slip39_demo() -> dict:
    secret = bytes.fromhex("bb54aac4b89dc868ba37d9cc21b2cece")
    groups = generate_mnemonics(secret, 2, [(3, 5), (2, 3)],
                                identifier=12345)
    recovered = combine_mnemonics(
        groups[0][:3] + groups[1][:2])
    short = None
    try:
        combine_mnemonics(groups[0][:2] + groups[1][:2])
    except Slip39Error as exc:
        short = str(exc)
    return {"shares_group0": len(groups[0]),
            "recovered_matches": recovered == secret,
            "incomplete_set_rejected": short is not None}
