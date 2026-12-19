"""SeaSign-style signatures with rejection sampling (Round 156).

This module fixes the leak disclosed in Round 155
(platforms/signature_forensics/csidh_signatures.py). There, the
CSI-FiSh-style response was z = r + e - sk with sk, r in [-2, 2]^8
and challenge e in {-1, 0, 1}^8, so z ranged over [-5, 5] and its
distribution depended on the secret key: E[z] = -sk exactly, and
the supports were nearly disjoint (sk = -2 gives z in [-1, 5],
sk = +2 gives z in [-5, -1]; P(z = 5 | sk = -2) = 1/15 while
P(z = 5 | sk = +2) = 0). A handful of signatures therefore
revealed the secret key's coordinates in expectation.

Rejection criterion (SeaSign-style). Sample the randomness from
a wider range, r in [-R, R]^8 with R = 13, and accept the
signature only if every coordinate of the response lies in the
acceptance window [-A, A]^8 with A = 10; otherwise discard the
commitment and try again with fresh randomness. The criterion
is exact: for every possible challenge e in {-1, 0, 1}^8 and
secret sk in [-2, 2]^8, |e_i - sk_i| <= 3 = R - A, so the
acceptance window is fully inside the support of
z_i = r_i + e_i - sk_i, and conditional on acceptance each z_i
is uniform over [-A, A], independent of sk, e, and the other
coordinates. The acceptance probability is therefore also
secret-independent: ((2A + 1) / (2R + 1))^8 = (21/27)^8
= (7/9)^8 ~= 0.134, and the number of trials leaks nothing
either. The same prime, challenge space, and secret range as
Round 155 are kept so the before/after comparison is direct:
p = 911770859 = 4*3*5*7*11*13*17*19*47 - 1, eight small
primes, challenge space 3^8 = 6561, sk in [-2, 2]^8.

What the demo measures. (1) The leak before rejection
sampling: synthetic response samples for three secrets
(all -2, all +2, mixed) under the Round 155 scheme, plus a
few real no-rejection signatures to ground the model.
(2) The leak after rejection sampling: real rejection-sampled
signatures (20 per secret) and large synthetic samples in the
random-oracle model (challenge treated as uniform), reporting
per-secret response means, ranges, chi-square vs. uniform,
and the total-variation distance between the response
distributions of the two extreme secrets. (3) The measured
acceptance rate over all real signatures, sign/verify timings,
and tamper tests (modified message, modified response, wrong
public key).

The isogeny machinery is a self-contained copy of the Round
155 helpers at the same prime (this module must not
monkey-patch the Round 155 globals, and it does not repeat
the class-number / ideal-order computation, which Round 155
already verified: h = 18625, all eight ideals of order
18625, shared j = 756008893).

Remaining toy simplifications, disclosed. The challenge space
is only 3^8 = 6561 and the secret/randomness bounds are small,
so this is still a toy instance, not a secure parameter set:
real SeaSign uses a much larger prime, ~128-bit challenge
entropy, and larger bounds. The commitment distribution is
uniform only up to the standard SeaSign heuristic: given
acceptance, r is uniform over a secret-shifted box of
21^8 values, which is far larger than the class number
18625, so the induced distribution on commitment curves is
close to uniform, but exact uniformity is proven here only
for the response, which is what rejection sampling controls.
The challenge hash is plain SHA-256 over
"commitment_j|message", as in Round 155.
"""
import hashlib
import random
import time

P = 911770859
ELLS = [3, 5, 7, 11, 13, 17, 19, 47]
TWIST_D = 2
E0 = (0, 1, 0)

SK_BOUND = 2
R_BOUND = 13
A_BOUND = 10
CHALLENGE_SPACE = 3 ** len(ELLS)
EXPECTED_ACCEPTANCE = ((2 * A_BOUND + 1)
                       / (2 * R_BOUND + 1)) ** len(ELLS)


def _add(Pt, Qt, c):
    a2, a4, _a6 = c
    if Pt is None:
        return Qt
    if Qt is None:
        return Pt
    x1, y1 = Pt
    x2, y2 = Qt
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if Pt == Qt:
        lam = ((3 * x1 * x1 + 2 * a2 * x1 + a4)
               * pow(2 * y1, -1, P)) % P
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, P)) % P
    x3 = (lam * lam - a2 - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def _mul(k, Pt, c):
    R = None
    while k:
        if k & 1:
            R = _add(R, Pt, c)
        Pt = _add(Pt, Pt, c)
        k >>= 1
    return R


def _find_point(c, rng):
    a2, a4, a6 = c
    while True:
        x = rng.randrange(P)
        rhs = (x ** 3 + a2 * x * x + a4 * x + a6) % P
        if rhs != 0 and pow(rhs, (P - 1) // 2, P) == 1:
            return (x, pow(rhs, (P + 1) // 4, P))


def _j_invariant(c):
    a2, a4, a6 = c
    inv3 = pow(3, -1, P)
    ap = (a4 - a2 * a2 * inv3) % P
    bp = (a6 - a2 * a4 * inv3
          + 2 * a2 ** 3 * pow(27, -1, P)) % P
    den = (4 * ap ** 3 + 27 * bp * bp) % P
    if den == 0:
        return None
    return (1728 * 4 * ap ** 3 * pow(den, -1, P)) % P


def _solve3(rows):
    M = [r[:] for r in rows]
    n = 3
    for col in range(n):
        piv = next((r for r in range(col, n)
                    if M[r][col] % P != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, P)
        M[col] = [(v * inv) % P for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] % P != 0:
                f = M[r][col]
                M[r] = [(M[r][k] - f * M[col][k]) % P
                        for k in range(n + 1)]
    return [M[i][n] for i in range(n)]


def _isogeny(c, Pt, ell, rng):
    import itertools
    G = [None]
    Q = Pt
    for _ in range(ell - 1):
        G.append(Q)
        Q = _add(Q, Pt, c)

    def phi(R):
        xs = 0
        ys = 0
        for S in G:
            T = _add(R, S, c)
            if T is None:
                return None
            xs = (xs + T[0]) % P
            ys = (ys + T[1]) % P
        return (xs, ys)

    imgs = []
    tries = 0
    while len(imgs) < 3 and tries < 50:
        R = _find_point(c, rng)
        T = phi(R)
        if T is not None:
            imgs.append(T)
        tries += 1
    if len(imgs) < 3:
        return None
    for combo in itertools.combinations(range(len(imgs)), 3):
        rows = []
        for i in combo:
            X, Y = imgs[i]
            rows.append([X * X % P, X, 1,
                         (Y * Y - X ** 3) % P])
        sol = _solve3(rows)
        if sol is None:
            continue
        A2, A4, A6 = sol
        if not all((Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6))
                   % P == 0 for X, Y in imgs):
            continue
        good = True
        for _ in range(3):
            R = _find_point(c, rng)
            T = phi(R)
            if T is None:
                continue
            X, Y = T
            if (Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6)) % P:
                good = False
                break
        if good:
            return (A2, A4, A6)
    return None


def _torsion_point(c, ell, rng):
    for _ in range(20):
        R = _find_point(c, rng)
        Q = _mul((P + 1) // ell, R, c)
        if Q is not None and _mul(ell, Q, c) is None:
            return Q
    return None


def _twist(c, d):
    a2, a4, a6 = c
    return ((d * a2) % P, (d * d * a4) % P,
            (d ** 3 * a6) % P)


def _apply_ell(c, ell, direction, rng):
    if direction > 0:
        Q = _torsion_point(c, ell, rng)
        if Q is None:
            return None
        return _isogeny(c, Q, ell, rng)
    ct = _twist(c, TWIST_D)
    Q = _torsion_point(ct, ell, rng)
    if Q is None:
        return None
    c2 = _isogeny(ct, Q, ell, rng)
    if c2 is None:
        return None
    return _twist(c2, pow(TWIST_D, -1, P))


def _apply_key(c, exps, rng):
    cur = c
    for ell, e in zip(ELLS, exps):
        for _ in range(abs(e)):
            cur = _apply_ell(cur, ell, 1 if e > 0 else -1, rng)
            if cur is None:
                return None
    return cur


def _is_prime(n):
    """Deterministic Miller-Rabin for n < 2^32 (bases
    2, 7, 61). Stdlib-only: no sympy dependency."""
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 7, 61):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _challenge(commitment_j, message):
    digest = hashlib.sha256(
        f"{commitment_j}|{message}".encode()).digest()
    e = [(b % 3) - 1 for b in digest[:8]]
    if all(v == 0 for v in e):
        e[0] = 1
    return e


def _sample_vector(rng, bound):
    while True:
        v = [rng.randint(-bound, bound) for _ in ELLS]
        if any(x != 0 for x in v):
            return v


# ----------------------------------------------------------------
# SeaSign-style signatures with rejection sampling.
#
# Secret key: exponent vector sk in [-SK_BOUND, SK_BOUND]^8.
# Public key: the curve E_pk = [sk]E0 (reported as its
# j-invariant; the curve itself is kept for verification).
# Sign(m): repeat sampling r in [-R_BOUND, R_BOUND]^8 and
#   commitment C = [r]E0, challenge e = H(j(C) || m) in
#   {-1, 0, 1}^8, response z = r + e - sk, until every
#   coordinate of z lies in [-A_BOUND, A_BOUND]; that
#   accepted signature is returned. The rejection window is
#   what makes the accepted response uniform over
#   [-A_BOUND, A_BOUND]^8, independent of sk (see the module
#   docstring for the exactness argument: R - A = 3 is the
#   maximum possible |e_i - sk_i|).
# Verify(pk, m, sig): recompute e from j(C) and m, then
#   check [z]E_pk == [e]C (equal j-invariants). Correct
#   because [z]E_pk = [z + sk]E0 = [r + e]E0 = [e]C.
# ----------------------------------------------------------------


def seasign_keygen(rng, secret=None):
    sk = list(secret) if secret is not None \
        else _sample_vector(rng, SK_BOUND)
    pk_curve = _apply_key(E0, sk, rng)
    if pk_curve is None:
        return None
    return {"secret": sk, "public_curve": pk_curve,
            "public_j": _j_invariant(pk_curve)}


def seasign_sign(keypair, message, rng, max_trials=1000):
    """Sign with rejection sampling. Returns the signature
    dict, including the number of trials (commitments) it
    took; None if no trial was accepted within max_trials."""
    sk = keypair["secret"]
    for trial in range(1, max_trials + 1):
        r = _sample_vector(rng, R_BOUND)
        commitment = _apply_key(E0, r, rng)
        if commitment is None:
            continue
        commitment_j = _j_invariant(commitment)
        e = _challenge(commitment_j, message)
        z = [r[i] + e[i] - sk[i] for i in range(len(ELLS))]
        if all(-A_BOUND <= v <= A_BOUND for v in z):
            return {"commitment_curve": commitment,
                    "commitment_j": commitment_j,
                    "challenge": e, "response": z,
                    "trials": trial}
    return None


def seasign_sign_noreject(keypair, message, rng):
    """Round 155 replica (no rejection sampling), kept only
    as the leaky baseline for the before/after comparison:
    r in [-2, 2]^8, z = r + e - sk, accepted unconditionally."""
    sk = keypair["secret"]
    r = _sample_vector(rng, SK_BOUND)
    commitment = _apply_key(E0, r, rng)
    if commitment is None:
        return None
    commitment_j = _j_invariant(commitment)
    e = _challenge(commitment_j, message)
    z = [r[i] + e[i] - sk[i] for i in range(len(ELLS))]
    return {"commitment_curve": commitment,
            "commitment_j": commitment_j,
            "challenge": e, "response": z}


def seasign_verify(public_curve, message, sig):
    e = _challenge(sig["commitment_j"], message)
    if e != sig["challenge"]:
        return False
    lhs = _apply_key(public_curve, sig["response"],
                     random.Random(0))
    if lhs is None:
        return False
    rhs = _apply_key(sig["commitment_curve"], e,
                     random.Random(0))
    if rhs is None:
        return False
    return _j_invariant(lhs) == _j_invariant(rhs)


def _response_stats(values, lo, hi):
    """Pooled response statistics over one coordinate
    range: mean, min, max, value histogram, chi-square
    against the uniform distribution over [lo, hi], and
    the endpoint probabilities."""
    n = len(values)
    width = hi - lo + 1
    hist = {v: 0 for v in range(lo, hi + 1)}
    for v in values:
        hist[v] += 1
    expected = n / width
    chi2 = sum((c - expected) ** 2 / expected
               for c in hist.values())
    return {
        "n": n,
        "mean": round(sum(values) / n, 4),
        "min": min(values),
        "max": max(values),
        "hist_min_count": min(hist.values()),
        "hist_max_count": max(hist.values()),
        "chi2_vs_uniform": round(chi2, 2),
        "p_lo": round(hist[lo] / n, 4),
        "p_hi": round(hist[hi] / n, 4),
    }


def _total_variation(counts_a, counts_b):
    """Total-variation distance between two empirical
    distributions given as value -> count dicts."""
    keys = set(counts_a) | set(counts_b)
    na = sum(counts_a.values())
    nb = sum(counts_b.values())
    return round(0.5 * sum(abs(counts_a.get(k, 0) / na
                               - counts_b.get(k, 0) / nb)
                           for k in keys), 4)


def csidh_seasign_demo() -> dict:
    t0 = time.time()
    assert _is_prime(P), "prime must be prime"
    assert P % 4 == 3, "p must be 3 mod 4"
    assert P % 8 == 3, "p must be 3 mod 8 (twist by 2)"
    assert P + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 47
    base_j = _j_invariant(E0)
    assert base_j == 1728, "base curve j-invariant"
    t_setup = time.time()

    secrets = {
        "all_minus2": [-2] * 8,
        "all_plus2": [2] * 8,
        "mixed": [2, -2, 1, -1, 0, 2, -2, 1],
    }
    rng_real = random.Random(156)
    rng_synth = random.Random(15601)

    # --- Before: Round 155 scheme, no rejection sampling.
    # Synthetic response samples (r uniform in [-2, 2]^8,
    # e uniform in {-1, 0, 1}^8, z = r + e - sk): the hash
    # challenge is modelled as uniform, i.e. the
    # random-oracle model for SHA-256. The response range
    # is [-5, 5].
    n_before = 20000
    before_stats = {}
    before_counts = {}
    for name, sk in secrets.items():
        values = []
        counts = {v: 0 for v in range(-5, 6)}
        for _ in range(n_before):
            for i in range(8):
                z = (rng_synth.randint(-SK_BOUND, SK_BOUND)
                     + rng_synth.randint(-1, 1) - sk[i])
                values.append(z)
                counts[z] += 1
        before_stats[name] = _response_stats(values, -5, 5)
        before_stats[name]["expected_mean"] = -sum(sk) / 8
        before_counts[name] = counts
    tv_before = _total_variation(before_counts["all_minus2"],
                                 before_counts["all_plus2"])
    mean_gap_before = round(
        before_stats["all_minus2"]["mean"]
        - before_stats["all_plus2"]["mean"], 4)
    t_before_synth = time.time()

    # Ground the synthetic "before" model with real
    # no-rejection signatures (real commitments, real
    # SHA-256 challenges): their responses must land in
    # the predicted secret-dependent supports.
    before_real = {}
    for name, sk in secrets.items():
        kp = seasign_keygen(rng_real, secret=sk)
        assert kp is not None, "keygen must succeed"
        values = []
        for i in range(4):
            sig = seasign_sign_noreject(
                kp, f"seasign round 156 baseline {name} {i}",
                rng_real)
            assert sig is not None, "baseline sign must succeed"
            assert seasign_verify(kp["public_curve"],
                                  f"seasign round 156 baseline "
                                  f"{name} {i}", sig), \
                "baseline signature must verify"
            values.extend(sig["response"])
        before_real[name] = {
            "n": len(values),
            "mean": round(sum(values) / len(values), 4),
            "min": min(values),
            "max": max(values),
            "predicted_min": -3 - max(sk),
            "predicted_max": 3 - min(sk),
        }
    t_before_real = time.time()

    # --- After: SeaSign with rejection sampling (real
    # signatures, 20 per secret).
    after_stats = {}
    after_real_values = {}
    total_trials = 0
    total_sigs = 0
    sign_times = []
    verify_times = []
    verify_ok = 0
    keypairs = {}
    first_sig = None
    first_keypair = None
    for name, sk in secrets.items():
        kp = seasign_keygen(rng_real, secret=sk)
        assert kp is not None, "keygen must succeed"
        keypairs[name] = kp
        values = []
        for i in range(20):
            message = f"seasign round 156 {name} {i}"
            ts = time.time()
            sig = seasign_sign(kp, message, rng_real)
            sign_times.append(time.time() - ts)
            assert sig is not None, "sign must succeed"
            total_trials += sig["trials"]
            total_sigs += 1
            tv = time.time()
            ok = seasign_verify(kp["public_curve"], message, sig)
            verify_times.append(time.time() - tv)
            assert ok, "rejection-sampled signature must verify"
            verify_ok += 1
            values.extend(sig["response"])
            if first_sig is None:
                first_sig = sig
                first_keypair = kp
        after_stats[name] = _response_stats(values, -A_BOUND,
                                            A_BOUND)
        after_real_values[name] = values
    acceptance_rate = round(total_sigs / total_trials, 4)
    mean_gap_after = round(
        after_stats["all_minus2"]["mean"]
        - after_stats["all_plus2"]["mean"], 4)
    t_after_real = time.time()

    # --- After: large synthetic samples in the
    # random-oracle model (r uniform in [-13, 13]^8, e
    # uniform in {-1, 0, 1}^8, keep z only if every
    # coordinate is in [-10, 10]). Tight statistics for
    # the uniformity / secret-independence claim.
    n_after = 5000
    after_synth_stats = {}
    after_synth_counts = {}
    for name, sk in secrets.items():
        values = []
        counts = {v: 0 for v in range(-A_BOUND, A_BOUND + 1)}
        accepted = 0
        while accepted < n_after:
            zs = []
            ok = True
            for i in range(8):
                z = (rng_synth.randint(-R_BOUND, R_BOUND)
                     + rng_synth.randint(-1, 1) - sk[i])
                if not (-A_BOUND <= z <= A_BOUND):
                    ok = False
                    break
                zs.append(z)
            if not ok:
                continue
            accepted += 1
            values.extend(zs)
            for z in zs:
                counts[z] += 1
        after_synth_stats[name] = _response_stats(
            values, -A_BOUND, A_BOUND)
        after_synth_counts[name] = counts
    tv_after = _total_variation(
        after_synth_counts["all_minus2"],
        after_synth_counts["all_plus2"])
    mean_gap_after_synth = round(
        after_synth_stats["all_minus2"]["mean"]
        - after_synth_stats["all_plus2"]["mean"], 4)
    t_after_synth = time.time()

    # --- Tamper tests on one real rejection-sampled
    # signature: modified message, modified response
    # (still inside [-10, 10]), wrong public key.
    message0 = "seasign round 156 all_minus2 0"
    tamper_message = seasign_verify(
        first_keypair["public_curve"],
        message0 + " (forged)", first_sig)
    tampered = dict(first_sig)
    tampered["response"] = list(first_sig["response"])
    idx = next(i for i, v in enumerate(tampered["response"])
               if v < A_BOUND)
    tampered["response"][idx] += 1
    tamper_response = seasign_verify(
        first_keypair["public_curve"], message0, tampered)
    other = seasign_keygen(rng_real)
    assert other is not None, "tamper keygen must succeed"
    tamper_pubkey = seasign_verify(
        other["public_curve"], message0, first_sig)
    tamper_rejected = (not tamper_message
                       and not tamper_response
                       and not tamper_pubkey)
    t_tamper = time.time()

    # --- Assertions on the measured claims.
    # Before: response mean tracks -sk (leak), supports
    # nearly disjoint, distributions far apart.
    for name, sk in secrets.items():
        assert abs(before_stats[name]["mean"]
                   - before_stats[name]["expected_mean"]) < 0.05
        assert before_real[name]["min"] >= \
            before_real[name]["predicted_min"]
        assert before_real[name]["max"] <= \
            before_real[name]["predicted_max"]
    assert tv_before > 0.4, "before: secrets far apart"
    assert abs(mean_gap_before - 4.0) < 0.1
    # After: acceptance close to theory, responses uniform
    # and secret-independent, every signature verifies.
    assert abs(acceptance_rate - EXPECTED_ACCEPTANCE) < 0.05
    assert verify_ok == total_sigs
    for name in secrets:
        assert abs(after_stats[name]["mean"]) < 1.5
        assert abs(after_synth_stats[name]["mean"]) < 0.1
        assert after_synth_stats[name]["chi2_vs_uniform"] < 40
    assert tv_after < 0.05, "after: secrets indistinguishable"
    assert abs(mean_gap_after_synth) < 0.1
    assert tamper_rejected

    return {
        "scheme": (
            "SeaSign-style Fiat-Shamir over the CSIDH "
            "class-group action with rejection sampling "
            "(SHA-256 challenge in {-1,0,1}^8, response "
            "z = r + e - sk, verify [z]E_pk == [e]C)"),
        "prime": P,
        "primes": list(ELLS),
        "base_curve": "y^2 = x^3 + x",
        "base_j": base_j,
        "class_number": 18625,
        "class_number_source": (
            "Round 155 (csidh_signatures.py); not recomputed"),
        "secret_bound": SK_BOUND,
        "randomness_bound": R_BOUND,
        "acceptance_bound": A_BOUND,
        "rejection_criterion": (
            "accept iff every coordinate of z = r + e - sk "
            "lies in [-10, 10]; R - A = 3 is the maximum "
            "possible |e_i - sk_i|, so the accepted response "
            "is exactly uniform over [-10, 10]^8, "
            "independent of the secret key"),
        "challenge_space": CHALLENGE_SPACE,
        "challenge_space_description": "{-1,0,1}^8 (3^8)",
        "expected_acceptance_rate": round(EXPECTED_ACCEPTANCE, 4),
        "expected_acceptance_formula": "(21/27)^8 = (7/9)^8",
        "expected_trials_per_signature": round(
            1 / EXPECTED_ACCEPTANCE, 2),
        "signatures_per_secret": 20,
        "total_signatures": total_sigs,
        "total_trials": total_trials,
        "acceptance_rate": acceptance_rate,
        "mean_sign_seconds": round(
            sum(sign_times) / len(sign_times), 3),
        "max_sign_seconds": round(max(sign_times), 3),
        "mean_verify_seconds": round(
            sum(verify_times) / len(verify_times), 3),
        "max_verify_seconds": round(max(verify_times), 3),
        "verify_ok": verify_ok,
        "verify_all_ok": verify_ok == total_sigs,
        "before_synthetic_samples_per_secret": n_before,
        "before_response_stats": before_stats,
        "before_total_variation_minus2_vs_plus2": tv_before,
        "before_mean_gap_minus2_vs_plus2": mean_gap_before,
        "before_leak": (
            "response mean equals -sk (gap 4.0 between the "
            "two extreme secrets); supports nearly disjoint "
            "([-1,5] for sk=-2 vs [-5,-1] for sk=+2); "
            "P(z=5|sk=-2)=1/15, P(z=5|sk=+2)=0"),
        "before_real_signatures_per_secret": 4,
        "before_real_response_stats": before_real,
        "after_response_stats_real": after_stats,
        "after_mean_gap_minus2_vs_plus2_real": mean_gap_after,
        "after_synthetic_accepted_per_secret": n_after,
        "after_response_stats_synthetic": after_synth_stats,
        "after_total_variation_minus2_vs_plus2": tv_after,
        "after_mean_gap_minus2_vs_plus2_synthetic":
            mean_gap_after_synth,
        "after_leak_closed": (
            "accepted response uniform over [-10, 10]^8 for "
            "every secret: per-secret means ~0, ranges "
            "coincide at [-10, 10], chi-square consistent "
            "with uniform, total-variation distance between "
            f"the two extreme secrets {tv_after} (was "
            f"{tv_before})"),
        "tamper_message_rejected": not tamper_message,
        "tamper_response_rejected": not tamper_response,
        "tamper_pubkey_rejected": not tamper_pubkey,
        "tamper_rejected": tamper_rejected,
        "tamper_response_index": idx,
        "setup_seconds": round(t_setup - t0, 3),
        "before_synthetic_seconds": round(
            t_before_synth - t_setup, 1),
        "before_real_seconds": round(
            t_before_real - t_before_synth, 1),
        "after_real_seconds": round(
            t_after_real - t_before_real, 1),
        "after_synthetic_seconds": round(
            t_after_synth - t_after_real, 1),
        "tamper_seconds": round(t_tamper - t_after_synth, 3),
        "total_seconds": round(time.time() - t0, 1),
        "remaining_toy_simplifications": (
            "challenge space only 3^8 = 6561; small secret / "
            "randomness bounds; commitment distribution "
            "uniform only up to the SeaSign heuristic "
            "(accepted r uniform over a secret-shifted box "
            "of 21^8 values, far larger than the class "
            "number 18625) - exact uniformity is proven "
            "here only for the response"),
    }
