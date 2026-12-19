"""Round 161: the composed 8-step Richelot map against [2^8].

Round 160 rebuilt the full 8-step Richelot chain with the
bracket (classical) dual and verified, at every step, the
one-step round trip reverse(forward(D)) ~ [2](D) on Kummer
coordinates (15/15 at all 8 steps). What it did NOT check is
the composed 8-step map against [2^8]: no helper for that
composition existed. This module builds that check.

What the check is, exactly:

- The chain is A0 --phi1--> A1 --phi2--> ... --phi8--> A8,
  with each phi_i a (2,2)-Richelot map (a 4-tuple of quadratic
  forms on Kummer coordinates) and each psi_i its pinned
  reverse map (A_{i+1} -> A_i), also quadratic.
- The forward composition Phi = phi8 o ... o phi1 maps the
  Kummer surface of A0 to the Kummer surface of A8. It cannot
  literally equal [2^8], which maps the Kummer surface of A0
  to itself: the two maps have different codomains. The
  checkable statement is the ROUND TRIP: with Psi =
  psi1 o ... o psi8 (note the order: psi8 first, psi1 last),
  Psi o Phi must equal [2^8] on the Kummer surface of A0,
  and Phi o Psi must equal [2^8] on the Kummer surface of
  A8. Each one-step check psi_i(phi_i(D)) ~ [2](D) implies
  the round trip by induction ([2] commutes with every
  isogeny), so this is an end-to-end verification of the
  whole chain at once, not a new assumption.
- The check is run for every partial length j = 1..8:
  Psi_j o Phi_j against [2^j] on A0, and Phi_j o Psi_j
  against [2^j] on A_j. A failure at the smallest failing j
  localises the obstruction to step j (the forward map of
  step j, its reverse map, or the duplication map of A_j).
- Degrees: one quadratic step doubles the polynomial degree,
  so the 8-fold forward composition has degree 2^8 = 256 as
  a polynomial map and the round trip has degree 2^16 =
  65536 -- the same degree as [2^8] written by iterating
  the quartic duplication map 8 times (4^8 = 65536).
  (Round 160's open item said "degree 16"; that was a slip:
  2^8 is 256, not 16.) Nothing is expanded symbolically:
  every map is evaluated pointwise on sampled Kummer points
  (quadratic evaluation, then quartic duplication, iterated),
  so the check costs milliseconds per trial.

How the data is staged:

- The eight quadratic forward maps, the eight reverse maps
  and the nine duplication maps are expensive to rebuild
  (the Round 160 rebuild takes about 270 s), so they are
  precomputed ONCE by rebuild_staged_data() and shipped as
  JSON next to this module (sidh_richelot_composed_staged.json).
  The rebuild mirrors the Round 160 demo exactly (same
  setup, same chain search, same Random(160) sequence, same
  call order), retains the Q maps the Round 160 demo
  discarded, and re-derives each reverse map from its pinned
  winning parameter. Step 0 reproduces the Round 159/160
  winner t = ((58917,0),(36071,0),(1540,0)) exactly.
- rebuild_staged_data() checkpoints after every step into a
  state directory when one is given, so a killed run resumes
  at the next missing step instead of restarting.
- The demo loads only the shipped JSON (repo-local) and runs
  the pointwise checks with a fresh deterministic seed, so
  it finishes in seconds.

Standard library only. Deterministic: fixed seeds.
"""

import json
import os
import random
import time

from platforms.signature_forensics.sidh_class_group_mumford import (
    _build_Q, _div_to_sextic_points, _fit_family,
    _rand_divisor, _test_candidate, eval_quad, eval_quart,
    kummer, sextic_coeffs)
from platforms.signature_forensics.sidh_richelot import (
    ZERO, _f2mul, _f2sub)
from platforms.signature_forensics.sidh_richelot_chain import (
    _CHAIN_LENGTH, _curve_data, _find_bracket_chain,
    _forward_step, _reverse_step, _translation_matrices)
from platforms.signature_forensics.round_158.sidh_richelot_fix import (
    _setup)

_STAGED_FILENAME = "sidh_richelot_composed_staged.json"

# The Round 160 bracket-dual chain, as measured in the
# Round 160 run (47 search nodes, differs from the
# cross-product chain at 7/8 steps).
_EXPECTED_CHAIN = [
    [[0, 3], [1, 4], [2, 5]],
    [[0, 1], [2, 4], [3, 5]],
    [[0, 1], [2, 4], [3, 5]],
    [[0, 1], [2, 5], [3, 4]],
    [[0, 1], [2, 5], [3, 4]],
    [[0, 2], [1, 3], [4, 5]],
    [[0, 2], [1, 3], [4, 5]],
    [[0, 3], [1, 4], [2, 5]],
]
_EXPECTED_STEP0_T = [[58917, 0], [36071, 0], [1540, 0]]
# First Fp components of the six endpoint roots.
_EXPECTED_ENDPOINT_FIRST = [44786, 45629, 6681, 452, 26574,
                            22331]
_REVERSE_PART = ((0, 1), (2, 3), (4, 5))


# ------------------------------------------------------------------
# JSON encoding of Fp2 data
# ------------------------------------------------------------------

def _to_jsonable(obj):
    """Tuples -> lists (recursively); dict keys must already
    be strings."""
    if isinstance(obj, tuple):
        return [_to_jsonable(v) for v in obj]
    if isinstance(obj, list):
        return [_to_jsonable(v) for v in obj]
    if isinstance(obj, dict):
        return {k: _to_jsonable(v) for k, v in obj.items()}
    return obj


def _fp2(v):
    return (v[0], v[1])


def _fp2_list(vs):
    return [_fp2(v) for v in vs]


def _quad_map(Q):
    """4 quadratic forms (10 Fp2 coefficients each)."""
    return [[_fp2(c) for c in row] for row in Q]


def _quart_map(dup):
    """4 quartics (35 Fp2 coefficients each)."""
    return [[_fp2(c) for c in row] for row in dup]


def _enc_curve(cd):
    return {
        "h": _to_jsonable(cd["h"]),
        "roots": _to_jsonable(cd["roots"]),
        "f": _to_jsonable(cd["f"]),
        "K": _to_jsonable(cd["K"]),
        "cone": _to_jsonable(cd["cone"]),
        "dup": _to_jsonable(cd["dup"]),
        "kummer_fit": list(cd["kummer"]),
        "dup_fit": list(cd["dup_fit"]),
    }


def _dec_curve(d):
    return {
        "h": _fp2_list(d["h"]),
        "roots": _fp2_list(d["roots"]),
        "f": _fp2_list(d["f"]),
        "K": _fp2_list(d["K"]),
        "cone": _fp2_list(d["cone"]),
        "dup": _quart_map(d["dup"]),
        "kummer": tuple(d["kummer_fit"]),
        "dup_fit": tuple(d["dup_fit"]),
    }


def _enc_M(M):
    return {"%d,%d" % pair: _to_jsonable(mat)
            for pair, mat in M.items()}


def _dec_M(d):
    out = {}
    for key, mat in d.items():
        a, b = key.split(",")
        out[(int(a), int(b))] = _fp2_list(mat)
    return out


def _enc_rng_state(state):
    version, internal, gauss = state
    return [version, list(internal), gauss]


def _dec_rng_state(saved):
    version, internal, gauss = saved
    return (version, tuple(internal), gauss)


# ------------------------------------------------------------------
# Pointwise evaluation of composed Kummer maps
# ------------------------------------------------------------------

def _apply_quad(Q, k):
    """One quadratic Kummer map: Q(k), or None when the
    image is the zero vector."""
    out = tuple(eval_quad(Q[i], k) for i in range(4))
    if not any(v != ZERO for v in out):
        return None
    return out


def _apply_quart(dup, k):
    """One quartic duplication map: dup(k), or None when the
    image is the zero vector."""
    out = tuple(eval_quart(dup[i], k) for i in range(4))
    if not any(v != ZERO for v in out):
        return None
    return out


def _projective_equal(a, b):
    """Projective equality of two nonzero Kummer points:
    all 2x2 minors of [a;b] vanish."""
    if (not any(v != ZERO for v in a)
            or not any(v != ZERO for v in b)):
        return False
    return all(_f2sub(_f2mul(a[i], b[j]),
                      _f2mul(a[j], b[i])) == ZERO
               for i in range(4) for j in range(i + 1, 4))


def _projective_defect(a, b):
    """The nonzero 2x2 minors of [a;b], as (i, j, value)
    triples: empty exactly when the points agree
    projectively. The values are the exact obstruction."""
    out = []
    for i in range(4):
        for j in range(i + 1, 4):
            v = _f2sub(_f2mul(a[i], b[j]), _f2mul(a[j], b[i]))
            if v != ZERO:
                out.append((i, j, [v[0], v[1]]))
    return out


def _sample_kummer(rng, h, roots, f):
    """Kummer point of a random general divisor on the
    quintic model h, or None when the divisor is
    degenerate."""
    D = _rand_divisor(rng, h)
    try:
        pts = _div_to_sextic_points(h, roots, D)
    except AssertionError:
        return None
    if pts[0][0] == pts[1][0]:
        return None
    return kummer(f, pts)


def _check_partial(data, rng, j, n, direction):
    """Check one partial round trip of length j.

    - direction "down_up": start on A0, apply the forward
      maps phi_1..phi_j, then the reverse maps psi_j..psi_1,
      and compare against [2^j] on A0.
    - direction "up_down": start on A_j, apply the reverse
      maps psi_j..psi_1, then the forward maps phi_1..phi_j,
      and compare against [2^j] on A_j.

    Returns per-trial counts plus, on the first failure, the
    exact witness (starting point, composed point, [2^j]
    point, nonzero projective minors, and the first stage
    whose intermediate point left its Kummer surface)."""
    curves = data["curves"]
    steps = data["steps"]
    if direction == "down_up":
        start = 0
        first_maps = [steps[i]["Q_fwd"] for i in range(j)]
        second_maps = [steps[i]["Q_rev"]
                       for i in reversed(range(j))]
        # Surfaces visited after each map: A1..Aj, then
        # A_{j-1}..A0.
        surfaces = ([curves[i + 1]["K"] for i in range(j)]
                    + [curves[i]["K"]
                       for i in reversed(range(j))])
        dup = curves[0]["dup"]
    else:
        start = j
        first_maps = [steps[i]["Q_rev"]
                      for i in reversed(range(j))]
        second_maps = [steps[i]["Q_fwd"] for i in range(j)]
        surfaces = ([curves[i]["K"]
                     for i in reversed(range(j))]
                    + [curves[i + 1]["K"] for i in range(j)])
        dup = curves[j]["dup"]
    maps = first_maps + second_maps
    labels = (["fwd_%d" % i for i in range(j)]
              + ["rev_%d" % i for i in reversed(range(j))]
              if direction == "down_up" else
              ["rev_%d" % i for i in reversed(range(j))]
              + ["fwd_%d" % i for i in range(j)])
    h0 = curves[start]["h"]
    roots0 = curves[start]["roots"]
    f0 = curves[start]["f"]
    passed = 0
    trials = 0
    skipped = 0
    surface_bad_trials = 0
    first_failure = None
    tries = 0
    while trials < n and tries < 5 * n + 50:
        tries += 1
        k = _sample_kummer(rng, h0, roots0, f0)
        if k is None:
            continue
        # Duplication power [2^j] on the start curve.
        d = k
        dup_ok = True
        for _ in range(j):
            d = _apply_quart(dup, d)
            if d is None:
                dup_ok = False
                break
        if not dup_ok:
            skipped += 1
            continue
        # Composed round trip, tracking the Kummer surface
        # at every intermediate stage.
        pt = k
        first_off_surface = None
        zero_stage = None
        for idx, Q in enumerate(maps):
            pt = _apply_quad(Q, pt)
            if pt is None:
                zero_stage = labels[idx]
                break
            if eval_quart(surfaces[idx], pt) != ZERO:
                if first_off_surface is None:
                    first_off_surface = labels[idx]
        if zero_stage is not None:
            skipped += 1
            continue
        trials += 1
        if first_off_surface is not None:
            surface_bad_trials += 1
        if _projective_equal(pt, d):
            passed += 1
        elif first_failure is None:
            first_failure = {
                "trial": trials,
                "start_kummer": _to_jsonable(k),
                "composed_point": _to_jsonable(pt),
                "dup_power_point": _to_jsonable(d),
                "projective_defect_minors": [
                    [i, jj, v]
                    for (i, jj, v) in _projective_defect(pt, d)],
                "first_off_surface_stage": first_off_surface,
            }
    return {
        "j": j,
        "direction": direction,
        "trials": trials,
        "passed": passed,
        "skipped_zero_image": skipped,
        "surface_bad_trials": surface_bad_trials,
        "first_failure": first_failure,
    }


def _composed_check(data, n_partial=15, n_full=30, seed=161):
    """Run the partial round-trip checks for j = 1..8 in
    both directions. Returns the per-j results and the
    overall outcome."""
    rng = random.Random(seed)
    results = []
    for j in range(1, _CHAIN_LENGTH + 1):
        n = n_full if j == _CHAIN_LENGTH else n_partial
        for direction in ("down_up", "up_down"):
            results.append(_check_partial(data, rng, j, n,
                                          direction))
    all_ok = all(r["passed"] == r["trials"] > 0
                 and r["surface_bad_trials"] == 0
                 for r in results)
    return {"results": results, "all_ok": all_ok,
            "n_partial": n_partial, "n_full": n_full,
            "seed": seed}


# ------------------------------------------------------------------
# Staged rebuild (expensive: run once, checkpointed)
# ------------------------------------------------------------------

def _reverse_Q(rng_check, src, dst, part, rev_winning_t):
    """Re-derive the reverse quadratic map from its pinned
    winning parameter. This mirrors the setup built inside
    _reverse_step (Round 160): the reverse target is the
    source curve with its roots reordered so each kernel
    quadratic's pair is grouped, and the reverse kernel is
    the identity partition on that ordering. The map is
    then re-tested as a Richelot map on a fresh rng so the
    staging rng sequence is untouched."""
    roots_rev_dst = [src["roots"][i] for pr in part for i in pr]
    assert sextic_coeffs(roots_rev_dst) == src["f"]
    fam_rev, _, _ = _fit_family(
        dst["f"], dst["roots"], src["f"], roots_rev_dst,
        _REVERSE_PART)
    Q_rev = _build_Q(fam_rev, rev_winning_t)
    retest = _test_candidate(
        Q_rev, rng_check, dst["h"], dst["roots"], dst["f"],
        src["h"], roots_rev_dst, src["f"], src["K"],
        dst["dup"], src["dup"], _REVERSE_PART, n=15)
    return Q_rev, retest


def rebuild_staged_data(state_dir=None, staged_path=None,
                        log=None):
    """Rebuild the Round 160 chain, retaining the quadratic
    forward and reverse maps and the duplication maps, and
    write them as JSON (default: next to this module).

    The rebuild mirrors the Round 160 demo exactly: the
    same setup, the same bracket-dual chain search, and the
    same Random(160) sequence with the same call order, so
    every selection number reproduces the Round 160 run.
    When state_dir is given, stage 0 (setup + source
    translation matrices) and each step are checkpointed
    there as JSON; an interrupted run resumes at the next
    missing step. Returns (staged_dict, report)."""
    t0 = time.time()

    def say(msg):
        if log is not None:
            log(msg)
        print("[%8.1fs] %s" % (time.time() - t0, msg),
              flush=True)

    if staged_path is None:
        staged_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            _STAGED_FILENAME)

    def stage_file(name):
        return os.path.join(state_dir, name)

    def load_json(path):
        with open(path) as fh:
            return json.load(fh)

    def save_json(path, obj):
        tmp = path + ".tmp"
        with open(tmp, "w") as fh:
            json.dump(obj, fh)
        os.replace(tmp, path)

    # ---- Stage 0: setup, chain search, source matrices. ----
    stage0 = None
    if state_dir is not None and os.path.exists(
            stage_file("stage_00.json")):
        stage0 = load_json(stage_file("stage_00.json"))
        say("stage 0: loaded checkpoint "
            "(chain found, nodes=%d)"
            % stage0["chain_search_nodes"])
    else:
        say("stage 0: reproducing the Round 157 "
            "configuration")
        setup = _setup()
        say("  chain len %d, part %s"
            % (setup["setup_numbers"]["chain_len"],
               setup["part"]))
        say("stage 0: bracket-dual chain search to a split "
            "endpoint at depth 8")
        t_search = time.time()
        chain, roots_list, search_nodes = _find_bracket_chain(
            setup["roots_src"])
        search_seconds = time.time() - t_search
        assert chain is not None, "no bracket-dual chain found"
        say("  chain found: nodes=%d, %.1fs"
            % (search_nodes, search_seconds))
        rng = random.Random(160)
        src = {"h": setup["h_src"], "roots": setup["roots_src"],
               "f": setup["f_src"], "K": setup["Ksrc"],
               "cone": setup["cone"], "dup": setup["dup_src"],
               "kummer": setup["setup_numbers"]["kummer_src"],
               "dup_fit": setup["setup_numbers"]["dup_src"]}
        M_src, mat_bad_src, missing_src = _translation_matrices(
            rng, src)
        say("  source translation matrices bad=%d missing=%s"
            % (mat_bad_src, missing_src))
        stage0 = {
            "chain": _to_jsonable(chain),
            "cross_chain": _to_jsonable(setup["chain"]),
            "roots_list": _to_jsonable(roots_list),
            "chain_search_nodes": search_nodes,
            "chain_search_seconds": round(search_seconds, 1),
            "setup_numbers": _to_jsonable(
                setup["setup_numbers"]),
            "src_curve": _enc_curve(src),
            "M_src": _enc_M(M_src),
            "translation_matrices_src_bad": mat_bad_src,
            "translation_matrices_src_missing": _to_jsonable(
                missing_src),
            "rng_state": _enc_rng_state(rng.getstate()),
        }
        if state_dir is not None:
            os.makedirs(state_dir, exist_ok=True)
            save_json(stage_file("stage_00.json"), stage0)
        say("stage 0: checkpoint saved")

    chain = [[tuple(p) for p in part]
             for part in stage0["chain"]]
    cross_chain = [[tuple(p) for p in part]
                   for part in stage0["cross_chain"]]
    roots_list = [[_fp2(r) for r in roots]
                  for roots in stage0["roots_list"]]
    src = _dec_curve(stage0["src_curve"])
    M_src = _dec_M(stage0["M_src"])
    rng = random.Random()
    rng.setstate(_dec_rng_state(stage0["rng_state"]))

    # ---- Steps 0..7: curve data, pinning, reverse map. ----
    curves = [src]
    steps = []
    for i, part in enumerate(chain):
        step_path = (stage_file("step_%02d.json" % i)
                     if state_dir is not None else None)
        if step_path is not None and os.path.exists(step_path):
            saved = load_json(step_path)
            say("step %d: loaded checkpoint (winner t=%s)"
                % (i, saved["winning_t_fwd"]))
            dst = _dec_curve(saved["dst_curve"])
            M_dst = _dec_M(saved["M_dst"])
            rng.setstate(_dec_rng_state(saved["rng_state"]))
            steps.append(saved["step"])
            curves.append(dst)
            src, M_src = dst, M_dst
            continue
        dst_roots = roots_list[i + 1]
        dst = _curve_data(rng, dst_roots)
        M_dst, mat_bad_dst, missing_dst = _translation_matrices(
            rng, dst)
        fwd = _forward_step(rng, src, dst, part, M_src, M_dst)
        winners = [c for c in fwd["candidates"]
                   if (c["nodes"] == 14 and c["kummer_bad"] == 0
                       and c["duplication_bad"] == 0
                       and c["general_nonzero_first"]
                       == c["n_general"])]
        assert len(winners) == 1, (
            "step %d: expected exactly 1 winner, got %d"
            % (i, len(winners)))
        Q_fwd = fwd["_Q_fwd"]
        rev = _reverse_step(rng, src, dst, part, M_src, M_dst,
                            Q_fwd)
        assert rev["winners"] == 1, (
            "step %d: expected exactly 1 reverse winner, got %d"
            % (i, rev["winners"]))
        rev_winning_t = tuple(
            _fp2(v) for v in rev["winning_t"])
        Q_rev, rev_retest = _reverse_Q(
            random.Random(16100 + i), src, dst, part,
            rev_winning_t)
        assert (rev_retest["nodes"] == 14
                and rev_retest["kummer_bad"] == 0
                and rev_retest["duplication_bad"] == 0
                and rev_retest["general_nonzero_first"]
                == rev_retest["n_general"]), (
            "step %d: re-derived reverse map failed its "
            "re-test: %s" % (i, rev_retest))
        assert (rev["composition_passed"]
                == rev["composition_trials"] > 0), (
            "step %d: reverse composition did not pass" % i)
        step_ok = (fwd["winner_retest_n30"] is not None
                   and fwd["winner_retest_n30"]["nodes"] == 14
                   and fwd["winner_retest_n30"]["kummer_bad"] == 0
                   and fwd["winner_retest_n30"]
                       ["duplication_bad"] == 0)
        assert step_ok, "step %d: winner re-test failed" % i
        fwd_out = {k: _to_jsonable(v)
                   for k, v in fwd.items()
                   if k not in ("_fam", "_Q_fwd")}
        step = {
            "step": i,
            "partition": _to_jsonable(part),
            "destination_roots": _to_jsonable(dst_roots),
            "destination_split": all(r[1] == 0
                                     for r in dst_roots),
            "destination_fp_roots": sum(
                1 for r in dst_roots if r[1] == 0),
            "kummer_dst": list(dst["kummer"]),
            "dup_dst": list(dst["dup_fit"]),
            "translation_matrices_dst_bad": mat_bad_dst,
            "translation_matrices_dst_missing": _to_jsonable(
                missing_dst),
            "forward": fwd_out,
            "reverse": _to_jsonable(rev),
            "winning_t_fwd": _to_jsonable(winners[0]["t"]),
            "winning_t_rev": _to_jsonable(rev["winning_t"]),
            "Q_fwd": _to_jsonable(Q_fwd),
            "Q_rev": _to_jsonable(Q_rev),
            "reverse_map_retest_n15": _to_jsonable(rev_retest),
        }
        say("step %d part=%s winners=1 t=%s reverse t=%s "
            "composition %s/%s"
            % (i, part, step["winning_t_fwd"],
               step["winning_t_rev"],
               rev["composition_passed"],
               rev["composition_trials"]))
        if step_path is not None:
            save_json(step_path, {
                "dst_curve": _enc_curve(dst),
                "M_dst": _enc_M(M_dst),
                "rng_state": _enc_rng_state(rng.getstate()),
                "winning_t_fwd": step["winning_t_fwd"],
                "step": step,
            })
        steps.append(step)
        curves.append(dst)
        src, M_src = dst, M_dst

    # ---- Assemble the shipped JSON. ----
    staged = {
        "format_version": 1,
        "chain_partitions": _to_jsonable(chain),
        "cross_chain_partitions": _to_jsonable(cross_chain),
        "chain_search_nodes": stage0["chain_search_nodes"],
        "chain_search_seconds": stage0["chain_search_seconds"],
        "chain_differs_from_cross_count": sum(
            1 for a, b in zip(chain, cross_chain) if a != b),
        "roots_list": _to_jsonable(roots_list),
        "curves": [_enc_curve(cd) for cd in curves],
        "steps": steps,
        "endpoint_split": all(r[1] == 0
                              for r in roots_list[-1]),
        "endpoint_roots": _to_jsonable(roots_list[-1]),
        "translation_matrices_src_bad":
            stage0["translation_matrices_src_bad"],
        "translation_matrices_src_missing":
            stage0["translation_matrices_src_missing"],
        "staging_seed": 160,
        "staging_seconds": round(time.time() - t0, 1),
    }
    save_json(staged_path, staged)
    say("staged JSON written: %s (%.1fs)"
        % (staged_path, time.time() - t0))
    report = {
        "chain_found": True,
        "chain_search_nodes": stage0["chain_search_nodes"],
        "steps": len(steps),
        "endpoint_split": staged["endpoint_split"],
        "step0_winning_t": steps[0]["winning_t_fwd"],
        "staging_seconds": staged["staging_seconds"],
        "staged_path": staged_path,
    }
    return staged, report


# ------------------------------------------------------------------
# Loading the staged data and the demo
# ------------------------------------------------------------------

def load_staged_data(staged_path=None):
    """Load the staged JSON next to this module and decode
    it into curve dicts (tuples) and step dicts. Returns
    None when the file is absent."""
    if staged_path is None:
        staged_path = os.path.join(
            os.path.dirname(os.path.abspath(__file__)),
            _STAGED_FILENAME)
    if not os.path.exists(staged_path):
        return None
    with open(staged_path) as fh:
        raw = json.load(fh)
    data = {
        "format_version": raw["format_version"],
        "chain_partitions": raw["chain_partitions"],
        "cross_chain_partitions":
            raw["cross_chain_partitions"],
        "chain_search_nodes": raw["chain_search_nodes"],
        "chain_differs_from_cross_count":
            raw["chain_differs_from_cross_count"],
        "endpoint_split": raw["endpoint_split"],
        "endpoint_roots": _fp2_list(raw["endpoint_roots"]),
        "curves": [_dec_curve(cd) for cd in raw["curves"]],
        "steps": [],
    }
    for s in raw["steps"]:
        data["steps"].append({
            "step": s["step"],
            "partition": s["partition"],
            "destination_split": s["destination_split"],
            "destination_fp_roots": s["destination_fp_roots"],
            "kummer_dst": s["kummer_dst"],
            "dup_dst": s["dup_dst"],
            "forward": s["forward"],
            "reverse": s["reverse"],
            "winning_t_fwd": s["winning_t_fwd"],
            "winning_t_rev": s["winning_t_rev"],
            "Q_fwd": _quad_map(s["Q_fwd"]),
            "Q_rev": _quad_map(s["Q_rev"]),
            "reverse_map_retest_n15":
                s["reverse_map_retest_n15"],
        })
    return data


def sidh_richelot_composed_demo():
    """Check the composed 8-step Richelot map against
    [2^8] on Kummer coordinates: for every partial length
    j = 1..8, the round trip Psi_j o Phi_j is compared with
    [2^j] on the source Kummer surface and Phi_j o Psi_j
    with [2^j] on the destination Kummer surface, on fresh
    random general divisors. Loads the staged maps from the
    JSON next to this module; the demo itself runs in
    seconds. Returns a dict with the per-step results and
    the verdict."""
    t0 = time.time()

    def log(msg):
        print(f"[{time.time() - t0:8.1f}s] {msg}", flush=True)

    log("load: staged Richelot maps")
    data = load_staged_data()
    if data is None:
        total = time.time() - t0
        return {
            "staged_data_found": False,
            "composed_equals_dup_power": None,
            "verdict": "NOT RUN -- the staged map file "
            "sidh_richelot_composed_staged.json is absent "
            "next to the module. Run rebuild_staged_data() "
            "once to rebuild the Round 160 chain with the "
            "quadratic maps retained and write the file.",
            "open_items": [
                "Rebuild the staged maps with "
                "rebuild_staged_data() and re-run this demo.",
            ],
            "total_seconds": total,
        }
    log("  curves staged: %d, steps staged: %d, chain "
        "search nodes: %d"
        % (len(data["curves"]), len(data["steps"]),
           data["chain_search_nodes"]))

    log("staged checks: chain, step-0 winner, endpoint")
    chain_ok = (data["chain_partitions"] == _EXPECTED_CHAIN)
    step0_ok = (data["steps"][0]["winning_t_fwd"]
                == _EXPECTED_STEP0_T)
    endpoint_ok = (
        data["endpoint_split"]
        and [r[0] for r in data["endpoint_roots"]]
        == _EXPECTED_ENDPOINT_FIRST)
    log("  chain matches Round 160: %s" % chain_ok)
    log("  step 0 winner t matches Round 159/160: %s"
        % step0_ok)
    log("  endpoint split with the Round 160 roots: %s"
        % endpoint_ok)
    for s in data["steps"]:
        log("  step %d part=%s fwd t=%s rev t=%s "
            "one-step composition %s/%s reverse-map "
            "re-test nodes=%d/14 kummer_bad=%d/15 "
            "duplication_bad=%d/15"
            % (s["step"], s["partition"], s["winning_t_fwd"],
               s["winning_t_rev"],
               s["reverse"]["composition_passed"],
               s["reverse"]["composition_trials"],
               s["reverse_map_retest_n15"]["nodes"],
               s["reverse_map_retest_n15"]["kummer_bad"],
               s["reverse_map_retest_n15"]
                   ["duplication_bad"]))

    log("composed check: round trips Psi_j o Phi_j vs [2^j] "
        "and Phi_j o Psi_j vs [2^j], j = 1..8")
    comp = _composed_check(data)
    for r in comp["results"]:
        log("  j=%d %s: %d/%d passed, surface_bad=%d, "
            "skipped=%d"
            % (r["j"], r["direction"], r["passed"],
               r["trials"], r["surface_bad_trials"],
               r["skipped_zero_image"]))
        if r["first_failure"] is not None:
            f = r["first_failure"]
            log("    FIRST FAILURE trial %d: defect minors "
                "%s, first off-surface stage %s"
                % (f["trial"], f["projective_defect_minors"],
                   f["first_off_surface_stage"]))
    total = time.time() - t0
    staged_ok = chain_ok and step0_ok and endpoint_ok
    composed_ok = comp["all_ok"]
    if staged_ok and composed_ok:
        verdict = (
            "YES -- the composed 8-step Richelot map equals "
            "[2^8] on Kummer coordinates, in the round-trip "
            "sense that is well typed: for every partial "
            "length j = 1..8, Psi_j o Phi_j agrees with "
            "[2^j] on the source Kummer surface and "
            "Phi_j o Psi_j agrees with [2^j] on the "
            "destination Kummer surface, on 15 fresh general "
            "divisors per direction (30 per direction at "
            "j = 8), with every intermediate point staying "
            "on its Kummer surface. The 8-fold forward "
            "composition (polynomial degree 256) together "
            "with its 8 reverse maps (round trip degree "
            "65536, the same as [2^8] by iterated quartic "
            "duplication) is exactly the 256-fold "
            "multiplication on the Jacobian, as the "
            "one-step checks implied.")
    elif not staged_ok:
        verdict = (
            "NOT VERIFIED -- the staged data does not match "
            "the Round 160 chain (chain_ok=%s, "
            "step0_ok=%s, endpoint_ok=%s); the composed "
            "check was run on untrusted maps, see the "
            "per-step entries." % (chain_ok, step0_ok,
                                   endpoint_ok))
    else:
        failed = [(r["j"], r["direction"]) for r in
                  comp["results"]
                  if r["passed"] != r["trials"]
                  or r["surface_bad_trials"] > 0]
        verdict = (
            "NO -- the composed map does not equal [2^8]: "
            "the round trip fails at %s; see the per-step "
            "entries and the first-failure witnesses for the "
            "exact step, direction, and projective defect."
            % failed)
    result = {
        "staged_data_found": True,
        "staged_checks": {
            "chain_matches_round160": chain_ok,
            "step0_winner_matches": step0_ok,
            "endpoint_matches_round160": endpoint_ok,
        },
        "chain_partitions": data["chain_partitions"],
        "chain_differs_from_cross_count":
            data["chain_differs_from_cross_count"],
        "steps": [
            {
                "step": s["step"],
                "partition": s["partition"],
                "destination_split": s["destination_split"],
                "destination_fp_roots":
                    s["destination_fp_roots"],
                "kummer_dst": s["kummer_dst"],
                "dup_dst": s["dup_dst"],
                "winning_t_fwd": s["winning_t_fwd"],
                "winning_t_rev": s["winning_t_rev"],
                "forward_winners":
                    s["forward"]["winners"],
                "forward_system_rows":
                    s["forward"]["translation_system_rows"],
                "forward_system_rank":
                    s["forward"]["translation_system_rank"],
                "forward_system_null_dim":
                    s["forward"]["translation_system_null_dim"],
                "winner_retest_n30":
                    s["forward"]["winner_retest_n30"],
                "reverse_winners": s["reverse"]["winners"],
                "reverse_composition_passed":
                    s["reverse"]["composition_passed"],
                "reverse_composition_trials":
                    s["reverse"]["composition_trials"],
                "reverse_map_retest_n15":
                    s["reverse_map_retest_n15"],
            }
            for s in data["steps"]
        ],
        "composed_check": comp,
        "composed_equals_dup_power": bool(staged_ok
                                          and composed_ok),
        "degrees": {
            "forward_composition": 256,
            "round_trip": 65536,
            "dup_power_2_8_by_quartic_iteration": 65536,
        },
        "verdict": verdict,
        "open_items": [
            "The endpoint product decomposition and the "
            "endpoint-to-generator step were not re-run on "
            "the bracket-dual endpoint; the Round 155 "
            "results apply to the cross-product endpoint "
            "only.",
            "The composed check is pointwise on sampled "
            "general divisors (15 per partial length per "
            "direction, 30 at j = 8); it is not a symbolic "
            "identity of the degree-65536 polynomial maps.",
        ],
        "total_seconds": total,
    }
    log("TOTAL %.1fs; composed_equals_dup_power=%s"
        % (total, result["composed_equals_dup_power"]))
    return result
