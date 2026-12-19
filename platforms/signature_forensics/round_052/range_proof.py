"""Range proofs: a committed value is in range, nothing more.

Homomorphic commitments (Round 51) prove balance, but
a negative output - value near the group order - would
let a sender create money while balancing perfectly.
Range proofs close that hole: decompose the value into
bits, commit to each bit, prove every bit commitment
opens to 0 or 1 with an OR-proof (a Schnorr proof for
the true branch, a simulated one for the false branch,
challenges summing to the Fiat-Shamir hash), and check
the weighted bit commitments sum to the value
commitment. Bulletproofs compress this to logarithmic
size; the bit-decomposition form here is the concept
they compress.
"""
import hashlib

from labcore.crypto import N, point_add, point_mul

from platforms.signature_forensics.round_051.pedersen import H, commit


def _enc(point) -> bytes:
    x, y = point
    return bytes([0x02 | (y & 1)]) + x.to_bytes(32, "big")


def _or_prove(bit: int, blinding: int, commitment,
              nonce: int, fake_challenge: int,
              fake_response: int) -> dict:
    # branch b: knowledge of blinding r with
    # C - bG = rH. Simulate the false branch, prove the
    # true one, split the Fiat-Shamir challenge.
    announcements = [None, None]
    false_branch = 1 - bit
    false_target = point_add(
        commitment,
        point_mul((-false_branch) % N))
    announcements[false_branch] = point_add(
        point_mul(fake_response, H),
        point_mul((-fake_challenge) % N, false_target))
    announcements[bit] = point_mul(nonce, H)
    total = int.from_bytes(hashlib.sha256(
        _enc(commitment) + _enc(announcements[0])
        + _enc(announcements[1])).digest(), "big") % N
    challenges = [0, 0]
    responses = [0, 0]
    challenges[false_branch] = fake_challenge
    responses[false_branch] = fake_response
    challenges[bit] = (total - fake_challenge) % N
    responses[bit] = (nonce
                      + challenges[bit] * blinding) % N
    return {"announcements": announcements,
            "challenges": challenges,
            "responses": responses}


def _or_verify(commitment, proof: dict) -> bool:
    total = int.from_bytes(hashlib.sha256(
        _enc(commitment) + _enc(proof["announcements"][0])
        + _enc(proof["announcements"][1])).digest(),
        "big") % N
    if sum(proof["challenges"]) % N != total:
        return False
    for branch in (0, 1):
        target = point_add(commitment,
                           point_mul((-branch) % N))
        lhs = point_mul(proof["responses"][branch], H)
        rhs = point_add(
            proof["announcements"][branch],
            point_mul(proof["challenges"][branch], target))
        if lhs != rhs:
            return False
    return True


def prove_range(value: int, blinding: int, bits: int = 16,
                seed: int = 7) -> dict:
    if not 0 <= value < 2 ** bits:
        raise ValueError("value out of range")
    bit_commitments = []
    proofs = []
    remaining = blinding
    # C_i = bit*G + r_i*H with sum 2^i r_i = blinding,
    # so the weighted sum of bit commitments equals the
    # value commitment; the last blinding is solved for.
    for i in range(bits):
        bit = (value >> i) & 1
        if i < bits - 1:
            r_i = (seed * (i + 3) * 7919) % N
            remaining = (remaining - r_i * (2 ** i)) % N
        else:
            r_i = remaining * pow(2 ** i, -1, N) % N
        c = commit(bit, r_i)
        bit_commitments.append(c)
        proofs.append(_or_prove(
            bit, r_i, c, nonce=seed + i * 104729,
            fake_challenge=seed * 31 + i,
            fake_response=seed * 17 + i * 3))
    return {"value_commitment": commit(value, blinding),
            "bit_commitments": bit_commitments,
            "proofs": proofs, "bits": bits}


def verify_range(proof: dict) -> bool:
    weighted = None
    for i, c in enumerate(proof["bit_commitments"]):
        if not _or_verify(c, proof["proofs"][i]):
            return False
        term = point_mul(2 ** i, c)
        weighted = term if weighted is None \
            else point_add(weighted, term)
    return weighted == proof["value_commitment"]


def range_proof_demo() -> dict:
    proof = prove_range(42000, blinding=123456, bits=16)
    verifies = verify_range(proof)
    # tamper: swap a bit commitment for a commitment to 2
    tampered = dict(proof)
    tampered["bit_commitments"] = list(
        proof["bit_commitments"])
    tampered["bit_commitments"][0] = commit(2, 999)
    try:
        prove_range(70000, blinding=1, bits=16)
        out_of_range_rejected = False
    except ValueError:
        out_of_range_rejected = True
    return {
        "bits": 16,
        "range_proof_verifies": verifies,
        "tampered_bit_rejected": not verify_range(tampered),
        "out_of_range_rejected": out_of_range_rejected,
    }
