"""BBS signatures over BLS12-381 with selective disclosure.

Issuer signs a vector of messages once; holder later
proves possession and reveals only a chosen subset,
unlinkably. Signature: A = (P1 + s*Q1 + sum m_i H_i)
divided by (x + e), verified by pairing. The proof
randomizes A and gives a Schnorr-style proof of
knowledge of e, s and the hidden messages against
Abar = B' - e*A', checked by e(A', w) = e(Abar, P2).

BBS-style construction following the IETF draft's
algebra; generator derivation is try-and-increment
hash-to-curve here rather than the draft's hash-to-
curve suite, and pseudonym features are omitted.
"""
import hashlib
import secrets

from platforms.signature_forensics.bls12_381 import (
    FP, FP2, G1_GENERATOR, G2_GENERATOR, P_FIELD,
    R_ORDER, pairing_product, point_add, point_mul)

R = R_ORDER


# G1 cofactor (x-1)^2/3 for x = -15132376222941642752;
# clearing it puts hash-derived points in the prime-order
# subgroup, without which scalar reduction mod r breaks
# the proof algebra.
G1_COFACTOR = (15132376222941642752 + 1) ** 2 // 3


def hash_to_g1(label: bytes):
    counter = 0
    while True:
        digest = hashlib.sha256(
            label + counter.to_bytes(4, "big")).digest()
        x = int.from_bytes(digest, "big") % P_FIELD
        y2 = (pow(x, 3, P_FIELD) + 4) % P_FIELD
        y = pow(y2, (P_FIELD + 1) // 4, P_FIELD)
        if y * y % P_FIELD == y2:
            point = (x, y if y % 2 == 0
                     else P_FIELD - y)
            cleared = point_mul(FP, G1_COFACTOR, point, 4)
            if cleared is not None:
                return cleared
        counter += 1


Q1 = hash_to_g1(b"bbs/Q1")


def generators(count):
    return [hash_to_g1(b"bbs/H" + i.to_bytes(4, "big"))
            for i in range(count)]


def g1_add(p, q):
    if p is None:
        return q
    if q is None:
        return p
    return point_add(FP, p, q, 4)


def g1_mul(scalar, point):
    return point_mul(FP, scalar % R, point, 4)


def message_scalar(message: bytes) -> int:
    return int.from_bytes(
        hashlib.sha256(b"bbs/msg" + message).digest(),
        "big") % R


def keygen():
    secret = secrets.randbelow(R - 1) + 1
    public = point_mul(FP2, secret, G2_GENERATOR, (4, 4))
    return secret, public


def sign(secret, messages):
    scalars = [message_scalar(m) for m in messages]
    h = generators(len(messages))
    e = secrets.randbelow(R)
    s = secrets.randbelow(R)
    b_point = g1_add(G1_GENERATOR, g1_mul(s, Q1))
    for scalar, gen in zip(scalars, h):
        b_point = g1_add(b_point, g1_mul(scalar, gen))
    a_point = g1_mul(pow(secret + e, R - 2, R), b_point)
    return {"a": a_point, "e": e, "s": s}


def verify(public, messages, signature) -> bool:
    scalars = [message_scalar(m) for m in messages]
    h = generators(len(messages))
    b_point = g1_add(G1_GENERATOR,
                     g1_mul(signature["s"], Q1))
    for scalar, gen in zip(scalars, h):
        b_point = g1_add(b_point, g1_mul(scalar, gen))
    # e(A, w + e*P2) == e(B, P2)
    w_plus_e = point_add(
        FP2, public,
        point_mul(FP2, signature["e"], G2_GENERATOR,
                  (4, 4)), (4, 4))
    neg_b = (b_point[0], (-b_point[1]) % P_FIELD)
    from platforms.signature_forensics.bls12_381 import FP12
    return pairing_product([
        (signature["a"], w_plus_e),
        (neg_b, G2_GENERATOR)]) == FP12.one


def _challenge(*parts) -> int:
    digest = hashlib.sha256()
    for part in parts:
        if isinstance(part, tuple):
            digest.update(part[0].to_bytes(48, "big"))
            digest.update(part[1].to_bytes(48, "big"))
        elif isinstance(part, int):
            digest.update(part.to_bytes(8, "big"))
        else:
            digest.update(part)
    return int.from_bytes(digest.digest(), "big") % R


def create_proof(signature, messages, disclosed_indices):
    scalars = [message_scalar(m) for m in messages]
    h = generators(len(messages))
    disclosed = sorted(disclosed_indices)
    hidden = [i for i in range(len(messages))
              if i not in disclosed]
    r = secrets.randbelow(R - 1) + 1
    b_point = g1_add(G1_GENERATOR,
                     g1_mul(signature["s"], Q1))
    for scalar, gen in zip(scalars, h):
        b_point = g1_add(b_point, g1_mul(scalar, gen))
    a_prime = g1_mul(r, signature["a"])
    b_prime = g1_mul(r, b_point)
    a_bar = g1_add(
        b_prime,
        g1_mul(-signature["e"], a_prime))
    # Abar = r*(P1 + sum_D m_i H_i) + (r s) Q1
    #        + sum_U (r m_i) H_i - e A'
    base = G1_GENERATOR
    for i in disclosed:
        base = g1_add(base, g1_mul(scalars[i], h[i]))
    witnesses = [r, r * signature["s"] % R]
    witnesses += [r * scalars[i] % R for i in hidden]
    witnesses.append(signature["e"])
    bases = [base, Q1] + [h[i] for i in hidden] + \
        [(a_prime[0], (-a_prime[1]) % P_FIELD)]
    blindings = [secrets.randbelow(R)
                 for _ in witnesses]
    commitment = None
    for blind, base_point in zip(blindings, bases):
        commitment = g1_add(
            commitment, g1_mul(blind, base_point))
    challenge = _challenge(
        a_prime, a_bar, commitment,
        b",".join(messages[i] for i in disclosed))
    responses = [(blind + challenge * witness) % R
                 for blind, witness in
                 zip(blindings, witnesses)]
    return {
        "a_prime": a_prime, "a_bar": a_bar,
        "commitment": commitment,
        "responses": responses,
        "disclosed_indices": disclosed,
        "message_count": len(messages),
    }


def verify_proof(public, disclosed_messages, proof) -> bool:
    # disclosed_messages: dict index -> message bytes
    count = proof["message_count"]
    h = generators(count)
    disclosed = sorted(disclosed_messages)
    if disclosed != proof["disclosed_indices"]:
        return False
    hidden = [i for i in range(count) if i not in disclosed]
    base = G1_GENERATOR
    for i in disclosed:
        base = g1_add(base, g1_mul(
            message_scalar(disclosed_messages[i]), h[i]))
    a_prime, a_bar = proof["a_prime"], proof["a_bar"]
    bases = [base, Q1] + [h[i] for i in hidden] + \
        [(a_prime[0], (-a_prime[1]) % P_FIELD)]
    challenge = _challenge(
        a_prime, a_bar, proof["commitment"],
        b",".join(disclosed_messages[i]
                  for i in disclosed))
    lhs = None
    for response, base_point in zip(proof["responses"],
                                    bases):
        lhs = g1_add(lhs, g1_mul(response, base_point))
    rhs = g1_add(proof["commitment"],
                 g1_mul(challenge, a_bar))
    if lhs != rhs:
        return False
    # e(A', w) == e(Abar, P2)
    neg_a_bar = (a_bar[0], (-a_bar[1]) % P_FIELD)
    from platforms.signature_forensics.bls12_381 import FP12
    return pairing_product([
        (a_prime, public),
        (neg_a_bar, G2_GENERATOR)]) == FP12.one


def bbs_demo() -> dict:
    import time
    start = time.time()
    secret, public = keygen()
    messages = [b"name:example", b"dob:1990-01-01",
                b"country:XX", b"license:full"]
    signature = sign(secret, messages)
    full_valid = verify(public, messages, signature)
    proof = create_proof(signature, messages, [2, 3])
    proof_valid = verify_proof(
        public, {2: messages[2], 3: messages[3]}, proof)
    wrong = verify_proof(
        public, {2: b"country:YY", 3: messages[3]},
        proof)
    return {
        "messages_signed": len(messages),
        "full_signature_valid": full_valid,
        "selective_disclosure_valid": proof_valid,
        "wrong_disclosed_message_rejected": not wrong,
        "seconds": round(time.time() - start, 2),
    }
