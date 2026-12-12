"""SPDZ authenticated secret sharing MPC.

Values are additively shared with a MAC under a global
key that is itself shared: share of x plus share of
alpha*x. Addition is local; multiplication consumes a
precomputed Beaver triple from the offline phase and
opens two masked values. Opening checks the MAC, so a
party that tampers with its share is caught - SPDZ
gives security with abort against a dishonest majority.
Field is the secp256k1 scalar field for convenience.
"""
import secrets

from labcore.crypto import N


class Spdz:
    def __init__(self, parties: int = 3):
        self.parties = parties
        self.alpha_shares = [secrets.randbelow(N)
                             for _ in range(parties)]
        self.alpha = sum(self.alpha_shares) % N

    def share(self, value: int):
        shares = [secrets.randbelow(N)
                  for _ in range(self.parties - 1)]
        shares.append((value - sum(shares)) % N)
        mac_total = self.alpha * value % N
        mac_shares = [secrets.randbelow(N)
                      for _ in range(self.parties - 1)]
        mac_shares.append((mac_total - sum(mac_shares)) % N)
        return list(zip(shares, mac_shares))

    def add(self, x_shares, y_shares):
        return [((x + y) % N, (mx + my) % N)
                for (x, mx), (y, my)
                in zip(x_shares, y_shares)]

    def add_public(self, x_shares, public: int):
        result = list(x_shares)
        value, mac = result[0]
        result[0] = ((value + public) % N,
                     (mac + self.alpha_shares[0] * public)
                     % N)
        for i in range(1, self.parties):
            value, mac = result[i]
            result[i] = (value,
                         (mac + self.alpha_shares[i] *
                          public) % N)
        return result

    def beaver_triple(self):
        a = secrets.randbelow(N)
        b = secrets.randbelow(N)
        return (self.share(a), self.share(b),
                self.share(a * b % N))

    def open_value(self, shares):
        value = sum(v for v, _m in shares) % N
        mac = sum(m for _v, m in shares) % N
        if mac != self.alpha * value % N:
            raise ValueError("MAC check failed: cheating")
        return value

    def multiply(self, x_shares, y_shares, triple):
        a_shares, b_shares, c_shares = triple
        # open d = x - a, e = y - b (masked, safe)
        d = self.open_value(self.add(
            x_shares,
            [((-v) % N, (-m) % N) for v, m in a_shares]))
        e = self.open_value(self.add(
            y_shares,
            [((-v) % N, (-m) % N) for v, m in b_shares]))
        # xy = c + d*b + e*a + d*e
        result = c_shares
        result = self.add(result, [
            (d * v % N, d * m % N) for v, m in b_shares])
        result = self.add(result, [
            (e * v % N, e * m % N) for v, m in a_shares])
        result = self.add_public(result, d * e % N)
        return result


def spdz_demo() -> dict:
    spdz = Spdz(parties=3)
    x = spdz.share(7)
    y = spdz.share(11)
    z = spdz.share(5)
    product = spdz.multiply(x, y, spdz.beaver_triple())
    total = spdz.add(product, z)
    result = spdz.open_value(total)
    # cheating: party 0 tampers with its share of result
    tampered = list(total)
    value, mac = tampered[0]
    tampered[0] = ((value + 1) % N, mac)
    try:
        spdz.open_value(tampered)
        cheating_detected = False
    except ValueError:
        cheating_detected = True
    return {
        "parties": 3,
        "computation": "7*11+5",
        "result": result,
        "result_correct": result == 82,
        "cheating_detected": cheating_detected,
    }
