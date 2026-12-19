"""Kernel-generator Weil-pairing coordinates outside the
Richelot chain (Round 170, Track B2).

IDEA. Every quantity measured in Rounds 162 to 169 lives on
the 47-node Richelot chain, or on a divisor pushed through
it, and every one of them is c-invariant, because rebuilding
from the recovered secret (1, 127) reproduces the roots, the
chain, and the pushed divisors. This module tests a quantity
that lives outside the chain and depends on the scalar
decomposition itself rather than on a pushed divisor: the
Weil-pairing coordinates of Alice's kernel generator on E0.

CONSTRUCTION. Let (P_A, Q_A) be the fixed basis of E0[256]
from the SIDH setup (seed 62207) and let zeta =
e_256(P_A, Q_A), a primitive 256th root of unity in Fp2. For
a secret (m, n), let G = m P_A + n Q_A be the kernel
generator. The quantity is the pair
  Q(m, n) = (dlog_zeta e_256(G, P_A),
             dlog_zeta e_256(G, Q_A)).
By bilinearity and alternation, e_256(G, P_A) =
e_256(Q_A, P_A)^n = zeta^(-n) and e_256(G, Q_A) =
e_256(P_A, Q_A)^m = zeta^m, so Q(m, n) = (-n mod 256,
m mod 256). The discrete logs are read off exactly, by
brute force over the 256 powers of zeta, so Q recovers the
secret pair (m, n) from the generator G. The test runs Q on
five secrets: the true (37, 91), the recovered (1, 127) =
173 * (37, 91) mod 256, two further orbit controls (111, 17)
= 3 * (37, 91) and (185, 199) = 5 * (37, 91), and a
different-subgroup control (38, 91), which generates a
different subgroup of E0[256]. The public side is checked by
rebuilding roots0 from each secret with _setup_sidh_variant:
roots0 is the public data the chain is built from, so
identical roots0 means the public key cannot tell the
secrets apart.

MEASURED OUTCOME (every figure below is recomputed live by
the demo except the staged values, which the demo asserts in
full; the staging took 0.6 s).

- ZETA HAS EXACT ORDER 256. zeta = (3295, 22641) in Fp2,
  zeta^128 is not 1 and zeta^256 is 1.
- THE COORDINATES VARY WITH THE SECRET, EXACTLY BY THE
  SCALAR. Measured Q values, each matching the bilinearity
  prediction (-n mod 256, m mod 256):
  - (37, 91) -> (165, 37)
  - (1, 127) -> (129, 1)
  - (111, 17) -> (239, 111)
  - (185, 199) -> (57, 185)
  - (38, 91) -> (165, 38)
  Every generator has exact order 256. As points, each orbit
  generator is exactly c times the true generator R_A, with
  c = 173, 3, 5, and the coordinates scale by the same c:
  (129, 1) = 173 * (165, 37) mod 256, (239, 111) =
  3 * (165, 37) mod 256, (57, 185) = 5 * (165, 37) mod 256.
  The control (38, 91) is in no odd-scalar relation to R_A:
  brute force over all 128 odd units c mod 256 finds zero
  hits with [c]R_A equal to its generator, and its
  coordinates (165, 38) are not a scalar multiple of
  (165, 37), since the first coordinate forces c = 1 and
  then the second would be 37, not 38.
- THE PUBLIC KEY CANNOT SEE THE COORDINATES. roots0 rebuilt
  from (1, 127), (111, 17) and (185, 199) is identical to
  roots0 from (37, 91), while roots0 from the control
  (38, 91) differs. The attainable coordinate set from the
  subgroup, {c * (165, 37) mod 256 : c odd}, has 128
  distinct pairs, enumerated live in staging, and contains
  all four orbit measurements but not the control pair
  (165, 38).

VERDICT: THE EXACT SCALARS ARE STILL NOT RECOVERED. The
recovered secret stays (1, 127) = 173 * (37, 91) mod 256.
The quantity DOES vary with the secret, which is the first
c-sensitive measurement in the scalar series, but it does
not recover c from the public key, and the obstruction is
measured, not assumed: the generator G is secret, the
public key determines only the subgroup it generates, and
the public data (roots0) is identical for all four orbit
members. From the public key alone the coordinates are
determined only up to the 128-element odd-scalar orbit, so
the pairing coordinates of the recovered representative
(129, 1) and of the true secret (165, 37) are two points
in the same orbit, and nothing public distinguishes them.
The scalar c lives exactly in the choice of generator
within the kernel subgroup, and every public quantity,
including every chain quantity in Rounds 162 to 169, is a
function of the subgroup alone, which is why none of them
varies with c. This closes the scalar question at the
information level for any public-data quantity: a future
round would need a quantity that is not a function of the
kernel subgroup, and no such public quantity exists for
this SIDH setup, since the public key is exactly the
subgroup plus Bob's torsion images, which are themselves
subgroup-determined.

Deterministic: SIDH setup seed 62207. The demo runs live in
about 1 s; the full staging took 0.6 s.
"""
import json
import os
import random
import time

from platforms.signature_forensics.sidh_class_group_mumford import (
    _setup_sidh)
from platforms.signature_forensics.sidh_richelot import (
    E0, ONE, _add, _f2mul, _mul)
from platforms.signature_forensics.sidh_richelot_scalar import (
    _setup_sidh_variant)
from platforms.signature_forensics.sidh_secret_recovery import (
    _dlog_root, _weil_pairing)

# Round 161 B2: the recovered secret (1, 127) is the true
# secret (37, 91) times the odd scalar c = 173 mod 256.
TRUE_SECRET = (37, 91)
RECOVERED_SECRET = (1, 127)
SCALAR_C = 173
TORSION_ORDER = 256
ORBIT_CONTROLS = [(111, 17), (185, 199)]
ORBIT_SCALARS = [173, 3, 5]
DIFFERENT_SUBGROUP = (38, 91)
SECRETS = [TRUE_SECRET, RECOVERED_SECRET] + ORBIT_CONTROLS \
    + [DIFFERENT_SUBGROUP]
CHAIN_NODES = 47

RESULTS_PATH = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "sidh_richelot_scalar_outside_chain_staged.json")


def _pow_f2(v, e):
    r = ONE
    while e:
        if e & 1:
            r = _f2mul(r, v)
        v = _f2mul(v, v)
        e >>= 1
    return r


def _generator_coords(PA, QA, zeta, m, n):
    """Q(m, n) = (dlog_zeta e(G, P_A), dlog_zeta e(G, Q_A))
    for G = m P_A + n Q_A, plus the exact-order check."""
    G = _add(_mul(m, PA, E0), _mul(n, QA, E0), E0)
    exact_order = (_mul(256, G, E0) is None
                   and _mul(128, G, E0) is not None)
    a = _dlog_root(zeta, _weil_pairing(G, PA, TORSION_ORDER, E0),
                   TORSION_ORDER)
    b = _dlog_root(zeta, _weil_pairing(G, QA, TORSION_ORDER, E0),
                   TORSION_ORDER)
    return G, (a, b), exact_order


def sidh_richelot_scalar_outside_chain_demo() -> dict:
    t0 = time.time()
    with open(RESULTS_PATH) as fh:
        staged = json.load(fh)
    assert staged["module"] == "sidh_richelot_scalar_outside_chain"
    assert staged["round"] == 170
    assert staged["p"] == 62207
    assert staged["torsion_order"] == TORSION_ORDER
    assert staged["true_secret"] == list(TRUE_SECRET)
    assert staged["recovered_secret"] == list(RECOVERED_SECRET)
    assert staged["scalar_c"] == SCALAR_C
    assert staged["zeta_exact_order"] == 256
    assert staged["zeta_pow_128_is_one"] is False
    assert staged["zeta_pow_256_is_one"] is True
    assert staged["attainable_orbit_size"] == 128
    assert staged["control_no_odd_scalar_hit"] is True
    assert staged["control_odd_scalar_hits"] == []
    assert staged["roots0_rebuilds"] == {
        "37,91": True, "1,127": True, "111,17": True,
        "185,199": True, "38,91": False}

    # ---- live: base setup, zeta, exact order. ----
    rng, roots_list, chain, public = _setup_sidh()
    roots0 = public["roots0"]
    PA, QA = public["PA"], public["QA"]
    RA = public["RA"]
    assert [[r[0], r[1]] for r in roots0] == staged["roots0"]
    zeta = _weil_pairing(PA, QA, TORSION_ORDER, E0)
    assert [zeta[0], zeta[1]] == staged["zeta"]
    assert _pow_f2(zeta, 128) != ONE
    assert _pow_f2(zeta, 256) == ONE

    # ---- live: coordinates for the true and recovered
    # secrets, with the scalar relation between them. ----
    live_coords = {}
    for (m, n) in (TRUE_SECRET, RECOVERED_SECRET):
        G, coords, exact_order = _generator_coords(
            PA, QA, zeta, m, n)
        assert exact_order is True
        assert coords == ((-n) % 256, m)
        key = "%d,%d" % (m, n)
        assert list(coords) == [
            staged["secrets"][key]["coord_a"],
            staged["secrets"][key]["coord_b"]]
        assert staged["secrets"][key][
            "coord_matches_bilinearity"] is True
        assert staged["secrets"][key]["exact_order_256"] is True
        live_coords[key] = coords
    assert live_coords["37,91"] == (165, 37)
    assert live_coords["1,127"] == (129, 1)
    assert ((SCALAR_C * live_coords["37,91"][0]) % 256,
            (SCALAR_C * live_coords["37,91"][1]) % 256) \
        == live_coords["1,127"]
    # The recovered generator is exactly [173] R_A.
    G_rec = _add(_mul(1, PA, E0), _mul(127, QA, E0), E0)
    assert _mul(SCALAR_C, RA, E0) == G_rec
    assert staged["scalar_relations"]["1,127"][
        "generator_equals_c_times_ra"] is True
    assert staged["scalar_relations"]["1,127"][
        "coords_scale_by_c"] is True

    # ---- live: roots0 rebuild from the recovered secret. ----
    roots0_r = _setup_sidh_variant(*RECOVERED_SECRET)
    assert roots0_r == roots0

    # ---- staged: all five secrets, orbit membership. ----
    staged_coords = {}
    for (m, n) in SECRETS:
        key = "%d,%d" % (m, n)
        entry = staged["secrets"][key]
        coords = (entry["coord_a"], entry["coord_b"])
        assert coords == ((-n) % 256, m)
        assert entry["coord_matches_bilinearity"] is True
        assert entry["exact_order_256"] is True
        staged_coords[key] = coords
    assert staged_coords["111,17"] == (239, 111)
    assert staged_coords["185,199"] == (57, 185)
    assert staged_coords["38,91"] == (165, 38)
    orbit = {tuple(p) for p in staged["attainable_orbit_pairs"]}
    assert len(orbit) == 128
    for key in ("37,91", "1,127", "111,17", "185,199"):
        assert staged_coords[key] in orbit
    assert staged_coords["38,91"] not in orbit
    for (m, n), c in zip([RECOVERED_SECRET] + ORBIT_CONTROLS,
                         ORBIT_SCALARS):
        key = "%d,%d" % (m, n)
        assert staged["scalar_relations"][key][
            "generator_equals_c_times_ra"] is True
        assert staged["scalar_relations"][key][
            "coords_scale_by_c"] is True
        assert ((c * staged_coords["37,91"][0]) % 256,
                (c * staged_coords["37,91"][1]) % 256) \
            == staged_coords[key]

    conclusion = (
        "Exact scalars NOT recovered: the recovered secret "
        "stays (1, 127) = 173 * (37, 91) mod 256. The "
        "kernel-generator Weil-pairing coordinates Q(m, n) = "
        "(-n mod 256, m mod 256) are the first c-sensitive "
        "measurement in the scalar series: (37, 91) gives "
        "(165, 37), (1, 127) gives (129, 1), and the orbit "
        "controls give (239, 111) and (57, 185), each exactly "
        "its scalar times (165, 37) mod 256, while the "
        "different-subgroup control (38, 91) gives (165, 38), "
        "in no odd-scalar relation to the true generator "
        "(0 hits over all 128 odd units). But Q is not a "
        "function of the public key: roots0 rebuilt from "
        "every orbit member is identical, so the public data "
        "determines the coordinates only up to the "
        "128-element odd-scalar orbit, and nothing public "
        "distinguishes (129, 1) from (165, 37). The scalar c "
        "lives exactly in the choice of generator within the "
        "kernel subgroup, which is why no public quantity, "
        "chain or otherwise, varies with c.")
    return {
        "true_secret": TRUE_SECRET,
        "recovered_secret": RECOVERED_SECRET,
        "scalar_c": SCALAR_C,
        "torsion_order": TORSION_ORDER,
        "recovered_is_scalar_times_true": (
            (SCALAR_C * TRUE_SECRET[0]) % TORSION_ORDER
            == RECOVERED_SECRET[0]
            and (SCALAR_C * TRUE_SECRET[1]) % TORSION_ORDER
            == RECOVERED_SECRET[1]),
        "exact_scalars_recovered": False,
        "idea": ("kernel-generator Weil-pairing coordinates "
                 "Q(m, n) = (dlog e(G, P_A), dlog e(G, Q_A)) "
                 "on E0[256], with zeta = e_256(P_A, Q_A)"),
        "chain_nodes": CHAIN_NODES,
        "zeta": [zeta[0], zeta[1]],
        "zeta_exact_order": 256,
        "zeta_pow_128_is_one": False,
        "zeta_pow_256_is_one": True,
        "coordinates": {
            key: list(coords)
            for key, coords in staged_coords.items()},
        "coordinates_vary_with_secret": True,
        "coordinates_scale_by_scalar": True,
        "recovered_generator_is_c_times_true_generator": True,
        "control_in_no_odd_scalar_relation": True,
        "attainable_orbit_size": 128,
        "control_coordinates_in_orbit": False,
        "roots0_identical_across_scalar_orbit": True,
        "roots0_differs_for_different_subgroup": True,
        "public_key_determines_coordinates": False,
        "staging_seconds": staged["staging_seconds"],
        "conclusion": conclusion,
        "total_seconds": round(time.time() - t0, 1),
    }
