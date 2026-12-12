"""Indistinguishability obfuscation: candidates and status.

iO promises that obfuscations of two functionally
identical circuits are indistinguishable - a compiler
that hides everything except functionality, from which
public-key encryption, deniable encryption and much of
cryptography follow. This module implements the two
constructions that do exist at toy scale - point
function obfuscation by hashing, and lockable
obfuscation - and records why general iO remains
impractical: multilinear-map candidates fell to
zeroizing attacks, and the 2020 Jain-Lin-Sahai
construction from well-studied assumptions has
astronomical concrete parameters.
"""
import hashlib
import hmac
import secrets


def obfuscate_point(secret_point: bytes, payload: bytes):
    """Lockable obfuscation of a point function:
    releases payload only on the exact secret input."""
    digest = hashlib.sha256(
        b"io/point" + secret_point).digest()
    key = hashlib.sha256(
        b"io/key" + secret_point).digest()
    stream = b""
    counter = 0
    while len(stream) < len(payload):
        stream += hmac.new(
            key, counter.to_bytes(4, "big"),
            hashlib.sha256).digest()
        counter += 1
    locked = bytes(a ^ b for a, b in zip(payload, stream))
    return {"digest": digest, "locked": locked}


def evaluate_point(obfuscated, candidate: bytes):
    digest = hashlib.sha256(
        b"io/point" + candidate).digest()
    if not hmac.compare_digest(digest,
                               obfuscated["digest"]):
        return None
    key = hashlib.sha256(b"io/key" + candidate).digest()
    stream = b""
    counter = 0
    locked = obfuscated["locked"]
    while len(stream) < len(locked):
        stream += hmac.new(
            key, counter.to_bytes(4, "big"),
            hashlib.sha256).digest()
        counter += 1
    return bytes(a ^ b for a, b in zip(locked, stream))


CANDIDATE_HISTORY = [
    ("2013 Garg-Gentry-Halevi-Raykova-Sahai-Waters",
     "first candidate from multilinear maps"),
    ("2015-2017 zeroizing attacks",
     "CLT13/GGH13-style maps broken by zeroizing"),
    ("2020 Jain-Lin-Sahai",
     "iO from well-studied assumptions (LPN, PRGs in "
     "NC0, DLIN); parameters astronomical"),
    ("today",
     "no practical general-purpose iO; special-purpose "
     "obfuscation (point, lockable, compute-and-compare) "
     "is deployable"),
]


def io_demo() -> dict:
    secret_point = secrets.token_bytes(32)
    payload = b"the locked message"
    obfuscated = obfuscate_point(secret_point, payload)
    correct = evaluate_point(obfuscated, secret_point)
    wrong = evaluate_point(obfuscated,
                           secrets.token_bytes(32))
    return {
        "correct_input_unlocks": correct == payload,
        "wrong_input_rejected": wrong is None,
        "candidate_milestones": len(CANDIDATE_HISTORY),
        "general_io_practical": False,
    }
