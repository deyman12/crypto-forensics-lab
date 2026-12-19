"""Exact class numbers at the new SeaSign prime (Round 160).

The prime is p = 922565315211539 with
p + 1 = 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 * 37 * 41 * 47
(50 bits). The task: compute the exact class numbers of the
acting group cl(Z[sqrt(-p)]) (discriminant -4p) and of the
maximal order cl(O_K) (discriminant -p) at this prime, the
group structures, and the orders of the prime-ideal classes
[l_3], [l_5], [l_7] and [l_11] (plus further small primes
where cheap).

METHOD. Segmented-sieve factored reduced-form enumeration,
as in Round 158 (csidh_class_number_large.py), but
CHUNKED: the Round 158 code holds the whole sieve in
memory (B + 1 entries with B = isqrt(p // 3)), which is
509k entries at the 40-bit prime but 17.5 million at this
one -- far too much for this machine. Here b (resp. b')
is processed in chunks of CHUNK_B values; the Tonelli
roots of x^2 = -p mod q are precomputed once per
discriminant (arrays, shared with workers by fork) and
reused for every chunk. Each chunk is checkpointed to
JSON (counts, order-3/5 counts, small-a trial forms,
reservoir sample, seconds), so a restart loses at most
one chunk, and chunks run in parallel over a process
pool. Per form the same work as Round 158 is done:
discriminant check, order-3 test (f^2 == f^-1) and
order-5 test (f^4 == f^-1), small-a trial collection.

VALIDATION. The same code path re-derives the Round 158
numbers at p = 775917001859 exactly (h_max = 628455,
h_floor = 1885365, order-3/5 counts 2/4 and 8/4, and the
acting-group prime-ideal orders [l_3] = [l_11] = 125691,
[l_5] = [l_7] = 628455); the validation record ships in
the results JSON, and the demo re-runs a slice of it
live. The conductor ratio h(-4p) = 3 * h(-p) (p = 3 mod
8, so (-p/2) = -1) is checked at both primes.

STRUCTURE. A generator among the small-a trial forms
proves cyclicity (order exactly h). When no generator
exists, the Sylow ranks follow from the exhaustive
order-3 and order-5 counts (n_q + 1 = q^rank), and the
Sylow-3 exponent follows from the order-9 probe of
Round 158 (_probe_order9): a negative probe is reported
with the number tested, NOT as an exhaustive recount.
(The exhaustive order-9 scan of Round 159 is not
repeated here: at ~65M forms it would cost several
hours; the probe plus the exhaustive order-3 count is
the stated evidence.) At this prime the probe does not
arise: 9 divides neither class number (3^1 only in
h_floor, 3 does not divide h_max), so no element of
order 9 can exist and the Sylow-3 subgroups are C3
(floor) and trivial (max) by the exhaustive counts.

PRIMALITY. Deterministic Miller-Rabin with bases 2, 3, 5,
7, 11, 13, 17 -- the pattern Round 158 used -- is run
and reported. Those seven bases are deterministic only
for n < 3474749660383, which the 50-bit prime exceeds,
so the first thirteen prime bases (2..41, deterministic
for n < 3317044064679887385961981) are ALSO run, and the
primality claim rests on the thirteen-base set. The
sieve-remainder check uses the thirteen-base set too,
since remainders here can exceed 3474749660383.

DEMO. The demo loads the shipped staged results JSON
and runs only fast live checks: primality (both basis
sets), the p + 1 factorisation, the class-number
factorisations, the conductor ratio, a live
re-derivation of one small enumeration slice per
discriminant (new prime) and one slice at the old prime
(same code path), BSGS verification of the generator
orders and of a sample of prime-ideal orders, and a
live re-run of the Sylow-3 rank test on the stored
trial forms. It never re-runs the full enumeration.

All arithmetic is stdlib-only. Deterministic: fixed seeds.
"""
import json
import math
import os
import random
import time
from array import array
from math import gcd

from platforms.signature_forensics.csidh_class_number_large import (
    PRIMALITY_BASES, P_NEW as P_OLD,
    _bsgs_order, _find_generator, _is_prime_mr,
    _prime_ideal_form_floor_p, _prime_ideal_forms_max_p,
    _primes_upto, _probe_order9, _structure_str, _tonelli)
from platforms.signature_forensics.sidh_class_group_mumford import (
    _FormGroup, _divisors, _factor)

P_NEWPRIME = 922565315211539
D_MAX = -P_NEWPRIME
D_FLOOR = -4 * P_NEWPRIME
# p + 1 factorisation, checked in the demo.
P_PLUS_ONE_FACTORS = [4, 3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 47]
# Miller-Rabin bases: the seven-base pattern of Round 158,
# plus the first thirteen prime bases, which are
# deterministic for n < 3317044064679887385961981 and
# therefore carry the primality proof at this 50-bit prime.
PRIMALITY_BASES_EXT = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
TRIAL_A_MAX = 200
# b (resp. b') values per enumeration chunk.
CHUNK_B = 200000
# Reservoir sample size per chunk (non-identity forms).
SAMPLE_PER_CHUNK = 25
# Prime ideals whose acting-group order is reported: exactly
# the odd primes dividing p + 1 (for those, the floor-order
# prime-ideal form (ell, 2*ell - 2, c) exists; for other
# primes _prime_ideal_form_floor_p has no solution).
PRIME_IDEALS = (3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 47)
# Expected Round 158 numbers, re-derived by the validation
# run with this code path (see the results JSON).
OLD_H_MAX = 628455
OLD_H_FLOOR = 1885365
OLD_N3_MAX, OLD_N5_MAX = 2, 4
OLD_N3_FLOOR, OLD_N5_FLOOR = 8, 4
OLD_PRIME_ORDERS_FLOOR = {3: 125691, 5: 628455, 7: 628455, 11: 125691}
# Small live slices re-derived by the demo (b' ranges for
# the floor order, odd-b ranges for the max order).
DEMO_SLICE = {"max": (1, 10001), "floor": (0, 10000)}
DEMO_SLICE_OLD = {"max": (1, 10001), "floor": (0, 10000)}

RESULTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "csidh_class_number_newprime_results.json")


# ------------------------------------------------------------------
# Chunked segmented sieve
# ------------------------------------------------------------------

def _prime_roots(p, qmax):
    """(qs, rs) as arrays: for each prime q <= qmax with
    (-p|q) = 1, the Tonelli root r of x^2 = -p mod q
    (0 < r < q). Both roots r and q - r are used by the
    sieve; only one is stored."""
    qs = array("I")
    rs = array("I")
    for q in _primes_upto(qmax):
        if q == 2:
            continue
        if pow((-p) % q, (q - 1) // 2, q) != 1:
            continue
        r = _tonelli((-p) % q, q)
        assert r is not None
        qs.append(q)
        rs.append(r)
    return qs, rs


def _sieve_factor_chunk(p, lo, hi, n_of_b, odd_only, two_exp, roots):
    """Factor n_of_b(b) for b in [lo, hi] (odd b only when
    odd_only) by a segmented sieve over the precomputed
    roots. Returns facs, a list indexed by b - lo of
    [(prime, exp), ...]. The congruence is b^2 = -p mod q
    in both cases (for the max order, q | (b^2 + p)/4 iff
    q | b^2 + p for odd q)."""
    qs, rs = roots
    n = hi - lo + 1
    rem = [0] * n
    facs = [[] for _ in range(n)]
    if odd_only:
        bvals = range(lo | 1, hi + 1, 2)
    else:
        bvals = range(lo, hi + 1)
    for b in bvals:
        rem[b - lo] = n_of_b(b)
    if two_exp:
        for b in bvals:
            i = b - lo
            v = rem[i]
            e = 0
            while v % 2 == 0:
                v //= 2
                e += 1
            if e:
                rem[i] = v
                facs[i].append((2, e))
    for qi in range(len(qs)):
        q = qs[qi]
        r = rs[qi]
        for s in (r, q - r):
            if odd_only:
                step = 2 * q
                first = s if s % 2 == 1 else s + q
            else:
                step = q
                first = s
            if first < lo:
                first += ((lo - first + step - 1) // step) * step
            for i in range(first - lo, n, step):
                v = rem[i]
                e = 0
                while v % q == 0:
                    v //= q
                    e += 1
                if e:
                    rem[i] = v
                    facs[i].append((q, e))
    for b in bvals:
        i = b - lo
        v = rem[i]
        if v == 1:
            continue
        # Every prime factor up to sqrt(N) was trialled, so
        # a leftover cofactor above 1 is prime; check it
        # anyway with the thirteen-base set (remainders here
        # can exceed the seven-base deterministic bound).
        if not _is_prime_mr(v, PRIMALITY_BASES_EXT):
            raise AssertionError("sieve remainder not prime")
        facs[i].append((v, 1))
    return facs


# ------------------------------------------------------------------
# One-chunk counting (worker entry point)
# ------------------------------------------------------------------

_W_ROOTS = None


def _init_worker(qs, rs):
    global _W_ROOTS
    _W_ROOTS = (qs, rs)


def _emit_form(state, grp, disc, f, trial_a_max, rng):
    """Count one reduced form: discriminant check,
    order-3/5 tests (f^2 == f^-1, f^4 == f^-1), small-a
    trial collection, reservoir sample. Updates state."""
    a, b, c = f
    assert b * b - 4 * a * c == disc
    state["count"] += 1
    if f == grp.ident:
        return
    inv = grp.reduce(a, -b, c)
    f2 = grp.compose(f, f)
    if f2 == inv:
        state["n3"] += 1
    f4 = grp.compose(f2, f2)
    if f4 == inv:
        state["n5"] += 1
    if a <= trial_a_max:
        state["trials"].append([a, b, c])
    state["sample_eligible"] += 1
    n = state["sample_eligible"]
    if len(state["sample"]) < SAMPLE_PER_CHUNK:
        state["sample"].append([a, b, c])
    else:
        j = rng.randrange(n)
        if j < SAMPLE_PER_CHUNK:
            state["sample"][j] = [a, b, c]


def _count_chunk(task):
    """Enumerate one chunk. task = (idx, order, p, lo, hi, seed).
    order is 'max' (discriminant -p, odd b) or 'floor'
    (discriminant -4p, b = 2 b'). Returns a chunk record
    carrying its own idx (results arrive unordered)."""
    idx, order, p, lo, hi, seed = task
    t0 = time.time()
    roots = _W_ROOTS
    if roots is None:  # pragma: no cover - fork path sets it
        qmax = math.isqrt((math.isqrt(p // 3) ** 2 + p)
                          if order == "floor" else
                          (math.isqrt(p // 3) ** 2 + p) // 4)
        roots = _prime_roots(p, qmax)
    state = {"count": 0, "n3": 0, "n5": 0, "trials": [],
             "sample": [], "sample_eligible": 0}
    rng = random.Random(seed)
    if order == "max":
        disc = -p
        grp = _FormGroup(disc, (1, 1, (1 + p) // 4))
        facs = _sieve_factor_chunk(
            p, lo, hi, lambda b: (b * b + p) // 4, True, False,
            roots)
        for b in range(lo | 1, hi + 1, 2):
            N = (b * b + p) // 4
            for a in _divisors(dict(facs[b - lo])):
                if a < b:
                    continue
                if a * a > N:
                    break
                c = N // a
                _emit_form(state, grp, disc, (a, b, c),
                           TRIAL_A_MAX, rng)
                if b != a and a != c:
                    _emit_form(state, grp, disc, (a, -b, c),
                               TRIAL_A_MAX, rng)
    else:
        disc = -4 * p
        grp = _FormGroup(disc, (1, 0, p))
        facs = _sieve_factor_chunk(
            p, lo, hi, lambda b: b * b + p, False, True, roots)
        for bp in range(lo, hi + 1):
            N = bp * bp + p
            b = 2 * bp
            for a in _divisors(dict(facs[bp - lo])):
                if a < b:
                    continue
                if a * a > N:
                    break
                c = N // a
                if gcd(gcd(a, b), c) != 1:
                    continue
                if bp == 0:
                    _emit_form(state, grp, disc, (a, 0, c),
                               TRIAL_A_MAX, rng)
                else:
                    _emit_form(state, grp, disc, (a, b, c),
                               TRIAL_A_MAX, rng)
                    if b != a and a != c:
                        _emit_form(state, grp, disc, (a, -b, c),
                                   TRIAL_A_MAX, rng)
    return {"idx": idx, "lo": lo, "hi": hi, "count": state["count"],
            "n3": state["n3"], "n5": state["n5"],
            "trials": state["trials"], "sample": state["sample"],
            "sample_eligible": state["sample_eligible"],
            "seconds": round(time.time() - t0, 3)}


# ------------------------------------------------------------------
# Checkpointed, parallel enumeration of one discriminant
# ------------------------------------------------------------------

def _checkpoint_new(p, order, chunk_b):
    return {"prime": p, "order": order, "chunk_b": chunk_b,
            "B": math.isqrt(p // 3), "chunks": {},
            "trials": [], "sample": [], "sample_eligible": 0,
            "seconds": 0.0}


def _write_checkpoint(path, state):
    tmp = path + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(state, fh)
    os.replace(tmp, path)


def _read_checkpoint(path):
    with open(path) as fh:
        return json.load(fh)


def _chunk_ranges(B, chunk_b):
    lo = 0
    while lo <= B:
        yield lo, min(B, lo + chunk_b - 1)
        lo += chunk_b


def enumerate_order(p, order, checkpoint_path, chunk_b=CHUNK_B,
                    workers=4, seed_base=16000):
    """Enumerate one discriminant in chunks with a JSON
    checkpoint at checkpoint_path (created/resumed).
    Returns the final checkpoint state. Uses a process
    pool over the missing chunks; each finished chunk is
    checkpointed before the next is taken, so a restart
    loses at most one chunk. Deterministic: chunk seeds
    derive from the chunk index, and results are stored
    keyed by chunk index."""
    import multiprocessing as mp
    if os.path.exists(checkpoint_path):
        state = _read_checkpoint(checkpoint_path)
        assert state["prime"] == p and state["order"] == order
    else:
        state = _checkpoint_new(p, order, chunk_b)
        os.makedirs(os.path.dirname(checkpoint_path) or ".",
                    exist_ok=True)
        _write_checkpoint(checkpoint_path, state)
    B = state["B"]
    done = {int(k) for k in state["chunks"]}
    ranges = list(_chunk_ranges(B, chunk_b))
    todo = [(i, lo, hi) for i, (lo, hi) in enumerate(ranges)
            if i not in done]
    if not todo:
        return state
    if order == "max":
        qmax = math.isqrt((B * B + p) // 4)
    else:
        qmax = math.isqrt(B * B + p)
    t0 = time.time()
    qs, rs = _prime_roots(p, qmax)
    roots_secs = time.time() - t0
    state["roots_seconds"] = round(
        state.get("roots_seconds", 0.0) + roots_secs, 3)
    ctx = mp.get_context("fork")
    tasks = [(idx, order, p, lo, hi, seed_base + 7919 * idx)
             for idx, lo, hi in todo]
    with ctx.Pool(workers, initializer=_init_worker,
                  initargs=(qs, rs)) as pool:
        for rec in pool.imap_unordered(_count_chunk, tasks):
            idx = rec["idx"]
            state["chunks"][str(idx)] = {
                "lo": rec["lo"], "hi": rec["hi"],
                "count": rec["count"], "n3": rec["n3"],
                "n5": rec["n5"], "seconds": rec["seconds"],
                "sample": rec["sample"],
                "sample_eligible": rec["sample_eligible"]}
            state["trials"].extend(rec["trials"])
            state["seconds"] = round(
                state.get("seconds", 0.0) + rec["seconds"], 3)
            _write_checkpoint(checkpoint_path, state)
    return state


def _totals(state):
    count = sum(c["count"] for c in state["chunks"].values())
    n3 = sum(c["n3"] for c in state["chunks"].values())
    n5 = sum(c["n5"] for c in state["chunks"].values())
    return count, n3, n5


# ------------------------------------------------------------------
# Post-processing: structure, prime-ideal orders
# ------------------------------------------------------------------

def _prime_ideal_orders(p, h_max, h_floor, primes=PRIME_IDEALS):
    """Prime-ideal orders in both groups, by divisor search
    over the factored class number (grp.order). primes must
    divide p + 1 (else the floor-order form does not
    exist)."""
    grp_max = _FormGroup(-p, (1, 1, (1 + p) // 4))
    grp_floor = _FormGroup(-4 * p, (1, 0, p))
    orders_max, orders_floor = {}, {}
    extras_max, extras_floor = [], []
    for ell in primes:
        fm = _prime_ideal_forms_max_p(ell, p)
        if fm:
            got = sorted({grp_max.order(f, h_max) for f in fm})
            assert len(got) == 1, (ell, got)
            orders_max[ell] = got[0]
            extras_max.extend(fm)
        ff = _prime_ideal_form_floor_p(ell, p)
        orders_floor[ell] = grp_floor.order(ff, h_floor)
        extras_floor.append(ff)
    return orders_max, orders_floor, extras_max, extras_floor


def _sylow3_rank_probe(grp, trials, h, rng, n_products):
    """Rank of the Sylow-3 subgroup, probed via the map
    f -> f^(h/3): its image is the 3-torsion subgroup,
    of size 3^rank. Returns (rank, n_distinct_images,
    n_tested). A rank-2 finding is a probe result: the
    image is computed on the given forms and products,
    not on every group element."""
    assert h % 3 == 0
    e = h // 3
    seen = set()
    tested = 0
    forms = [tuple(f) for f in trials]
    for f in forms:
        seen.add(grp.power(f, e))
        tested += 1
    for _ in range(n_products):
        f = grp.compose(rng.choice(forms), rng.choice(forms))
        seen.add(grp.power(f, e))
        tested += 1
    n = len(seen)
    rank = {3: 1, 9: 2, 27: 3}.get(n)
    return rank, n, tested


def analyse_group_for_disc(p, disc, h, n3, n5, trials, extras,
                           order9_seed, order9_products=500):
    """Generator search + structure for one discriminant
    (disc = -p or -4p)."""
    if disc == -p:
        grp = _FormGroup(disc, (1, 1, (1 + p) // 4))
    else:
        grp = _FormGroup(disc, (1, 0, p))
    gen, gen_order = _find_generator(
        grp, [tuple(f) for f in trials], h,
        [tuple(f) for f in extras])
    order9 = (False, 0, None)
    rank3 = None
    if h % 9 == 0:
        rng_probe = random.Random(order9_seed)
        order9 = _probe_order9(
            grp, [tuple(f) for f in trials], h, rng_probe,
            order9_products)
        rng_rank = random.Random(order9_seed + 1)
        rank3, n_img, n_tested = _sylow3_rank_probe(
            grp, trials, h, rng_rank, order9_products)
    structure = _structure_str(h, gen_order, n3, n5, order9)
    return {"generator": (list(gen) if gen is not None else None),
            "generator_order": gen_order,
            "order_3_elements": n3,
            "order_5_elements": n5,
            "order_9_probe": {
                "found": order9[0], "tested": order9[1]},
            "sylow_3_rank_probe": rank3,
            "structure": structure}


# ------------------------------------------------------------------
# Demo
# ------------------------------------------------------------------

def _sylow3_rank_from_trials(grp, trials, h):
    """Live Sylow-3 rank re-check on stored trial forms:
    distinct values of f^(h/3). Returns (rank, n_images)."""
    e = h // 3
    seen = set()
    for f in trials:
        seen.add(grp.power(tuple(f), e))
    return {3: 1, 9: 2, 27: 3}.get(len(seen)), len(seen)


def csidh_class_number_newprime_demo() -> dict:
    t_start = time.time()
    with open(RESULTS_PATH) as fh:
        res = json.load(fh)
    p = res["prime"]
    assert p == P_NEWPRIME
    # ---- 1. primality + p + 1 ----
    prod = 1
    for f in P_PLUS_ONE_FACTORS:
        prod *= f
    assert p + 1 == prod
    is_prime_7 = _is_prime_mr(p, PRIMALITY_BASES)
    is_prime_13 = _is_prime_mr(p, PRIMALITY_BASES_EXT)
    assert is_prime_7 and is_prime_13
    assert p % 8 == 3

    h_max = res["class_number_max_order"]
    h_floor = res["class_number_floor_order"]
    # ---- 2. factorisations + conductor ratio ----
    fac_max = _factor(h_max)
    fac_floor = _factor(h_floor)
    assert fac_max == {int(k): v for k, v in
                       res["class_number_max_order_factors"].items()}
    assert fac_floor == {int(k): v for k, v in
                         res["class_number_floor_order_factors"].items()}
    ratio_ok = (h_floor == 3 * h_max)

    # ---- 3. live slice re-derivation (same code path) ----
    slice_notes = []
    roots_cache = {}
    for order, disc, h in (("max", D_MAX, h_max),
                           ("floor", D_FLOOR, h_floor)):
        lo, hi = DEMO_SLICE[order]
        B = math.isqrt(p // 3)
        if order == "max":
            qmax = math.isqrt((B * B + p) // 4)
        else:
            qmax = math.isqrt(B * B + p)
        roots = _prime_roots(p, qmax)
        roots_cache[order] = roots
        _init_worker(*roots)
        rec = _count_chunk((0, order, p, lo, hi, 16000))
        # The demo slice is a sub-range of chunk 0, so it
        # is compared against the staged slice record.
        staged = res["demo_slices"][order]
        assert staged["lo"] == lo and staged["hi"] == hi
        assert (rec["count"], rec["n3"], rec["n5"]) == (
            staged["count"], staged["n3"], staged["n5"]), (
            order, rec, staged)
        slice_notes.append(
            "%s slice b in [%d, %d]: count %d, n3 %d, n5 %d "
            "== staged slice" % (
                order, lo, hi, rec["count"], rec["n3"],
                rec["n5"]))
    # Old-prime validation slice, same code path.
    lo, hi = DEMO_SLICE_OLD["floor"]
    B_old = math.isqrt(P_OLD // 3)
    qmax_old = math.isqrt(B_old * B_old + P_OLD)
    _init_worker(*_prime_roots(P_OLD, qmax_old))
    rec_old = _count_chunk((0, "floor", P_OLD, lo, hi, 16000))
    staged_old = res["validation_old_prime"]["demo_slice_floor"]
    assert (rec_old["count"], rec_old["n3"], rec_old["n5"]) == (
        staged_old["count"], staged_old["n3"],
        staged_old["n5"])
    slice_notes.append(
        "old-prime floor slice b' in [%d, %d]: count %d, n3 "
        "%d, n5 %d == staged slice (validation code path)"
        % (lo, hi, rec_old["count"], rec_old["n3"],
           rec_old["n5"]))

    # ---- 4. BSGS verification (sample) ----
    grp_max = _FormGroup(D_MAX, (1, 1, (1 + p) // 4))
    grp_floor = _FormGroup(D_FLOOR, (1, 0, p))
    bsgs_notes = []
    for label, grp, h, gen_info in (
            ("max", grp_max, h_max, res["class_group_max_order"]),
            ("floor", grp_floor, h_floor,
             res["class_group_floor_order"])):
        gen = gen_info["generator"]
        gen_order = gen_info["generator_order"]
        bound = 500 * math.isqrt(abs(grp.disc))
        if gen is not None and gen_order == h:
            k = _bsgs_order(grp, tuple(gen), bound)
            assert k == h
            bsgs_notes.append(
                "%s generator BSGS order %d == h" % (label, k))
        else:
            bsgs_notes.append(
                "%s no generator of order h stored "
                "(largest order %d)" % (label, gen_order))
        # One random power of the generator / trial form.
        rng = random.Random(160)
        trials = res["trial_forms"][label]
        g = (grp.power(tuple(gen), rng.randrange(1, h))
             if gen is not None and gen_order == h
             else tuple(rng.choice(trials)))
        assert grp.power(g, h) == grp.ident
        o = _bsgs_order(grp, g, bound)
        assert o is not None and h % o == 0
        bsgs_notes.append(
            "%s sampled element BSGS order %d divides h"
            % (label, o))
    # Prime-ideal orders: divisor search for all, BSGS for
    # [l_3] and [l_5] in the acting group.
    for ell in PRIME_IDEALS:
        ff = _prime_ideal_form_floor_p(ell, p)
        o = grp_floor.order(ff, h_floor)
        assert o == res["prime_ideal_orders"][str(ell)], ell
    for ell in (3, 5):
        bound = 500 * math.isqrt(abs(D_FLOOR))
        ff = _prime_ideal_form_floor_p(ell, p)
        o = _bsgs_order(grp_floor, ff, bound)
        assert o == res["prime_ideal_orders"][str(ell)], ell
        bsgs_notes.append(
            "floor [l_%d] BSGS order %d == divisor-search order"
            % (ell, o))

    # ---- 5. live Sylow-3 rank re-check on stored trials ----
    rank_notes = []
    for label, grp, h in (("max", grp_max, h_max),
                          ("floor", grp_floor, h_floor)):
        if h % 3 == 0:
            rank, n_img = _sylow3_rank_from_trials(
                grp, res["trial_forms"][label], h)
            rank_notes.append(
                "%s Sylow-3 rank from trial forms: %s "
                "(%d distinct f^(h/3) images)"
                % (label, rank, n_img))

    val = res["validation_old_prime"]
    assert val["match"] is True
    method = (
        "chunked segmented-sieve factored reduced-form "
        "enumeration (%s; staged totals %.1f s max + %.1f s "
        "floor across chunks, %d + %d chunks). Verification: "
        "old-prime validation re-derived Round 158 exactly "
        "with this code path (h_max %d, h_floor %d, n3/n5 "
        "%d/%d and %d/%d, prime-ideal orders %s; match: %s; "
        "validation chunk-seconds %.1f); conductor ratio h_floor = "
        "3 * h_max: %s; live slice re-derivation: %s; "
        "generator + BSGS checks: %s; Sylow-3 rank re-check "
        "on stored trial forms: %s; prime-ideal orders "
        "re-derived live by divisor search for all %d "
        "primes, BSGS for [l_3], [l_5]. No order-9 probe was "
        "needed or run at this prime: 9 divides neither "
        "class number (3^1 only in h_floor, 3 does not "
        "divide h_max), so no element of order 9 can exist; "
        "the Sylow-3 subgroups are C3 (floor) and trivial "
        "(max) by the exhaustive order-3 counts."
        % (res.get("enumeration_note", ""),
           res["enumeration_seconds"]["max"],
           res["enumeration_seconds"]["floor"],
           len(res["chunk_counts"]["max"]),
           len(res["chunk_counts"]["floor"]),
           val["class_number_max_order"],
           val["class_number_floor_order"],
           val["order_3_elements_max"], val["order_5_elements_max"],
           val["order_3_elements_floor"],
           val["order_5_elements_floor"],
           val["prime_ideal_orders_floor"], val["match"],
           val["seconds"], "match" if ratio_ok else "MISMATCH",
           "; ".join(slice_notes), "; ".join(bsgs_notes),
           "; ".join(rank_notes), len(PRIME_IDEALS)))
    return {
        "prime": p,
        "prime_is_prime": True,
        "primality_bases": list(PRIMALITY_BASES),
        "primality_bases_extended": list(PRIMALITY_BASES_EXT),
        "primality_note": (
            "seven bases 2..17 are deterministic only for "
            "n < 3474749660383; this 50-bit prime exceeds "
            "that bound, so primality rests on the thirteen "
            "prime bases 2..41 (deterministic for "
            "n < 3317044064679887385961981)"),
        "class_number_floor_order": h_floor,
        "class_number_max_order": h_max,
        "class_number_floor_order_factors": {
            str(k): v for k, v in fac_floor.items()},
        "class_number_max_order_factors": {
            str(k): v for k, v in fac_max.items()},
        "class_group_floor_order": res["class_group_floor_order"],
        "class_group_max_order": res["class_group_max_order"],
        "prime_ideal_orders": {
            int(k): v for k, v in
            res["prime_ideal_orders"].items()},
        "prime_ideal_orders_max": {
            int(k): v for k, v in
            res["prime_ideal_orders_max"].items()},
        "validation_old_prime": val,
        "conductor_ratio_ok": ratio_ok,
        "method": method,
        "total_seconds": time.time() - t_start}
