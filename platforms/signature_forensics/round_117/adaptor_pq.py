"""Adaptor signatures, post-quantum edition.

An adaptor (pre-)signature is valid only against a
statement Y; publishing the witness w for Y turns it
into a valid ordinary signature - and whoever adapts
it reveals w. Atomic swaps use this: the pre-signature
on one chain reveals the secret that unlocks the other.
Here the construction is the lattice analogue of
Schnorr adaptors, built on the lab's module-lattice
signature: pre-signature z' = y + c*s + w where Y =
A*w is the statement, and z = z' - w is the adapted
signature.
"""
import secrets

from platforms.signature_forensics.round_113.lattice_signature import (
    BETA, GAMMA, N, _challenge_rounded, _far_from_boundary,
    _matvec, _small_poly, keygen, poly_add, poly_mul,
    poly_sub)


def adaptor_pre_sign(secret, public, message, witness):
    """witness: small polynomial vector with public
    statement Y = A*witness."""
    statement = _matvec(witness)
    attempts = 0
    while True:
        attempts += 1
        y = [[secrets.randbelow(2 * GAMMA) - GAMMA
              for _ in range(N)] for _ in range(2)]
        w_pre = [poly_add(a, b) for a, b in
                 zip(_matvec(y), statement)]
        if not _far_from_boundary(w_pre):
            continue
        challenge = _challenge_rounded(w_pre, message)
        z_pre = [poly_add(y[i], poly_mul(challenge,
                                         secret[i]))
                 for i in range(2)]
        z_pre = [poly_add(z, w) for z, w in
                 zip(z_pre, witness)]
        centered = [[(v % 8380417) - 8380417
                     if v % 8380417 > 8380417 // 2 else
                     v % 8380417 for v in poly]
                    for poly in z_pre]
        if max(abs(v) for poly in centered
               for v in poly) < GAMMA - BETA:
            return {"z_pre": centered,
                    "challenge": challenge,
                    "statement": statement,
                    "attempts": attempts}


def pre_verify(public, message, pre_signature) -> bool:
    z_pre = pre_signature["z_pre"]
    challenge = pre_signature["challenge"]
    if max(abs(v) for poly in z_pre for v in poly) >= GAMMA:
        return False
    az = _matvec([[v % 8380417 for v in poly]
                  for poly in z_pre])
    w_prime = [poly_sub(az[i],
                        poly_mul(challenge, public[i]))
               for i in range(len(public))]
    # w' = A*y + A*w - c*e, rounded challenge binding
    return _challenge_rounded(w_prime, message) == challenge


def _centered(value):
    value %= 8380417
    return value - 8380417 if value > 8380417 // 2 else value


def adapt(pre_signature, witness):
    z = [[_centered(v) for v in poly]
         for poly in [poly_sub(z_pre, w) for z_pre, w in
                      zip(pre_signature["z_pre"], witness)]]
    return {"z": z, "challenge": pre_signature["challenge"]}


def verify(public, message, signature, statement=None) -> bool:
    z = signature["z"]
    challenge = signature["challenge"]
    if max(abs(v) for poly in z for v in poly) >= GAMMA:
        return False
    az = _matvec([[v % 8380417 for v in poly]
                  for poly in z])
    w_prime = [poly_sub(az[i],
                        poly_mul(challenge, public[i]))
               for i in range(len(public))]
    if statement is not None:
        # adapted signature verifies against the same
        # challenge bound to w_pre = A*y + statement
        w_prime = [poly_add(a, b) for a, b in
                   zip(w_prime, statement)]
    return _challenge_rounded(w_prime, message) == challenge


def adaptor_pq_demo() -> dict:
    secret, public = keygen()
    message = b"atomic swap pre-signature"
    witness = [_small_poly() for _ in range(2)]
    pre_signature = adaptor_pre_sign(
        secret, public, message, witness)
    pre_valid = pre_verify(public, message, pre_signature)
    signature = adapt(pre_signature, witness)
    adapted_valid = verify(public, message, signature,
                           statement=pre_signature["statement"])
    # adapting reveals the witness: z' - z = w
    revealed = [[(z_pre - z) % 8380417
                 for z_pre, z in zip(p_pre, p_z)]
                for p_pre, p_z in
                zip(pre_signature["z_pre"],
                    signature["z"])]
    witness_mod = [[w % 8380417 for w in poly]
                   for poly in witness]
    return {
        "pre_signature_valid": pre_valid,
        "adapted_signature_valid": adapted_valid,
        "adapting_reveals_witness": revealed == witness_mod,
        "attempts": pre_signature["attempts"],
    }
