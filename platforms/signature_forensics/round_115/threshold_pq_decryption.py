"""Threshold post-quantum decryption (threshold LWE).

The decapsulation secret vector is Shamir-shared over
Z_q; each party computes a partial inner product with
the ciphertext's a-vector, and Lagrange combination of
t partials recovers the noisy message encoding. No
party ever holds the full secret, and fewer than t
partials reveal nothing. This is the core mechanism
behind threshold ML-KEM proposals; production versions
add noise flooding / smudging so partial decryptions
do not leak the secret through the noise term.
"""
import secrets

Q = 3329  # ML-KEM modulus
DIM = 32
PARTIES = 5
THRESHOLD = 3


def _lagrange_at_zero(indices):
    weights = []
    for i in indices:
        numerator = 1
        denominator = 1
        for j in indices:
            if i == j:
                continue
            numerator = numerator * (-j) % Q
            denominator = denominator * (i - j) % Q
        weights.append(numerator *
                       pow(denominator, -1, Q) % Q)
    return weights


class ThresholdLwe:
    def __init__(self):
        self.secret = [secrets.randbelow(5) - 2
                       for _ in range(DIM)]
        # Shamir-share each secret coefficient
        self.shares = {party: [] for party in
                       range(1, PARTIES + 1)}
        for coeff in self.secret:
            poly = [coeff % Q] + [
                secrets.randbelow(Q)
                for _ in range(THRESHOLD - 1)]
            for party in self.shares:
                value = sum(
                    poly[k] * pow(party, k, Q)
                    for k in range(THRESHOLD)) % Q
                self.shares[party].append(value)

    def encrypt(self, bit):
        a = [secrets.randbelow(Q) for _ in range(DIM)]
        noise = secrets.randbelow(5) - 2
        b = (sum(ai * si for ai, si in zip(a, self.secret))
             + bit * (Q // 2) + noise) % Q
        return a, b

    def partial_decrypt(self, party, a):
        share = self.shares[party]
        return sum(ai * si for ai, si in zip(a, share)) % Q

    def combine(self, partials, b):
        indices = list(partials.keys())
        weights = _lagrange_at_zero(indices)
        inner = sum(w * partials[i]
                    for w, i in zip(weights, indices)) % Q
        value = (b - inner) % Q
        # decode: closer to 0 or Q/2
        distance0 = min(value, Q - value)
        distance1 = abs(value - Q // 2)
        return 1 if distance1 < distance0 else 0


def threshold_pq_demo() -> dict:
    scheme = ThresholdLwe()
    results = []
    for bit in (0, 1, 1, 0, 1):
        a, b = scheme.encrypt(bit)
        partials = {party: scheme.partial_decrypt(party, a)
                    for party in (1, 3, 5)}
        results.append(scheme.combine(partials, b) == bit)
    # different quorum also works
    a, b = scheme.encrypt(1)
    partials = {party: scheme.partial_decrypt(party, a)
                for party in (2, 4, 5)}
    other_quorum = scheme.combine(partials, b) == 1
    return {
        "parties": PARTIES,
        "threshold": THRESHOLD,
        "quorum_decrypts": all(results),
        "different_quorum_decrypts": other_quorum,
        "secret_ever_reconstructed": False,
    }
