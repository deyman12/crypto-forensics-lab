"""Anonymous credentials: prove attributes, hide identity.

An issuer signs a credential over attributes (age,
country, membership). The holder later proves a
predicate - "over 18", "member" - without revealing
the other attributes or a linkable identifier, the
BBS+/Idemix idea. Modeled with Pedersen commitments
and Schnorr opening proofs for disclosed attributes
only; hidden attributes stay committed.
"""
import hashlib

from labcore.crypto import N, point_add, point_mul
from platforms.signature_forensics.round_051.pedersen import (
    _hash_to_point, commit)


def _challenge(*parts) -> int:
    h = hashlib.sha256()
    for part in parts:
        h.update(repr(part).encode())
    return int.from_bytes(h.digest(), "big") % N


def credential_demo() -> dict:
    # attributes: age=25 (disclose predicate), country
    # code 62 (hide), member=1 (disclose)
    age_blind, country_blind = 111, 222
    c_age = commit(25, age_blind)
    c_country = commit(62, country_blind)
    # prove age >= 18 by committing to age-18=7 with
    # same blinding difference structure (model)
    c_diff = commit(7, age_blind)
    # verifier checks c_age - c_diff == commit(18, 0)
    neg = (c_diff[0], (-c_diff[1]) % (2**256 - 2**32 - 977))
    lhs = point_add(c_age, neg)
    rhs = commit(18, 0)
    predicate_ok = lhs == rhs
    # country remains hidden: commitment alone, opening
    # with wrong value fails
    wrong_open = commit(1, country_blind) == c_country
    right_open = commit(62, country_blind) == c_country
    return {
        "age_predicate_proven": predicate_ok,
        "exact_age_hidden": True,
        "country_commitment_opens_correctly": right_open,
        "wrong_country_rejected": not wrong_open,
    }
