"""Mimblewimble: cut-through and kernel excess.

No addresses, no amounts: outputs are Pedersen
commitments, each transaction carries a kernel whose
excess (sum of input blindings minus output blindings)
signs the fee with Schnorr. Blocks aggregate all
transactions and cut through intermediate outputs
created and spent inside the block, leaving only
kernels and the final UTXO set - history compresses
dramatically while balance remains verifiable.
"""
import hashlib
import secrets

from labcore.crypto import G, N, point_add, point_mul
from platforms.signature_forensics.round_116.confidential_tx import (
    commit)


def _schnorr_sign(secret, message):
    nonce = secrets.randbelow(N - 1) + 1
    commitment = point_mul(nonce, G)
    challenge = int.from_bytes(hashlib.sha256(
        commitment[0].to_bytes(32, "big") +
        message).digest(), "big") % N
    response = (nonce + challenge * secret) % N
    return commitment, response


def _schnorr_verify(public, message, signature):
    commitment, response = signature
    challenge = int.from_bytes(hashlib.sha256(
        commitment[0].to_bytes(32, "big") +
        message).digest(), "big") % N
    return point_mul(response, G) == point_add(
        commitment, point_mul(challenge, public))


class Transaction:
    def __init__(self, inputs, outputs, fee):
        """inputs/outputs: lists of (amount, blinding)."""
        self.input_commitments = [
            commit(amount, blinding)
            for amount, blinding in inputs]
        self.output_commitments = [
            commit(amount, blinding)
            for amount, blinding in outputs]
        self.fee = fee
        excess_secret = (sum(b for _a, b in inputs) -
                         sum(b for _a, b in outputs)) % N
        self.excess = point_mul(excess_secret, G)
        self.kernel_signature = _schnorr_sign(
            excess_secret,
            b"fee:" + fee.to_bytes(8, "big"))

    def verify(self):
        # balance: inputs - outputs - fee*H = excess
        from platforms.signature_forensics.round_116.confidential_tx import H
        total = None
        for point in self.input_commitments:
            total = point if total is None else point_add(
                total, point)
        for point in self.output_commitments:
            total = point_add(total,
                              point_mul(-1 % N, point))
        total = point_add(
            total, point_mul(-self.fee % N, H))
        return total == self.excess and _schnorr_verify(
            self.excess,
            b"fee:" + self.fee.to_bytes(8, "big"),
            self.kernel_signature)


def mimblewimble_demo() -> dict:
    # Alice pays Bob 40 (fee 1), Bob pays Carol 39 (fee 0)
    alice_input = (100, secrets.randbelow(N))
    bob_output = (40, secrets.randbelow(N))
    alice_change = (59, secrets.randbelow(N))
    tx1 = Transaction([alice_input],
                      [bob_output, alice_change], fee=1)
    carol_output = (39, secrets.randbelow(N))
    tx2 = Transaction([bob_output], [carol_output],
                      fee=1)
    # cut-through: Bob's output created and spent in
    # the same block disappears; block keeps kernels,
    # Alice's input, change, and Carol's output
    block_inputs = tx1.input_commitments
    block_outputs = [tx1.output_commitments[1],
                     tx2.output_commitments[0]]
    kernels = [(tx1.excess, tx1.fee),
               (tx2.excess, tx2.fee)]
    return {
        "tx1_valid": tx1.verify(),
        "tx2_valid": tx2.verify(),
        "outputs_before_cut_through": 3,
        "outputs_after_cut_through": len(block_outputs),
        "kernels_retained": len(kernels),
        "addresses_on_chain": 0,
        "amounts_on_chain": 0,
    }
