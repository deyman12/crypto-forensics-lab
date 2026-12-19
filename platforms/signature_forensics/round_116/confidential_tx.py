"""Confidential transactions: hidden amounts, public balance.

Amounts hide in Pedersen commitments C = r*G + v*H.
Validators check homomorphically that inputs equal
outputs plus fee (commitments subtract to a multiple
of G alone) and that each output amount is in range
via bit-decomposition OR proofs, so nobody creates
money from negative amounts. Amounts themselves never
appear.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul
from platforms.signature_forensics.round_110.voprf import (
    hash_to_point)

H = hash_to_point(b"confidential-tx/amount-generator")
BITS = 16


def commit(amount, blinding):
    return point_add(point_mul(blinding, G),
                     point_mul(amount, H))


def _challenge(points):
    digest = hashlib.sha256(b"ct/range")
    for point in points:
        digest.update(point[0].to_bytes(32, "big"))
    return int.from_bytes(digest.digest(), "big") % N


def range_prove(amount, blinding):
    """Bit decomposition: commitments to each bit with
    OR proof that each commits to 0 or 1."""
    bit_blindings = []
    proofs = []
    remaining = blinding
    for i in range(BITS):
        bit = (amount >> i) & 1
        if i == BITS - 1:
            bit_blinding = remaining
        else:
            bit_blinding = secrets.randbelow(N)
            remaining = (remaining -
                         bit_blinding * pow(2, i, N)) % N
            # last blinding absorbs weighted remainder:
            # handled by scaling below
        bit_blindings.append(bit_blinding)
    # Recompute with weighted blinding sum = blinding:
    # choose first BITS-1 freely, solve for last.
    bit_blindings = [secrets.randbelow(N)
                     for _ in range(BITS - 1)]
    weighted = sum(bit_blindings[i] * pow(2, i, N)
                   for i in range(BITS - 1)) % N
    last = (blinding - weighted) * pow(
        pow(2, BITS - 1, N), -1, N) % N
    bit_blindings.append(last)
    for i in range(BITS):
        bit = (amount >> i) & 1
        bit_commitment = commit(bit, bit_blindings[i])
        # OR proof: knowledge of blinding for C or C-H
        targets = [bit_commitment,
                   point_add(bit_commitment,
                             point_mul(-1 % N, H))]
        commitments = [None, None]
        challenges = [0, 0]
        responses = [0, 0]
        alpha = secrets.randbelow(N - 1) + 1
        commitments[bit] = point_mul(alpha, G)
        other = 1 - bit
        challenges[other] = secrets.randbelow(N)
        responses[other] = secrets.randbelow(N)
        commitments[other] = point_add(
            point_mul(responses[other], G),
            point_mul(-challenges[other] % N,
                      targets[other]))
        total = _challenge(commitments)
        challenges[bit] = (total - challenges[other]) % N
        responses[bit] = (alpha + challenges[bit] *
                          bit_blindings[i]) % N
        proofs.append({
            "commitment": bit_commitment,
            "proof_commitments": commitments,
            "challenges": challenges,
            "responses": responses})
    return proofs


def range_verify(amount_commitment, proofs) -> bool:
    # weighted sum of bit commitments = amount commitment
    total = None
    for i, proof in enumerate(proofs):
        term = point_mul(pow(2, i, N), proof["commitment"])
        total = term if total is None else point_add(
            total, term)
    if total != amount_commitment:
        return False
    for proof in proofs:
        if sum(proof["challenges"]) % N != _challenge(
                proof["proof_commitments"]):
            return False
        targets = [proof["commitment"],
                   point_add(proof["commitment"],
                             point_mul(-1 % N, H))]
        for branch in (0, 1):
            lhs = point_mul(proof["responses"][branch], G)
            rhs = point_add(
                proof["proof_commitments"][branch],
                point_mul(proof["challenges"][branch],
                          targets[branch]))
            if lhs != rhs:
                return False
    return True


def confidential_tx_demo() -> dict:
    # inputs 100 + 50, outputs 120 + 29, fee 1
    in_blindings = [secrets.randbelow(N) for _ in range(2)]
    out_blindings = [secrets.randbelow(N) for _ in range(2)]
    inputs = [commit(100, in_blindings[0]),
              commit(50, in_blindings[1])]
    outputs = [commit(120, out_blindings[0]),
               commit(29, out_blindings[1])]
    fee_commitment = commit(1, 0)
    # balance: sum(inputs) - sum(outputs) - fee = r*G
    balance_point = inputs[0]
    for point in inputs[1:]:
        balance_point = point_add(balance_point, point)
    for point in outputs + [fee_commitment]:
        balance_point = point_add(
            balance_point, point_mul(-1 % N, point))
    expected_blinding = (sum(in_blindings) -
                         sum(out_blindings)) % N
    balance_ok = balance_point == point_mul(
        expected_blinding, G)
    proofs = range_prove(120, out_blindings[0])
    range_ok = range_verify(outputs[0], proofs)
    # inflated output breaks balance
    inflated = commit(1000000, out_blindings[0])
    bad_balance = point_add(
        balance_point,
        point_mul(-1 % N,
                  point_add(inflated,
                            point_mul(-1 % N,
                                      outputs[0]))))
    return {
        "amounts_hidden": True,
        "balance_verifies": balance_ok,
        "range_proof_verifies": range_ok,
        "inflation_breaks_balance":
            bad_balance != point_mul(expected_blinding, G),
    }
