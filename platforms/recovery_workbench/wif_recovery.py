"""Partial-WIF recovery, and the arithmetic that kills
the "complete a mostly-missing WIF" marketing claim.

A WIF string is Base58Check: payload plus a 4-byte
double-SHA256 checksum. If k characters are unknown (at
known positions), there are 58^k completions to try.
The checksum prunes almost all of them - a random
completion passes with probability 2^-32 - but pruning
is not searching: every candidate still has to be
enumerated and hashed. The candidate count is the wall
(measured here at roughly 420k candidates/second in pure
Python; a GPU buys perhaps 1000x, which moves the cliff
by under two characters):

    k=4    11 million      under a minute
    k=6    38 billion      about a day, one core
    k=8    128 trillion    about a decade, one core
    k=12   58^12           ~10^8 years, one core
    k=20+  the "finder" advertisements: fiction

Note the second effect: past k=6 the checksum alone no
longer identifies the completion (several candidates
pass it), so the target address becomes essential.
Partial-WIF recovery is a real own-wallet tool for a
few smudged characters, and a fantasy beyond about
eight.
This module implements the honest version - enumeration
with incremental base58 arithmetic, checksum pruning,
and address verification - and measures the cliff.
"""
import hashlib
import itertools
import time

from labcore.crypto import address_of, wif

_B58 = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
_DIGIT = {c: i for i, c in enumerate(_B58)}


def _checksum_ok(raw: bytes) -> bool:
    digest = hashlib.sha256(
        hashlib.sha256(raw[:-4]).digest()).digest()
    return digest[:4] == raw[-4:]


def recover_wif(template: str, address: str = None,
                limit: int = None) -> dict:
    """template: a WIF string with '?' at unknown
    positions. Enumerates completions, keeps those with
    a valid checksum (and matching address, if given)."""
    unknown = [i for i, c in enumerate(template) if c == "?"]
    n = len(template)
    # value of the string as a base58 number, unknowns = 0
    base = 0
    for i, c in enumerate(template):
        if c != "?":
            base += _DIGIT[c] * 58 ** (n - 1 - i)
    places = [58 ** (n - 1 - i) for i in unknown]
    total = 58 ** len(unknown)
    if limit is not None:
        total = min(total, limit)
    # byte length of a compressed WIF (38) or uncompressed (37)
    nbytes = 38 if n >= 52 else 37
    found, survivors, tried = [], 0, 0
    start = time.time()
    for combo in itertools.product(range(58),
                                   repeat=len(unknown)):
        if tried >= total:
            break
        tried += 1
        value = base
        for d, place in zip(combo, places):
            value += d * place
        try:
            raw = value.to_bytes(nbytes, "big")
        except OverflowError:
            continue
        if raw[0] != 0x80 or not _checksum_ok(raw):
            continue
        survivors += 1
        key = int.from_bytes(raw[1:33], "big")
        if address is None or address_of(key) == address:
            chars = list(template)
            for pos, d in zip(unknown, combo):
                chars[pos] = _B58[d]
            found.append({"wif": "".join(chars), "key": key})
            if address is not None:
                break
    elapsed = time.time() - start
    return {"found": found, "tried": tried,
            "checksum_survivors": survivors,
            "seconds": elapsed,
            "rate_per_second": tried / elapsed if elapsed else 0}


def feasibility(rate_per_second: float) -> list:
    """The cliff, at a measured enumeration rate."""
    rows = []
    for k in (2, 3, 4, 5, 6, 8, 12, 20):
        candidates = 58 ** k
        rows.append({
            "unknown_chars": k,
            "candidates": candidates,
            "expected_checksum_survivors": candidates / 2 ** 32,
            "years_at_rate": candidates / rate_per_second
            / (365.25 * 24 * 3600),
        })
    return rows


def wif_recovery_demo(unknown_chars: int = 4) -> dict:
    priv = 0xB17C01B17C01B17C01B17C01B17C01B17C01B17C01B17C0
    full = wif(priv)
    addr = address_of(priv)
    # blank characters in the middle (positions known,
    # as with a smudged printout)
    chars = list(full)
    start = 20
    for i in range(start, start + unknown_chars):
        chars[i] = "?"
    template = "".join(chars)
    result = recover_wif(template, address=addr)
    return {
        "template": template,
        "recovered": bool(result["found"])
        and result["found"][0]["wif"] == full,
        "tried": result["tried"],
        "seconds": round(result["seconds"], 2),
        "rate_per_second": round(result["rate_per_second"]),
        "feasibility": feasibility(result["rate_per_second"]),
    }
