"""FROST DKG: threshold keys with no dealer.

Round 43 used a dealer who knew the whole secret.
FROST's distributed key generation removes them: every
participant deals their own polynomial, broadcasts
Feldman commitments to its coefficients, and sends each
peer their share privately. Each participant verifies
received shares against the commitments, and the group
key is the sum of everyone's constant-term commitments
- a secret nobody ever held whole. Any threshold of
participants can then sign; fewer learn nothing. This
is the setup half of FROST; signing reuses the partial
signature algebra of Round 43.
"""
from labcore.crypto import N, point_add, point_mul

from platforms.signature_forensics.round_043.threshold import _eval_poly, reconstruct, verify_share


def dkg_round(participant_secrets: list, threshold: int,
              coefficients: list) -> dict:
    """coefficients[i] is participant i's polynomial
    (constant term first). Returns group key, each
    participant's aggregate share, and verification."""
    n = len(participant_secrets)
    commitments = []
    shares = {j: 0 for j in range(1, n + 1)}
    all_verified = True
    for coeffs in coefficients:
        commits = [point_mul(c) for c in coeffs]
        commitments.append(commits)
        for j in range(1, n + 1):
            share = _eval_poly(coeffs, j)
            if not verify_share((j, share), commits):
                all_verified = False
            shares[j] = (shares[j] + share) % N
    group_key = None
    for commits in commitments:
        group_key = commits[0] if group_key is None \
            else point_add(group_key, commits[0])
    # aggregate shares verify against summed commitments
    summed = []
    for k in range(threshold):
        point = None
        for commits in commitments:
            point = commits[k] if point is None \
                else point_add(point, commits[k])
        summed.append(point)
    shares_verify = all(
        verify_share((j, shares[j]), summed)
        for j in range(1, n + 1))
    return {
        "group_key": group_key,
        "shares": shares,
        "all_shares_verified": all_verified,
        "aggregate_shares_verify": shares_verify,
        "summed_commitments": summed,
    }


def frost_dkg_demo() -> dict:
    # 3-of-5, each participant deals a degree-2 poly
    coefficients = [
        [11, 101, 1009],
        [22, 202, 2018],
        [33, 303, 3027],
        [44, 404, 4036],
        [55, 505, 5045],
    ]
    result = dkg_round([0] * 5, 3, coefficients)
    # group secret is sum of constant terms, held by none
    expected_group = point_mul(sum(c[0] for c in coefficients))
    # reconstruct from 3 aggregate shares (Lagrange at 0)
    subset = [1, 3, 5]
    recovered = reconstruct(
        [(i, result["shares"][i]) for i in subset])
    return {
        "participants": 5,
        "threshold": 3,
        "all_shares_verified":
            result["all_shares_verified"],
        "aggregate_shares_verify":
            result["aggregate_shares_verify"],
        "group_key_matches_sum":
            result["group_key"] == expected_group,
        "threshold_reconstructs":
            point_mul(recovered) == expected_group,
        "no_dealer": True,
    }
