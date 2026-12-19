"""Distributed key generation with complaints (Pedersen DKG).

No trusted dealer: every party deals a Feldman VSS of
a random contribution, shares are verified against
broadcast commitments, parties that deal invalid
shares are complained against and disqualified, and
the group secret is the sum of qualified contributions
- known to nobody. The group public key is the sum of
qualified constant-term commitments.
"""
import secrets

from labcore.crypto import G, N, point_add, point_mul

PARTIES = 5
THRESHOLD = 3


def _eval(poly, x):
    return sum(c * pow(x, k, N)
               for k, c in enumerate(poly)) % N


class Dealer:
    def __init__(self, index, cheat=False):
        self.index = index
        self.poly = [secrets.randbelow(N - 1) + 1] + [
            secrets.randbelow(N)
            for _ in range(THRESHOLD - 1)]
        self.commitments = [point_mul(c, G)
                            for c in self.poly]
        self.cheat = cheat

    def share_for(self, party):
        share = _eval(self.poly, party)
        if self.cheat and party == 2:
            share = (share + 1) % N
        return share


def verify_share(dealer, party, share):
    expected = None
    for k, commitment in enumerate(dealer.commitments):
        term = point_mul(pow(party, k, N), commitment)
        expected = term if expected is None else \
            point_add(expected, term)
    return point_mul(share, G) == expected


def run_dkg(cheating_dealer=None):
    dealers = [Dealer(i + 1, cheat=(i + 1 ==
                                    cheating_dealer))
               for i in range(PARTIES)]
    complaints = []
    qualified = []
    received = {party: {} for party in
                range(1, PARTIES + 1)}
    for dealer in dealers:
        valid = True
        for party in range(1, PARTIES + 1):
            share = dealer.share_for(party)
            received[party][dealer.index] = share
            if not verify_share(dealer, party, share):
                complaints.append((party, dealer.index))
                valid = False
        if valid:
            qualified.append(dealer)
    # final shares: sum over qualified dealers
    final_shares = {
        party: sum(received[party][d.index]
                   for d in qualified) % N
        for party in range(1, PARTIES + 1)}
    group_public = None
    for dealer in qualified:
        group_public = dealer.commitments[0] \
            if group_public is None else point_add(
                group_public, dealer.commitments[0])
    return {
        "qualified": [d.index for d in qualified],
        "complaints": complaints,
        "final_shares": final_shares,
        "group_public": group_public,
        "dealers": dealers,
    }


def dkg_demo() -> dict:
    result = run_dkg(cheating_dealer=4)
    # reconstruct group secret from 3 final shares and
    # check against group public key
    indices = [1, 2, 3]
    secret = 0
    for i in indices:
        numerator = 1
        denominator = 1
        for j in indices:
            if i == j:
                continue
            numerator = numerator * (-j) % N
            denominator = denominator * (i - j) % N
        weight = numerator * pow(denominator, -1, N) % N
        secret = (secret + weight *
                  result["final_shares"][i]) % N
    return {
        "parties": PARTIES,
        "cheating_dealer_disqualified":
            4 not in result["qualified"],
        "complaints_filed": len(result["complaints"]),
        "group_key_consistent":
            point_mul(secret, G) == result["group_public"],
        "trusted_dealer_needed": False,
    }
