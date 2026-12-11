"""RSA accumulators: one value commits to a whole set.

Accumulate primes x_i into A = g^(prod x_i) mod N.
A membership witness for x_j is g^(prod of the rest):
raising it to x_j rebuilds A, proving membership
without revealing the set. Verification is one
exponentiation regardless of set size - the property
that makes accumulators attractive for stateless
validation, where a node proves its coins exist
against a single accumulator value instead of holding
the whole UTXO set. Demo modulus is small; production
needs a trusted or class-group setup so nobody knows
the factorization.
"""


class Accumulator:
    def __init__(self, modulus: int, generator: int = 2):
        self.modulus = modulus
        self.generator = generator
        self.members = []

    def add(self, prime: int):
        self.members.append(prime)

    @property
    def value(self) -> int:
        exponent = 1
        for prime in self.members:
            exponent *= prime
        return pow(self.generator, exponent, self.modulus)

    def witness(self, prime: int) -> int:
        exponent = 1
        for member in self.members:
            if member != prime:
                exponent *= member
        return pow(self.generator, exponent, self.modulus)

    def verify(self, prime: int, witness: int) -> bool:
        return pow(witness, prime, self.modulus) == self.value


def accumulator_demo() -> dict:
    # demo modulus: product of two Mersenne primes
    modulus = (2 ** 127 - 1) * (2 ** 107 - 1)
    acc = Accumulator(modulus)
    primes = [3, 5, 7, 11, 13, 17, 19, 23]
    for prime in primes:
        acc.add(prime)
    witness = acc.witness(13)
    member_ok = acc.verify(13, witness)
    # a non-member cannot forge: witness for 13 does not
    # verify for 29
    forged = acc.verify(29, witness)
    # batch: removing a member changes the value
    before = acc.value
    acc.members.remove(23)
    changed = acc.value != before
    return {
        "members": len(primes),
        "membership_verifies": member_ok,
        "non_member_rejected": not forged,
        "value_changes_on_removal": changed,
        "witness_bytes": (witness.bit_length() + 7) // 8,
    }
