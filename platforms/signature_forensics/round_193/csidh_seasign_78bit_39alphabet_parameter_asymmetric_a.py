"""SeaSign acceptance probe, parameters-side follow-up at the
78-bit prime: the 39-ary window shifted ASYMMETRICALLY to
(R, A) = (129, 98), A down by 10, R fixed (Round 193).

Background. At the 78-bit prime (p = 154975701731876023378379)
the 39-ary reading ran ABOVE expected three times in a row
at the (129, 108) parameters. Round 186 (fixed secrets:
all-minus-2, all-plus-2, mixed): acceptance 0.0913 vs 0.0840
expected over 45 signatures / 493 trials, z = +0.58.
Round 188 (first fresh 39-ary secret, seed 1765):
acceptance 0.1018 over 442 trials, z = +1.35. Round 189
(prime-side probe, fresh secret seed 1766 at the 76-bit
prime, p = 54311140569212850703379): acceptance 0.0918 over
490 trials, z = +0.63. Pooled three readings: 135 successes
over 1425 trials, observed 0.0947 vs expected 0.0840,
gap +15.31 successes, z = +1.46, p = 0.1437, still inside
2 sigma. Round 190 then probed the parameters direction
with a symmetric shift UP to (R, A) = (139, 118), both
bounds up by 10, same 78-bit prime, fresh secret seed 1907,
acceptance 0.1087 over 414 trials vs recomputed expected
(237/279)^14 = 0.10186, z = +0.46, observed-over-expected
ratio 1.067 vs the pooled old ratio 1.128. Round 191
probed it with a symmetric shift DOWN to (R, A) =
(119, 98), both bounds down by 10, fresh secret seed 1917,
acceptance 0.0617 over 729 trials vs recomputed expected
(197/239)^14 = 0.06683, z = -0.55, ratio 0.924. Pooled five
readings (the three old readings at 0.0840, the Round 190
reading at 0.10186, and the Round 191 reading at 0.06683,
heterogeneous expected values): 225 successes over 2568
trials, gap +14.42 successes, z = +1.04, p = 0.2992, still
inside 2 sigma. Round 192 probed it with an ASYMMETRIC
shift to (R, A) = (139, 108), R up by 10, A fixed, fresh
secret seed 1927, acceptance 0.0296 over 1518 trials vs
recomputed expected (217/279)^14 = 0.02965, z = -0.0,
ratio 1.000. Pooled six readings (the three old readings
at 0.0840, the Round 190 reading at 0.10186, the Round 191
reading at 0.06683, and the Round 192 reading at 0.02965,
heterogeneous expected values): 270 successes over 4086
trials, gap +14.42 successes, z = +0.94, p = 0.3486, still
inside 2 sigma. Round 192 verdict: the parameter shift
removes the excess, points at the original (129, 108)
parameters, with the caveat that R moved while A stayed,
so it points at R = 129 (or the original pair jointly) and
away from A = 108 alone, but one normal reading cannot
prove it against fluctuation, and no second shifted-window
secret is run.

Design. This module tests the parameters direction from
the OTHER side of the asymmetric pair: an ASYMMETRIC
shift that moves only the A bound, so the reading isolates
WHICH bound the excess follows. The window moves from
(R, A) = (129, 108) to (R, A) = (129, 98): A down by 10, R
fixed at 129, at the same 78-bit prime, the same 39-ary
alphabet, the same corrected challenge-hash offset -19
(digits {-19..19}), the same secret bound [-2, 2], and the
same signing and verification logic. Exactly one parameter
changes and nothing else. The gap becomes R - A = 31,
above the maximum possible |e_i - sk_i| = 21, so the
rejection-sampling uniformity argument is intact and the
expected acceptance follows the same formula with the new
pair: ((2 * 98 + 1) / (2 * 129 + 1))^14 = (197/259)^14 =
0.02169 (recomputed in this module, not copied from any
brief; the brief figure was verified correct by
recomputation, true value 0.02169354). The verdict compares
the measured acceptance against this recomputed 0.02169,
never against the old 0.0840, the symmetric-shift values
0.10186 and 0.06683, or the Round 192 asymmetric value
0.02965. A fresh secret from seed 1937 is used, so the key
changes too: the key was already exonerated as the cause by
the seed 1765 reading, which ran above expected with a fresh
key, so the reading discriminates the window, not the key.
The new pair (129, 98) collides with no ladder pair: it
shares R with the original 39-ary pair, but A = 98 matches
no ladder pair (nearest are 37-ary (122, 102) and 39-ary
(129, 108)), and it is not the original pair.

Hypothesis. H_param_A: the pooled excess is tied to the
A = 108 bound (or to the original pair jointly). H_param_R:
the excess is tied to the R = 129 bound. The asymmetric
shift separates them because R is unchanged while A moves.
Prediction under H_param_A: the asymmetric reading is
normal (single-reading z inside 1), because the A bound
that carried the excess has moved. Prediction under
H_param_R, or under a parameter-invariant mechanism (prime,
alphabet, offset): the asymmetric reading still runs above
its own recomputed expected (z above +1, ratio near 1.13),
because R = 129, the prime, the alphabet, and the offset
are all unchanged. A single normal reading cannot prove
H_param_A against fluctuation, so the pooled seven-reading
test (the three old readings at 0.0840, the Round 190
upward reading at 0.10186, the Round 191 downward reading
at 0.06683, the Round 192 asymmetric-R reading at 0.02965,
and this reading at 0.02169, heterogeneous expected values,
one pooled z) is reported alongside, with this reading's
observed-over-expected ratio compared against the pooled
old ratio 1.128 and the Round 190 ratio 1.067, the Round
191 ratio 0.924, and the Round 192 ratio 1.000. If this
reading is normal too, the two asymmetric readings
together point at the original pair jointly: moving either
bound alone removes the excess, so the excess follows the
(129, 108) window as a whole, not R = 129 alone and not
A = 108 alone.

Power. The asymmetric window is less accepting, so 45
signatures need about 45 / 0.02169 = 2074 trials, against
1518 for the R-up shift, 414 for the upward shift, and 729
for the downward shift. At the measured Round 192 pace of
2.40 seconds per trial (3636.5 seconds over 1518 trials),
that is about 4970 seconds, about 83 minutes of signing,
which is affordable for one staged run and is the price of
completing the asymmetric pair. Statistical power is
comparable to the earlier probes, not weaker: at n = 2074
the binomial standard deviation of the success count is
sqrt(2074 * 0.02169 * 0.97831) = 6.63 successes, against
6.61 for the Round 192 asymmetric shift (n = 1518), 6.15
for the upward shift (n = 414), and 6.74 for the downward
shift (n = 729). If the old excess ratio 1.128 persisted at
this window, the expected z would be +0.87; if the Round
190 ratio 1.067 persisted, +0.45. Either is in the same
discriminating range as the earlier probes, whose
single-reading z values were +0.46, -0.55, and -0.0.

Candidates considered and rejected. (1) The mirror
asymmetric shift (R, A) = (129, 118), A up 10, R fixed:
rejected as INVALID, not merely weaker. Its gap is
R - A = 11, below the maximum |e_i - sk_i| = 21, so the
accepted interval for r_i overhangs [-R, R] for extreme
e_i - sk_i, the per-coordinate acceptance is no longer
(2A + 1) / (2R + 1) uniformly, and the formula expected
value does not apply. No reading at that window could be
compared against a recomputed expected value. (2) The
R-up asymmetric shift (R, A) = (139, 108), R up 10, A
fixed, gap 31: already run in Round 192 with fresh secret
seed 1927, acceptance 0.0296 over 1518 trials, z = -0.0,
ratio 1.000. Repeating it would be a second shifted-window
secret at a shifted window, which the task prohibits; it is
a prior reading here, not a candidate. (3) A second
shifted-window secret at the upward (139, 118) window or
the downward (119, 98) window: rejected. Both windows
already ran with a fresh secret, and the task prohibits a
second shifted-window secret; repeating the same window
adds a second draw of the same lever, not a different test
of the direction. (4) A second fresh 39-ary secret at the
original (129, 108) parameters at either prime: rejected.
The question at the original parameters is already settled
by three readings, and the task prohibits it. (5) A second
fresh secret for 19-ary through 37-ary: rejected. Those
questions are closed (19-ary pooled z = 0.04,
p = 0.9656; 33-ary pooled z = -0.07, p = 0.943; 35-ary
pooled z = -0.08, p = 0.9388; 37-ary pooled three readings
z = +0.87, p = 0.3846), and the task prohibits it.
(6) Challenge-hash offset shift (offset -18 or -20
instead of -19): rejected, carried from Round 190. The
offset is tied to the digit range: offset -18 gives
digits {-18..20} and offset -20 gives digits {-20..18},
so the maximum |e_i - sk_i| becomes 22, larger than
R - A = 21, and the per-coordinate acceptance is no longer
(2A + 1) / (2R + 1) uniformly. (7) Shifted (R, A) at the
76-bit prime: rejected, carried from Round 190. It changes
the prime and the parameters together, so no outcome could
attribute the reading to one of them. (8) Changing the
R - A gap below 21 in any other way: rejected, same
reason as (1). The chosen A-down asymmetric shift is the
only candidate that changes exactly one bound, keeps the
formula valid, and completes the asymmetric pair with
Round 192.

Tests, all at the asymmetric 39-ary parameters (R, A) =
(129, 98), expected acceptance (197/259)^14 = 0.02169
(recomputed from the formula in this module, not copied
from any brief):
1. Fresh secret at the 78-bit prime: a new secret key pair
   from seed 1937, 45 signatures, acceptance measured
   against the recomputed 0.02169.
2. Rejection decomposition: for rejected commitments, which
   digit positions caused the rejection, per-position
   rejection rates, and the distribution of the challenge
   digits vs uniform. Rejections should be uniform across
   the 14 positions and challenge digits uniform over the 39
   values; concentration would point at a mechanism. The
   digit range is verified explicitly: min -19, max 19, and
   digits -19 and 19 must both appear. Expected failed
   positions per rejected trial at the new window:
   14 * (62/259) / (1 - 0.02169) = 3.43.
3. Pooled significance: the three old 39-ary readings at
   (129, 108) (Round 186 fixed, seed 1765, seed 1766), the
   Round 190 upward-shifted reading at (139, 118), the
   Round 191 downward-shifted reading at (119, 98), the
   Round 192 asymmetric-R reading at (139, 108), and this
   new asymmetric reading combined into one pooled
   seven-reading test with heterogeneous expected values,
   with the pooled gap, its z-score, and an updated
   verdict. The pooled six-reading test (old three plus
   Rounds 190, 191, and 192), the pooled five-reading test
   (old three plus Rounds 190 and 191), and the pooled
   three-reading test at the old parameters are reported
   alongside.

The isogeny machinery is the prime-parameterized copy of the
Round 188 probe helpers at the 78-bit prime, with the
CORRECTED challenge-hash offset -19, so the digits are
exactly {-19..19}. The Round 174 76-bit module mapped
the challenge hash with offset -12 for a 27-ary challenge,
giving digits in {-12..14}, not the intended {-13..13}:
its staged signatures contain the digit 14 twenty-two
times and never -13. No hash-mapping line is copied from
that module; the mapping here is written fresh for the
39-ary alphabet, where offset -19 is the correct one. The
signing and verification logic, the challenge hash (SHA-256
over "commitment_j|message"), and the rejection rule
(accept iff every coordinate of z = r + e - sk lies in
[-98, 98]) are otherwise unchanged. The staged driver lives
in the Round 193 stage directory (NOT /tmp, which VM
restarts clear); each signing stage checkpoints after each
signature so a restart resumes from the last completed
signature, with a per-signature RNG derived from the stage
seed so resumed runs reproduce the same signatures. The
demo loads the shipped staged artifacts and runs a small
live set (re-verification of one staged signature, one live
tamper check) in tens of seconds.

Seed note. Seed 1937 is a fresh seed in the 193x range,
unused as a fresh-signing-secret seed: the
fresh-signing-secret sequence runs 1754 through 1766
(seeds 1754 and 1755 at 19-ary, 1756 at 23-ary, 1757 at
25-ary, 1758 at 27-ary, 1759 at 29-ary, 1760 at 31-ary,
1761 at 33-ary, 1762 at 35-ary, 1763 and 1764 at 37-ary,
1765 at 39-ary, 1766 at 39-ary at the 76-bit prime), plus
1907 at 39-ary at the upward-shifted (139, 118) window,
plus 1917 at 39-ary at the downward-shifted (119, 98)
window, plus 1927 at 39-ary at the asymmetric (139, 108)
window, and 1937 appears in none of them (verified by a
word-boundary search over the shipped modules before the
run). The fresh secret here is the first draw of
random.Random(1937) sampling in [-2, 2]^14, and it differs
from the three old signing secrets, from the old
key-exchange secret at this prime, and from all sixteen
earlier fresh secrets (seeds 1754-1766, 1907, 1917, and
1927).

Class data: the exact class-group data for this prime was
established in Round 174 and is loaded from the shipped
Round 174 staged JSON (repo-local) and cross-checked live
here: acting group 940,996,953,375 cyclic, max order
313,665,651,125, conductor ratio 3x holds, smallest ideal
order [l_11] = 12,546,626,045 = h_max/25. The Round 174
key-exchange shared j = 75178235208152955901493 and the
17-alphabet stage-1 key-exchange shared j =
52390610343570529733709 are also asserted live against
their shipped staged JSONs; both contain the digit run
1782 and must survive any rename transform unchanged.

Expected acceptances used in this module are all recomputed
from the formula expected = ((2A + 1) / (2R + 1))^14, and
cross-checked against the previous rounds' staged modules:
41-ary at (136, 114) gives (229/273)^14 = 0.08539; shifted
39-ary up at (139, 118) gives (237/279)^14 = 0.10186;
shifted 39-ary down at (119, 98) gives (197/239)^14 =
0.06683; asymmetric 39-ary at (139, 108) gives
(217/279)^14 = 0.02965; asymmetric 39-ary at (129, 98)
gives (197/259)^14 = 0.02169; 39-ary at (129, 108) gives
(217/259)^14 = 0.08399; 37-ary at (122, 102) gives
(205/245)^14 = 0.08246; 35-ary at (115, 96) gives
(193/231)^14 = 0.08077; 33-ary at (108, 90) gives
(181/217)^14 = 0.07890; 31-ary at (101, 84) gives
(169/203)^14 = 0.07682; 29-ary at (94, 78) gives
(157/189)^14 = 0.07450; 25-ary at (80, 66) gives
(133/161)^14 = 0.06892; 23-ary at (73, 60) gives
(121/147)^14 = 0.06555; 19-ary at (59, 48) gives
(97/119)^14 = 0.05717. BRIEF CORRECTION, carried from
Round 183: the Round 183 brief stated (181/217)^14 =
0.07898475, but the true value is 0.07889760, so 0.0789 is
correct and the brief value is off by about 0.000087; the
Round 183 B1 worker caught it by recomputing from the
formula, and this module uses the recomputed 0.0789 and
discloses the correction here; the wrong value appears
nowhere as a value. The 39-ary value (217/259)^14 =
0.08399 was recomputed in this module and cross-checked
against the Round 186 39-ary module, which states the same
value; the Round 186 brief candidate was verified right by
recomputation in Round 187, and no correction applies to
it. BRIEF CORRECTION, carried from Round 185: the Round
185 brief stated (205/245)^14 as about 0.0823, but the true
value is 0.08245725, so 0.0825 is correct and the brief
value is low by about 0.00016; the wrong value appears
nowhere as a value. BRIEF CORRECTION, carried from Round
189: the Round 189 brief stated (253/301)^14 as about
0.0876, but the true value is 0.08785295, so 0.0879 is
correct and the brief value is low by about 0.00025; the
wrong value appears nowhere as a value. BRIEF CORRECTION,
carried from Round 191: the Round 191 brief stated
(277/329)^14 as about 0.0898, but the true value is
0.08994441, so 0.0899 is correct. BRIEF CHECK, this round:
the Round 193 brief stated (197/259)^14 as about 0.02169,
and the true value is 0.02169354, so 0.02169 is correct at
five decimals; no correction applies. This is the eleventh
brief acceptance figure checked by recomputation and the
third found right (186, 187, and 193 right; 173, 183, 185,
188, 189, 190, 191, and 192 wrong). STAGED-DATA NOTE,
carried from Round 187: the Round 186 base module's stage 3
counted -18/18 while labeling them -19/19, so the shipped
Round 186 stage-3 JSON field challenge_digit_minus19_count
(15) holds the -18 count (the staged signatures contain
-19 nineteen times and -18 fifteen times); this module
grounds the Round 186 reading only in the trial and
signature counts and the digit min/max, all verified against
the staged signatures, and never reads that count field.
BASE-MODULE NOTE: the Round 192 base module was verified
before this transform. Its expected-acceptance list, its
challenge docstring (-19..19), its gap asserts
(R - A == 31, R - A >= 21, A + 21 < R, with A + 21 = 129
< 139 = R for its window), and its stage-3 loader paths
(round_174, round_186, round_188, round_189, round_190,
round_191, round_175) were all recomputed or checked and
found correct, with no stale round_184 path and no stale
-17/17 label. Its shifted-window expected acceptances
((237/279)^14 = 0.10186336 for the upward shift,
(197/239)^14 = 0.06682771 for the downward shift,
(217/279)^14 = 0.02964677 for the asymmetric shift) were
verified by recomputation before trusting them as
cross-checks. The Round 192 brief numbers for this round
(the six 39-ary readings and the pooled z = +0.94,
p = 0.3486) were recomputed from the shipped staged JSONs
and found correct. Two defects were found and fixed here,
not carried forward. (1) The Round 192 Power section
carried the earlier-probe pace of about 2.8 seconds per
trial and about 70 minutes of signing, but the Round 192
run itself measured 3636.5 seconds over 1518 trials, which
is 2.40 seconds per trial and 60.6 minutes; this module
grounds its projection in the measured Round 192 pace
(2.40 seconds per trial, about 4970 seconds for 2074
trials). (2) The Round 192 gap-assert comment
("A + 21 = 129 < 139 = R") is window-specific, so it was
rewritten for this window ("A + 21 = 119 < 129 = R") and
the three gap asserts were re-verified for (129, 98)
instead of carried blindly: the gap is still 31, not 21,
and 98 + 21 = 119 is still below R = 129. The transform
itself used exact unique-string replacements only, no
generic numeric word-boundary substitution, and the 1917
and 1927 prior-reading entries, constants, and freshness
asserts were checked by hand after running, following the
Round 192 transform note.

Remaining toy simplifications, disclosed. The challenge
space is 39^14 (~74.0 bits), still toy next to production
SeaSign. The class numbers and ideal orders are NOT
re-derived here; this probe reuses the prime whose exact
class-group data was established in Round 174 and checks
only primality, the p + 1 factorisation, and the shipped
class data live. Acceptance is proven secret-independent by
the rejection-sampling argument (R - A = 31 is above the
maximum possible |e_i - sk_i| = 21), so any key-specific
reading would itself need a mechanism outside that
argument, such as a commitment-side effect; the
decomposition test is designed to look for one. One fresh
secret cannot prove a key effect is absent in general; it
can only show whether this fresh key reads above expected
or normal, which is the discriminating observation the
task asks for. One asymmetric-shift reading likewise cannot
prove a parameter effect is present or absent in general;
it can only show whether the excess survives moving A
alone or not. A normal reading would point at A = 108
(or the original pair jointly) and away from R = 129
alone; an above-expected reading would point at R = 129
(or the prime, or a parameter-invariant mechanism) and
away from A = 108 alone.
"""





import os
import sys

# Top-level repo-root bootstrap: the module lives in
# platforms/signature_forensics/round_193/, four levels below
# the repo root, so 4x dirname is required (3x would resolve
# to platforms/). Count the dirname calls when verifying.
_REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))))
if _REPO_ROOT not in sys.path:
    sys.path.insert(0, _REPO_ROOT)

import hashlib
import json
import math
import random
import time
from pathlib import Path

P78 = 154975701731876023378379
ELLS = [3, 5, 7, 11, 13, 17, 19, 23, 29, 37, 41, 47, 53, 61]
TWIST_D = 2
E0 = (0, 1, 0)

SK_BOUND = 2
R_BOUND = 129
A_BOUND = 98
CHALLENGE_BASE = 39
CHALLENGE_POSITIONS = len(ELLS)
CHALLENGE_SPACE = CHALLENGE_BASE ** CHALLENGE_POSITIONS


def _expected_acceptance(r_bound, a_bound):
    """Expected SeaSign acceptance from the formula, with
    the challenge alphabet fixed at 39-ary and 14 positions:
    ((2A + 1) / (2R + 1))^14. Every expected value in this
    module is computed through this function."""
    return ((2 * a_bound + 1) / (2 * r_bound + 1)) \
        ** CHALLENGE_POSITIONS


EXPECTED_ACCEPTANCE = _expected_acceptance(R_BOUND, A_BOUND)
OLD_EXPECTED_ACCEPTANCE = _expected_acceptance(129, 108)

# Miller-Rabin bases. The twelve prime bases 2..37 are
# deterministic below 318665857834031151167461
# (Sorenson-Webster); this prime is inside that
# bound, so primality rests on them. The seven-base
# pattern of Rounds 158/159 is deterministic only for
# n < 3474749660383 and is not used as the claim here.
BASES_12 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
BASES_13 = BASES_12 + [41]
MR12_BOUND = 318665857834031151167461
PRIMALITY_BASES = BASES_12
PRIMALITY_BASES_7 = [2, 3, 5, 7, 11, 13, 17]
PRIMALITY_BASES_EXT = BASES_13

# Fresh secret, first draw of random.Random(seed) sampling
# in [-2, 2]^14. It differs from the three old signing
# secrets (all-minus-2, all-plus-2, mixed), from the old
# key exchange secret at this prime, and from the sixteen
# earlier fresh secrets (seed 1754, Round 177; seed 1755,
# Round 178; seed 1756, Round 179; seed 1757, Round 180;
# seed 1758, Round 181; seed 1759, Round 182; seed 1760,
# Round 183; seed 1761, Round 184; seed 1762, Round 185;
# seed 1763, Round 186; seed 1764, Round 187;
# seed 1765, Round 188; seed 1766, Round 189;
# seed 1907, Round 190;
# seed 1917, Round 191;
# seed 1927, Round 192).
FRESH_SEED_78 = 1937
SEED = 1937
# Fresh secrets by seed, INT keys (a flagship test looks
# secrets up by integer seed, never by a string key).
FRESH_SECRETS_BY_SEED = {
    1754: [-1, -1, 1, 1, -2, 0, 2, 1, 0, 2, 2, 1, -2, -1],
    1755: [0, 1, 1, -2, -1, -1, 0, -1, -2, 1, -2, -1, -2, -2],
    1756: [0, 1, 0, 1, 2, 1, 2, 1, 1, 0, 2, 1, 2, -1],
    1757: [2, 1, 1, -2, 0, -1, 2, -2, 2, 2, 1, -1, -1, 1],
    1758: [-1, 0, 1, 2, 2, 2, 1, 1, 2, 0, -2, 1, -1, 2],
    1759: [1, -1, 2, 2, 1, -2, -2, 2, 2, 0, -1, 0, 1, 0],
    1760: [2, 2, -1, -2, 1, -1, 2, -1, 1, -2, 1, 1, 1, 0],
    1761: [-2, 1, 2, 0, 2, -2, 0, -2, 0, 2, 2, -1, 1, -1],
    1762: [0, 2, -1, -1, -2, -2, -2, 0, -2, 1, 0, -1, 1, -1],
    1763: [2, 0, 0, -1, -1, 1, -1, 2, -1, -2, -1, 1, -1, 1],
    1764: [-1, -2, 0, 1, 1, -1, -1, 0, -1, -2, 2, -1, 2, 2],
    1765: [-1, -1, -1, 1, 2, 0, -1, 2, -2, -1, 2, 2, 1, -2],
    1766: [-1, 0, 1, 1, 0, -2, 2, -1, 2, 0, 2, -1, 0, 0],
    1907: [-1, -1, 2, 1, 2, 1, 0, 0, 0, -1, 0, -1, 0, -1],
    1917: [-1, -2, -1, -1, 2, -2, 2, -1, -2, -2, 1, 2, -2, 0],
    1927: [0, 1, 1, -2, -2, 2, -1, 2, 0, 0, 2, 1, -1, 1],
    1937: [2, -1, 1, 2, 1, -2, -2, 0, 1, 2, -1, 2, 2, 2],
}
FRESH_SECRET_78 = [2, -1, 1, 2, 1, -2, -2, 0, 1, 2, -1, 2, 2, 2]
FRESH_SECRET_1765 = [-1, -1, -1, 1, 2, 0, -1, 2, -2, -1, 2, 2, 1, -2]
FRESH_SECRET_1766 = [-1, 0, 1, 1, 0, -2, 2, -1, 2, 0, 2, -1, 0, 0]
FRESH_SECRET_1917 = [-1, -2, -1, -1, 2, -2, 2, -1, -2, -2, 1, 2, -2, 0]
FRESH_SECRET_1927 = [0, 1, 1, -2, -2, 2, -1, 2, 0, 0, 2, 1, -1, 1]
FRESH_SECRET_1937 = [2, -1, 1, 2, 1, -2, -2, 0, 1, 2, -1, 2, 2, 2]
FRESH_SECRET_1907 = [-1, -1, 2, 1, 2, 1, 0, 0, 0, -1, 0, -1, 0, -1]
FRESH_SECRET_1761 = [-2, 1, 2, 0, 2, -2, 0, -2, 0, 2, 2, -1, 1, -1]
FRESH_SECRET_1762 = [0, 2, -1, -1, -2, -2, -2, 0, -2, 1, 0, -1, 1, -1]
FRESH_SECRET_1763 = [2, 0, 0, -1, -1, 1, -1, 2, -1, -2, -1, 1, -1, 1]
FRESH_SECRET_1764 = [-1, -2, 0, 1, 1, -1, -1, 0, -1, -2, 2, -1, 2, 2]
FRESH_SECRET_1760 = [2, 2, -1, -2, 1, -1, 2, -1, 1, -2, 1, 1, 1, 0]
FRESH_SECRET_1759 = [1, -1, 2, 2, 1, -2, -2, 2, 2, 0, -1, 0, 1, 0]
FRESH_SECRET_1758 = [-1, 0, 1, 2, 2, 2, 1, 1, 2, 0, -2, 1, -1, 2]
FRESH_SECRET_1757 = [2, 1, 1, -2, 0, -1, 2, -2, 2, 2, 1, -1, -1, 1]
FRESH_SECRET_1754 = [-1, -1, 1, 1, -2, 0, 2, 1, 0, 2, 2, 1, -2, -1]
FRESH_SECRET_1755 = [0, 1, 1, -2, -1, -1, 0, -1, -2, 1, -2, -1, -2, -2]
FRESH_SECRET_1756 = [0, 1, 0, 1, 2, 1, 2, 1, 1, 0, 2, 1, 2, -1]
OLD_SECRETS = {
    "all_minus2": [-2] * 14,
    "all_plus2": [2] * 14,
    "mixed": [2, -2, 1, -1, 0, 2, -2, 1, 0, -1, 2, -1, 2, -1],
}
OLD_KEX_ALICE_78 = [1, 0, -2, 1, 2, -1, 0, 1, -1, 2, 0, -2, 1, 2]
# Round 186 39-ary reading at the 78-bit prime, recomputed
# from the shipped staged stage-3 JSON, not copied from any
# brief: 45 signatures over 493 trials with the fixed
# (non-fresh) secrets, acceptance 0.0913 vs expected 0.0840,
# about 0.58 sigma above the binomial std at n = 493.
ROUND186_39ARY_TRIALS = 493
ROUND186_39ARY_SUCCESSES = 45
ROUND1765_39ARY_TRIALS = 442
ROUND1765_39ARY_SUCCESSES = 45
ROUND1766_39ARY_TRIALS = 490
ROUND1766_39ARY_SUCCESSES = 45
ROUND1907_39ARY_TRIALS = 414
ROUND1907_39ARY_SUCCESSES = 45
ROUND1917_39ARY_TRIALS = 729
ROUND1917_39ARY_SUCCESSES = 45
ROUND1927_39ARY_TRIALS = 1518
ROUND1927_39ARY_SUCCESSES = 45
ROUND186_39ARY_READING_78 = (39, 129, 108, 493, 45)
SEED1765_39ARY_READING_78 = (39, 129, 108, 442, 45)
SEED1766_39ARY_READING_76 = (39, 129, 108, 490, 45)
ROUND1907_39ARY_READING_78 = (39, 139, 118, 414, 45)
ROUND1917_39ARY_READING_78 = (39, 119, 98, 729, 45)
ROUND1927_39ARY_READING_78 = (39, 139, 108, 1518, 45)


# Round 174 key-exchange constants, cross-checked live in
# the demo against their shipped staged JSONs (NOT
# recomputed here). Both contain the digit run 1782 and
# must survive any rename transform unchanged: the Round
# 174 key exchange at this prime shared
# j = 75178235208152955901493, and the 17-alphabet stage-1
# key exchange shared j = 52390610343570529733709.
KEX_SHARED_J_ROUND174 = 75178235208152955901493
KEX_SHARED_J_17ALPHABET = 52390610343570529733709

# The Round 186 39-ary reading at this prime: (alphabet,
# R, A, trials, successes). The expected acceptance for the
# row is recomputed from the formula, never copied.
ROUND186_READING_78 = [ROUND186_39ARY_READING_78]

# The 19-ary fresh-secret series is CLOSED (seeds 1754 and
# 1755 both read normal, pooled 78-bit z = 0.04, p = 0.9656
# over 3211 trials) and is not extended by this module; the
# two readings are recorded here only as context, with their
# expected acceptances recomputed from the formula.
# 19-ary at (59, 48): seed 1754, 45 signatures over 766
# trials, acceptance 0.0587; seed 1755, 45 signatures over
# 778 trials, acceptance 0.0578.
SEED1754_19ARY_TRIALS = 766
SEED1755_19ARY_TRIALS = 778

# Sanity: the acceptance window must satisfy R - A >= 21,
# the maximum possible |e_i - sk_i| with e_i in {-19..19}
# and sk_i in [-2, 2]. Here R - A = 31, which is above 21,
# so the formula still holds exactly: for any e_i and sk_i,
# the accepted interval for r_i, [-A - e_i + sk_i,
# A - e_i + sk_i], has length 2A + 1 and centre of magnitude
# at most 21, so it lies entirely inside [-R, R] because
# A + 21 = 119 < 129 = R, and the per-coordinate acceptance
# is exactly (2A + 1) / (2R + 1), independent of e_i and
# sk_i. A gap BELOW 21 would break this: the interval would
# overhang [-R, R] for extreme e_i - sk_i, and the formula
# would not apply. That is why the mirror asymmetric shift
# (129, 118), gap 11, is rejected in the docstring.
assert R_BOUND - A_BOUND == 31
assert R_BOUND - A_BOUND >= 21
assert A_BOUND + 21 < R_BOUND
assert CHALLENGE_BASE // 2 == 19
assert P78 + 1 == 4 * 3 * 5 * 7 * 11 * 13 * 17 * 19 * 23 * 29 \
    * 37 * 41 * 47 * 53 * 61 * 223 * 233
assert P78.bit_length() == 78


def _add(Pt, Qt, c, p):
    a2, a4, _a6 = c
    if Pt is None:
        return Qt
    if Qt is None:
        return Pt
    x1, y1 = Pt
    x2, y2 = Qt
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if Pt == Qt:
        lam = ((3 * x1 * x1 + 2 * a2 * x1 + a4)
               * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam - a2 - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def _mul(k, Pt, c, p):
    R = None
    while k:
        if k & 1:
            R = _add(R, Pt, c, p)
        Pt = _add(Pt, Pt, c, p)
        k >>= 1
    return R


def _find_point(c, rng, p):
    a2, a4, a6 = c
    while True:
        x = rng.randrange(p)
        rhs = (x ** 3 + a2 * x * x + a4 * x + a6) % p
        if rhs != 0 and pow(rhs, (p - 1) // 2, p) == 1:
            return (x, pow(rhs, (p + 1) // 4, p))


def _j_invariant(c, p):
    a2, a4, a6 = c
    inv3 = pow(3, -1, p)
    ap = (a4 - a2 * a2 * inv3) % p
    bp = (a6 - a2 * a4 * inv3
          + 2 * a2 ** 3 * pow(27, -1, p)) % p
    den = (4 * ap ** 3 + 27 * bp * bp) % p
    if den == 0:
        return None
    return (1728 * 4 * ap ** 3 * pow(den, -1, p)) % p


def _solve3(rows, p):
    M = [r[:] for r in rows]
    n = 3
    for col in range(n):
        piv = next((r for r in range(col, n)
                    if M[r][col] % p != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, p)
        M[col] = [(v * inv) % p for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] % p != 0:
                f = M[r][col]
                M[r] = [(M[r][k] - f * M[col][k]) % p
                        for k in range(n + 1)]
    return [M[i][n] for i in range(n)]


def _isogeny(c, Pt, ell, rng, p):
    import itertools
    G = [None]
    Q = Pt
    for _ in range(ell - 1):
        G.append(Q)
        Q = _add(Q, Pt, c, p)

    def phi(R):
        xs = 0
        ys = 0
        for S in G:
            T = _add(R, S, c, p)
            if T is None:
                return None
            xs = (xs + T[0]) % p
            ys = (ys + T[1]) % p
        return (xs, ys)

    imgs = []
    tries = 0
    while len(imgs) < 3 and tries < 50:
        R = _find_point(c, rng, p)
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
            rows.append([X * X % p, X, 1,
                         (Y * Y - X ** 3) % p])
        sol = _solve3(rows, p)
        if sol is None:
            continue
        A2, A4, A6 = sol
        if not all((Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6))
                   % p == 0 for X, Y in imgs):
            continue
        good = True
        for _ in range(3):
            R = _find_point(c, rng, p)
            T = phi(R)
            if T is None:
                continue
            X, Y = T
            if (Y * Y - (X ** 3 + A2 * X * X + A4 * X + A6)) % p:
                good = False
                break
        if good:
            return (A2, A4, A6)
    return None


def _torsion_point(c, ell, rng, p):
    for _ in range(20):
        R = _find_point(c, rng, p)
        Q = _mul((p + 1) // ell, R, c, p)
        if Q is not None and _mul(ell, Q, c, p) is None:
            return Q
    return None


def _twist(c, d, p):
    a2, a4, a6 = c
    return ((d * a2) % p, (d * d * a4) % p,
            (d ** 3 * a6) % p)


def _apply_ell(c, ell, direction, rng, p):
    if direction > 0:
        Q = _torsion_point(c, ell, rng, p)
        if Q is None:
            return None
        return _isogeny(c, Q, ell, rng, p)
    ct = _twist(c, TWIST_D, p)
    Q = _torsion_point(ct, ell, rng, p)
    if Q is None:
        return None
    c2 = _isogeny(ct, Q, ell, rng, p)
    if c2 is None:
        return None
    return _twist(c2, pow(TWIST_D, -1, p), p)


def _apply_key(c, exps, rng, p):
    cur = c
    for ell, e in zip(ELLS, exps):
        for _ in range(abs(e)):
            cur = _apply_ell(cur, ell, 1 if e > 0 else -1, rng, p)
            if cur is None:
                return None
    return cur


def _is_prime_mr(n, bases):
    """Deterministic Miller-Rabin over the given bases.
    Stdlib-only: no sympy dependency."""
    if n < 2:
        return False
    for small in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41):
        if n % small == 0:
            return n == small
    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in bases:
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


def _is_prime(n):
    """Primality for this module: the twelve prime bases 2..37
    carry the claim (deterministic below
    318665857834031151167461, Sorenson-Webster); the thirteen-
    base set 2..41 is a cross-check."""
    return _is_prime_mr(n, BASES_12)


def _challenge(commitment_j, message):
    """Base-39 challenge: SHA-256 -> integer mod 39^14 ->
    14 base-39 digits mapped to {-19, -18, -17, -16, -15, -14, -13, -12, -11, -10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19}."""
    digest = hashlib.sha256(
        f"{commitment_j}|{message}".encode()).digest()
    n = int.from_bytes(digest, "big") % CHALLENGE_SPACE
    e = []
    for _ in range(CHALLENGE_POSITIONS):
        e.append((n % CHALLENGE_BASE) - 19)
        n //= CHALLENGE_BASE
    if all(v == 0 for v in e):
        e[0] = 1
    return e


def _sample_vector(rng, bound):
    while True:
        v = [rng.randint(-bound, bound) for _ in ELLS]
        if any(x != 0 for x in v):
            return v


# ----------------------------------------------------------------
# SeaSign-style signatures with rejection sampling at the
# 39-ary challenge space, shifted window R = 129, A = 98,
# at either prime.
#
# Secret key: exponent vector sk in [-SK_BOUND, SK_BOUND]^14.
# Public key: the curve E_pk = [sk]E0 (reported as its
# j-invariant; the curve itself is kept for verification).
# Sign(m): repeat sampling r in [-R_BOUND, R_BOUND]^14 and
#   commitment C = [r]E0, challenge e = H(j(C) || m),
#   response z = r + e - sk, until every coordinate of z
#   lies in [-A_BOUND, A_BOUND]. The trace variant records
#   every trial (accepted and rejected): the randomness r,
#   the challenge e, and the list of positions where z fell
#   outside [-A_BOUND, A_BOUND]. A None commitment (the
#   group action failed) is recorded separately and does
#   not count as a rejection trial, matching the Round 173
#   control probe convention.
# Verify(pk, m, sig): recompute e from j(C) and m, then
#   check [z]E_pk == [e]C (equal j-invariants). Correct
#   because [z]E_pk = [z + sk]E0 = [r + e]E0 = [e]C.
# ----------------------------------------------------------------


def probe_keygen(rng, p, secret=None):
    sk = list(secret) if secret is not None \
        else _sample_vector(rng, SK_BOUND)
    pk_curve = _apply_key(E0, sk, rng, p)
    if pk_curve is None:
        return None
    return {"secret": sk, "public_curve": pk_curve,
            "public_j": _j_invariant(pk_curve, p)}


def probe_sign_traced(keypair, message, rng, p, max_trials=2000):
    """Sign with rejection sampling at (R, A) = (129, 98),
    recording the full trial trace. Returns (sig, trace)
    where trace holds every trial; None if no trial was
    accepted within max_trials."""
    sk = keypair["secret"]
    trace = {"trials": [], "none_commitments": 0}
    for trial in range(1, max_trials + 1):
        r = _sample_vector(rng, R_BOUND)
        commitment = _apply_key(E0, r, rng, p)
        if commitment is None:
            trace["none_commitments"] += 1
            continue
        commitment_j = _j_invariant(commitment, p)
        e = _challenge(commitment_j, message)
        z = [r[i] + e[i] - sk[i] for i in range(len(ELLS))]
        failed = [i for i, v in enumerate(z)
                  if v < -A_BOUND or v > A_BOUND]
        trace["trials"].append(
            {"r": r, "e": e, "failed_positions": failed})
        if not failed:
            sig = {"commitment_curve": commitment,
                   "commitment_j": commitment_j,
                   "challenge": e, "response": z,
                   "trials": trial}
            return sig, trace
    return None, trace


def probe_verify(public_curve, message, sig, p):
    e = _challenge(sig["commitment_j"], message)
    if e != sig["challenge"]:
        return False
    lhs = _apply_key(public_curve, sig["response"],
                     random.Random(0), p)
    if lhs is None:
        return False
    rhs = _apply_key(sig["commitment_curve"], e,
                     random.Random(0), p)
    if rhs is None:
        return False
    return _j_invariant(lhs, p) == _j_invariant(rhs, p)


def _sig_from_json(d):
    """Rebuild a signature dict from its staged JSON form
    (curves stored as lists)."""
    return {"commitment_curve": tuple(d["commitment_curve"]),
            "commitment_j": d["commitment_j"],
            "challenge": list(d["challenge"]),
            "response": list(d["response"]),
            "trials": d["trials"]}


def _pooled_test(readings):
    """Pooled binomial test over readings, each a tuple
    (trials, successes, expected_probability). Returns the
    pooled successes, trials, expected successes, variance,
    z-score, and two-sided p-value (normal approximation
    via math.erfc). The normal approximation is sound here:
    every pooled set has hundreds of trials and expected
    successes well above 30."""
    total_trials = sum(n for n, _k, _p in readings)
    total_success = sum(k for _n, k, _p in readings)
    mu = sum(n * p for n, _k, p in readings)
    var = sum(n * p * (1.0 - p) for n, _k, p in readings)
    sd = math.sqrt(var)
    z = (total_success - mu) / sd if sd > 0 else 0.0
    p_two = math.erfc(abs(z) / math.sqrt(2.0))
    return {
        "trials": total_trials,
        "successes": total_success,
        "expected_successes": round(mu, 2),
        "observed_rate": round(total_success / total_trials, 4)
        if total_trials else 0.0,
        "expected_rate": round(mu / total_trials, 4)
        if total_trials else 0.0,
        "gap_successes": round(total_success - mu, 2),
        "variance": round(var, 2),
        "sd": round(sd, 2),
        "z": round(z, 2),
        "p_two_sided": round(p_two, 4),
    }


def _decompose_trace(trace, label):
    """Rejection decomposition for one staged signing run.
    Per-position rejection counts and rates over rejected
    trials, the mean failed-position count per rejected
    trial, a chi-square of the per-position counts against
    uniform across the 14 positions, and the challenge
    digit histogram over all trials vs uniform over the 39
    values (chi-square pooled over positions). Expected
    values under the null: per-coordinate acceptance is
    (2A + 1) / (2R + 1) = 197/259, so the per-coordinate
    failure probability is 62/259 = 0.23938, the expected
    failed count per rejected trial is
    14 * (62/259) / (1 - 0.02169) = 3.43, the expected per-position
    rejection count is 1/14 of the total failed count, and the
    expected per-position rejection rate is that count divided
    by the number of rejected trials."""
    trials = trace["trials"]
    n_trials = len(trials)
    rejected = [t for t in trials if t["failed_positions"]]
    n_rejected = len(rejected)
    per_position_counts = [0] * CHALLENGE_POSITIONS
    total_failed = 0
    for t in rejected:
        total_failed += len(t["failed_positions"])
        for i in t["failed_positions"]:
            per_position_counts[i] += 1
    per_position_rates = [
        round(c / n_rejected, 4) if n_rejected else 0.0
        for c in per_position_counts]
    expected_per_position = total_failed / CHALLENGE_POSITIONS \
        if total_failed else 0.0
    if total_failed:
        chi2_positions = sum(
            (c - expected_per_position) ** 2 / expected_per_position
            for c in per_position_counts)
    else:
        chi2_positions = 0.0
    digit_counts = [0] * CHALLENGE_BASE
    digit_min = None
    digit_max = None
    for t in trials:
        for v in t["e"]:
            digit_counts[v + 19] += 1
            digit_min = v if digit_min is None else min(digit_min, v)
            digit_max = v if digit_max is None else max(digit_max, v)
    n_digits = n_trials * CHALLENGE_POSITIONS
    expected_digit = n_digits / CHALLENGE_BASE if n_digits else 0.0
    if expected_digit > 0:
        chi2_digits = sum(
            (c - expected_digit) ** 2 / expected_digit
            for c in digit_counts)
    else:
        chi2_digits = 0.0
    per_coord_fail = 1.0 - (2 * A_BOUND + 1) / (2 * R_BOUND + 1)
    expected_failed_per_rejected = round(
        CHALLENGE_POSITIONS * per_coord_fail
        / (1.0 - EXPECTED_ACCEPTANCE), 2)
    return {
        "label": label,
        "trials": n_trials,
        "rejected_trials": n_rejected,
        "none_commitments": trace.get("none_commitments", 0),
        "per_position_rejection_counts": per_position_counts,
        "per_position_rejection_rates": per_position_rates,
        "per_position_rejection_min": min(per_position_rates)
        if per_position_rates else 0.0,
        "per_position_rejection_max": max(per_position_rates)
        if per_position_rates else 0.0,
        "total_failed_positions": total_failed,
        "mean_failed_per_rejected_trial": round(
            total_failed / n_rejected, 2) if n_rejected else 0.0,
        "expected_failed_per_rejected_trial":
            expected_failed_per_rejected,
        "expected_per_position_rate": round(
            (total_failed / n_rejected) / CHALLENGE_POSITIONS, 4)
        if n_rejected else 0.0,
        "chi2_positions_vs_uniform_df13": round(chi2_positions, 2),
        "challenge_digit_counts": digit_counts,
        "challenge_digit_min": digit_min,
        "challenge_digit_max": digit_max,
        "challenge_digit_chi2_vs_uniform": round(chi2_digits, 2),
        "challenge_digit_chi2_df": 38,
    }


def _load_stage(name):
    path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "csidh_seasign_78bit_39alphabet_parameter_asymmetric_a_" + name)
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"staged artifact missing: {path} - run the staged "
            "driver first")
    with open(path) as f:
        return json.load(f)


def _load_class_data():
    path = (Path(__file__).resolve().parent.parent / "round_174"
            / "csidh_prime_78bit_class_number_staged.json")
    if not path.exists():
        raise FileNotFoundError(
            f"class data missing: {path} - Round 174 shipped JSON")
    with open(path) as f:
        return json.load(f)


def _load_round186_39ary_stage3():
    """Load the Round 186 39-ary staged signatures JSON with an
    explicit parent-relative path: the pooled analysis grounds
    the Round 186 reading (45 successes over 493 trials) in
    this shipped artifact, not in a copied number."""
    path = (Path(__file__).resolve().parent.parent / "round_186"
            / "csidh_seasign_78bit_39alphabet_stage3_signatures.json")
    if not path.exists():
        raise FileNotFoundError(
            f"Round 186 39-ary stage-3 missing: {path}")
    with open(path) as f:
        return json.load(f)


def _load_round188_seed1765_stage1():
    """Load the Round 188 seed 1765 staged stage-1 JSON with an
    explicit parent-relative path: the pooled analysis grounds
    the seed 1765 reading (45 successes over 442 trials at
    the 78-bit prime) in this shipped artifact, not in a
    copied number."""
    path = (Path(__file__).resolve().parent.parent / "round_188"
            / "csidh_seasign_78bit_acceptance_probe_seed1765_"
            "stage1_fresh78_seed1765.json")
    if not path.exists():
        raise FileNotFoundError(
            f"Round 188 seed 1765 stage-1 missing: {path}")
    with open(path) as f:
        return json.load(f)


def _load_round189_seed1766_stage1():
    """Load the Round 189 seed 1766 staged stage-1 JSON with an
    explicit parent-relative path: the pooled analysis grounds
    the seed 1766 reading (45 successes over 490 trials at
    the 76-bit prime) in this shipped artifact, not in a
    copied number."""
    path = (Path(__file__).resolve().parent.parent / "round_189"
            / "csidh_seasign_76bit_acceptance_probe_seed1766_"
            "stage1_fresh76_seed1766.json")
    if not path.exists():
        raise FileNotFoundError(
            f"Round 189 seed 1766 stage-1 missing: {path}")
    with open(path) as f:
        return json.load(f)


def _load_round190_seed1907_stage1():
    """Load the Round 190 seed 1907 staged stage-1 JSON with an
    explicit parent-relative path: the pooled analysis grounds
    the seed 1907 reading (45 successes over 414 trials at
    the 78-bit prime, upward-shifted window (139, 118)) in
    this shipped artifact, not in a copied number."""
    path = (Path(__file__).resolve().parent.parent / "round_190"
            / "csidh_seasign_78bit_39alphabet_parameter_probe_seed1907_"
            "stage1_fresh78_seed1907.json")
    if not path.exists():
        raise FileNotFoundError(
            f"Round 190 seed 1907 stage-1 missing: {path}")
    with open(path) as f:
        return json.load(f)


def _load_round191_seed1917_stage1():
    """Load the Round 191 seed 1917 staged stage-1 JSON with an
    explicit parent-relative path: the pooled analysis grounds
    the seed 1917 reading (45 successes over 729 trials at
    the 78-bit prime, downward-shifted window (119, 98)) in
    this shipped artifact, not in a copied number."""
    path = (Path(__file__).resolve().parent.parent / "round_191"
            / "csidh_seasign_78bit_39alphabet_parameter_followup_"
            "stage1_fresh78_seed1917.json")
    if not path.exists():
        raise FileNotFoundError(
            f"Round 191 seed 1917 stage-1 missing: {path}")
    with open(path) as f:
        return json.load(f)


def _load_round192_seed1927_stage1():
    """Load the Round 192 seed 1927 staged stage-1 JSON with an
    explicit parent-relative path: the pooled analysis grounds
    the seed 1927 reading (45 successes over 1518 trials at
    the 78-bit prime, asymmetric window (139, 108)) in
    this shipped artifact, not in a copied number."""
    path = (Path(__file__).resolve().parent.parent / "round_192"
            / "csidh_seasign_78bit_39alphabet_parameter_asymmetric_"
            "stage1_fresh78_seed1927.json")
    if not path.exists():
        raise FileNotFoundError(
            f"Round 192 seed 1927 stage-1 missing: {path}")
    with open(path) as f:
        return json.load(f)


def _load_round192_stage2_analysis():
    """Load the Round 192 staged stage-2 analysis JSON with an
    explicit parent-relative path: the demo cross-checks the
    stored pooled six-reading test against the recomputation
    in this module."""
    path = (Path(__file__).resolve().parent.parent / "round_192"
            / "csidh_seasign_78bit_39alphabet_parameter_asymmetric_"
            "stage2_analysis.json")
    if not path.exists():
        raise FileNotFoundError(
            f"Round 192 stage-2 analysis missing: {path}")
    with open(path) as f:
        return json.load(f)


def csidh_seasign_78bit_39alphabet_parameter_asymmetric_a_demo() -> dict:
    t0 = time.time()
    assert _is_prime(P78), "78-bit prime must be prime"
    assert _is_prime_mr(P78, PRIMALITY_BASES_EXT), \
        "78-bit prime must pass the thirteen-base check"
    assert _is_prime_mr(P78, PRIMALITY_BASES_7), \
        "78-bit prime must pass the seven-base check"
    assert P78 % 4 == 3, "prime must be 3 mod 4"
    assert abs(EXPECTED_ACCEPTANCE - (197 / 259) ** 14) < 1e-12
    assert abs(OLD_EXPECTED_ACCEPTANCE - (217 / 259) ** 14) < 1e-12
    base_j78 = _j_invariant(E0, P78)
    assert base_j78 == 1728, "78-bit base curve j-invariant"
    t_setup = time.time()

    # --- Cross-check the Round 174 shipped class data live.
    cls = _load_class_data()
    assert cls["prime"] == P78
    assert cls["class_number_floor_order"] == 940996953375
    assert cls["class_number_max_order"] == 313665651125
    assert cls["class_number_floor_order"] \
        == 3 * cls["class_number_max_order"], "conductor ratio 3x"
    assert cls["class_group_floor_order"]["structure"].startswith(
        "cyclic")
    assert cls["prime_ideal_orders"]["11"] == 12546626045
    assert min(cls["prime_ideal_orders"].values()) == 12546626045
    assert 313665651125 // 12546626045 == 25
    assert 940996953375 // 12546626045 == 75
    # Round 174 key-exchange constants must survive any
    # rename transform unchanged: both contain the digit
    # run 1782. The Round 174 shared j lives in the class
    # data JSON; the 17-alphabet shared j in its stage-1
    # key-exchange JSON (repo-local).
    assert cls["key_exchange"]["key_exchange_shared_j"] \
        == KEX_SHARED_J_ROUND174
    assert cls["key_exchange"]["key_exchange_shared_j"] \
        == 75178235208152955901493
    kex17_path = (Path(__file__).resolve().parent.parent / "round_175"
                  / "csidh_seasign_78bit_17alphabet_stage1_kex.json")
    with open(kex17_path) as f:
        kex17 = json.load(f)
    assert kex17["key_exchange_shared_j"] \
        == KEX_SHARED_J_17ALPHABET
    assert kex17["key_exchange_shared_j"] \
        == 52390610343570529733709
    t_class = time.time()

    # --- Load the staged artifacts. The heavy work (45 real
    # signatures at ~46 trials each) was done by the
    # restart-safe staged driver; the demo re-checks the
    # staged numbers and runs a small live set below.
    s78 = _load_stage("stage1_fresh78_seed1937.json")
    analysis = _load_stage("stage2_analysis.json")
    # --- Ground the Round 186 39-ary reading in its shipped
    # staged stage-3 JSON, not in a copied number: 45
    # signatures over 493 trials at the 39-ary parameters
    # with the fixed secrets.
    s39 = _load_round186_39ary_stage3()
    assert s39["total_signatures"] == 45
    assert s39["total_trials"] == ROUND186_39ARY_TRIALS
    assert s39["verify_ok"] == 45
    assert abs(s39["acceptance_rate"] - 45 / 493) < 0.001
    assert abs(s39["expected_acceptance_rate"]
               - OLD_EXPECTED_ACCEPTANCE) < 0.001
    assert s39["challenge_digit_min"] == -19
    assert s39["challenge_digit_max"] == 19
    # --- Ground the seed 1765 39-ary reading in its shipped
    # staged stage-1 JSON (Round 188): 45 signatures over
    # 442 trials at the 78-bit prime with the fresh secret
    # seed 1765, acceptance 0.1018.
    s188 = _load_round188_seed1765_stage1()
    assert s188["total_signatures"] == 45
    assert s188["total_trials"] == ROUND1765_39ARY_TRIALS
    assert s188["verify_ok"] == 45
    assert abs(s188["acceptance_rate"] - 45 / 442) < 0.001
    assert abs(s188["expected_acceptance_rate"]
               - OLD_EXPECTED_ACCEPTANCE) < 0.001
    assert s188["secret"] == FRESH_SECRET_1765
    assert s188["prime"] == P78
    # --- Ground the seed 1766 39-ary reading in its shipped
    # staged stage-1 JSON (Round 189): 45 signatures over
    # 490 trials at the 76-bit prime with the fresh secret
    # seed 1766, acceptance 0.0918.
    s189 = _load_round189_seed1766_stage1()
    assert s189["total_signatures"] == 45
    assert s189["total_trials"] == ROUND1766_39ARY_TRIALS
    assert s189["verify_ok"] == 45
    assert abs(s189["acceptance_rate"] - 45 / 490) < 0.001
    assert abs(s189["expected_acceptance_rate"]
               - OLD_EXPECTED_ACCEPTANCE) < 0.001
    assert s189["secret"] == FRESH_SECRET_1766
    assert s189["prime"] == 54311140569212850703379
    # --- Ground the seed 1907 39-ary reading in its shipped
    # staged stage-1 JSON (Round 190): 45 signatures over
    # 414 trials at the 78-bit prime with the fresh secret
    # seed 1907 at the upward-shifted window (139, 118),
    # acceptance 0.1087 vs recomputed expected 0.10186.
    s190 = _load_round190_seed1907_stage1()
    assert s190["total_signatures"] == 45
    assert s190["total_trials"] == ROUND1907_39ARY_TRIALS
    assert s190["verify_ok"] == 45
    assert abs(s190["acceptance_rate"] - 45 / 414) < 0.001
    assert abs(s190["expected_acceptance_rate"]
               - _expected_acceptance(139, 118)) < 0.001
    assert s190["secret"] == FRESH_SECRET_1907
    assert s190["prime"] == P78
    # --- Ground the seed 1917 39-ary reading in its shipped
    # staged stage-1 JSON (Round 191): 45 signatures over
    # 729 trials at the 78-bit prime with the fresh secret
    # seed 1917 at the downward-shifted window (119, 98),
    # acceptance 0.0617 vs recomputed expected 0.06683.
    s191 = _load_round191_seed1917_stage1()
    assert s191["total_signatures"] == 45
    assert s191["total_trials"] == ROUND1917_39ARY_TRIALS
    assert s191["verify_ok"] == 45
    assert abs(s191["acceptance_rate"] - 45 / 729) < 0.001
    assert abs(s191["expected_acceptance_rate"]
               - _expected_acceptance(119, 98)) < 0.001
    assert s191["secret"] == FRESH_SECRET_1917
    assert s191["prime"] == P78
    # --- Ground the seed 1927 39-ary reading in its shipped
    # staged stage-1 JSON (Round 192): 45 signatures over
    # 1518 trials at the 78-bit prime with the fresh secret
    # seed 1927 at the asymmetric window (139, 108),
    # acceptance 0.0296 vs recomputed expected 0.02965.
    s192 = _load_round192_seed1927_stage1()
    assert s192["total_signatures"] == 45
    assert s192["total_trials"] == ROUND1927_39ARY_TRIALS
    assert s192["verify_ok"] == 45
    assert abs(s192["acceptance_rate"] - 45 / 1518) < 0.001
    assert abs(s192["expected_acceptance_rate"]
               - _expected_acceptance(139, 108)) < 0.001
    assert s192["secret"] == FRESH_SECRET_1927
    assert s192["prime"] == P78
    # --- Cross-check the Round 192 stored pooled
    # six-reading test against the recomputation below.
    a192 = _load_round192_stage2_analysis()
    t_load = time.time()

    # --- Fresh secret must be genuinely fresh: different
    # from all three old signing secrets and from the old
    # key exchange secret at this prime.
    assert s78["secret"] == FRESH_SECRET_78
    for old in OLD_SECRETS.values():
        assert s78["secret"] != old
    assert s78["secret"] != OLD_KEX_ALICE_78
    assert s78["secret"] != FRESH_SECRET_1754
    assert s78["secret"] != FRESH_SECRET_1755
    assert s78["secret"] != FRESH_SECRET_1756
    assert s78["secret"] != FRESH_SECRET_1757
    assert s78["secret"] != FRESH_SECRET_1758
    assert s78["secret"] != FRESH_SECRET_1759
    assert s78["secret"] != FRESH_SECRET_1760
    assert s78["secret"] != FRESH_SECRET_1761
    assert s78["secret"] != FRESH_SECRET_1762
    assert s78["secret"] != FRESH_SECRET_1763
    assert s78["secret"] != FRESH_SECRET_1764
    assert s78["secret"] != FRESH_SECRET_1765
    assert s78["secret"] != FRESH_SECRET_1766
    assert s78["secret"] != FRESH_SECRET_1907
    assert s78["secret"] != FRESH_SECRET_1917
    assert s78["secret"] != FRESH_SECRET_1927
    assert FRESH_SECRETS_BY_SEED[1937] == FRESH_SECRET_78
    assert FRESH_SECRETS_BY_SEED[1927] == FRESH_SECRET_1927
    assert FRESH_SECRETS_BY_SEED[1917] == FRESH_SECRET_1917
    assert FRESH_SECRETS_BY_SEED[SEED] == s78["secret"]
    assert s78["prime"] == P78

    # --- Re-derive the staged acceptance rate from its
    # trial count. Every float comparison uses a tolerance,
    # never exact ==: staged values are rounded on disk
    # and re-derived floats can differ by ~1 ULP across
    # Python versions.
    assert s78["total_signatures"] == 45
    assert s78["verify_ok"] == 45
    assert abs(s78["acceptance_rate"]
               - 45 / s78["total_trials"]) < 0.001
    assert abs(s78["expected_acceptance_rate"]
               - EXPECTED_ACCEPTANCE) < 0.001
    assert len(s78["trace"]["trials"]) == s78["total_trials"]
    assert sum(1 for t in s78["trace"]["trials"]
               if not t["failed_positions"]) == 45
    t_recheck = time.time()

    def _reading_round186_39ary():
        return [(n, k, _expected_acceptance(r, a))
                for (_al, r, a, n, k) in ROUND186_READING_78]

    def _reading_seed1765_39ary():
        return [(n, k, _expected_acceptance(r, a))
                for (_al, r, a, n, k) in [SEED1765_39ARY_READING_78]]

    def _reading_seed1766_39ary():
        return [(n, k, _expected_acceptance(r, a))
                for (_al, r, a, n, k) in [SEED1766_39ARY_READING_76]]

    def _readings_round186_plus_1765():
        return (_reading_round186_39ary()
                + _reading_seed1765_39ary())

    def _readings_three_39ary():
        return (_readings_round186_plus_1765()
                + _reading_seed1766_39ary())

    def _reading_seed1907_39ary():
        return [(n, k, _expected_acceptance(r, a))
                for (_al, r, a, n, k) in [ROUND1907_39ARY_READING_78]]

    def _readings_four_39ary():
        return (_readings_three_39ary()
                + _reading_seed1907_39ary())

    def _reading_seed1917_39ary():
        return [(n, k, _expected_acceptance(r, a))
                for (_al, r, a, n, k) in [ROUND1917_39ARY_READING_78]]

    def _readings_five_39ary():
        return (_readings_four_39ary()
                + _reading_seed1917_39ary())

    def _reading_seed1927_39ary():
        return [(n, k, _expected_acceptance(r, a))
                for (_al, r, a, n, k) in [ROUND1927_39ARY_READING_78]]

    def _readings_six_39ary():
        return (_readings_five_39ary()
                + _reading_seed1927_39ary())

    def _readings_seven_39ary():
        rows = _readings_six_39ary()
        rows.append((s78["total_trials"], 45, EXPECTED_ACCEPTANCE))
        return rows

    pooled_39ary_round186 = _pooled_test(
        _reading_round186_39ary())
    pooled_39ary_round186_plus_1765 = _pooled_test(
        _readings_round186_plus_1765())
    pooled_39ary_three_readings = _pooled_test(
        _readings_three_39ary())
    pooled_39ary_four_readings = _pooled_test(
        _readings_four_39ary())
    pooled_39ary_five_readings = _pooled_test(
        _readings_five_39ary())
    pooled_39ary_six_readings = _pooled_test(
        _readings_six_39ary())
    pooled_39ary_seven_readings = _pooled_test(
        _readings_seven_39ary())
    for key, recomputed in (
            ("pooled_39ary_seven_readings",
             pooled_39ary_seven_readings),
            ("pooled_39ary_six_readings",
             pooled_39ary_six_readings),
            ("pooled_39ary_five_readings",
             pooled_39ary_five_readings),
            ("pooled_39ary_four_readings",
             pooled_39ary_four_readings),
            ("pooled_39ary_three_readings",
             pooled_39ary_three_readings),
            ("pooled_39ary_round186_plus_1765",
             pooled_39ary_round186_plus_1765),
            ("pooled_39ary_round186", pooled_39ary_round186)):
        stored = analysis[key]
        assert stored["trials"] == recomputed["trials"]
        assert stored["successes"] == recomputed["successes"]
        assert abs(stored["z"] - recomputed["z"]) < 0.05
        assert abs(stored["expected_successes"]
                   - recomputed["expected_successes"]) < 0.5
    # The Round 192 stored pooled six-reading test must
    # match this module's recomputation of the same six
    # readings (old three plus Rounds 190, 191, and 192).
    assert a192["pooled_39ary_six_readings"]["trials"] \
        == pooled_39ary_six_readings["trials"]
    assert a192["pooled_39ary_six_readings"]["successes"] \
        == pooled_39ary_six_readings["successes"]
    assert abs(a192["pooled_39ary_six_readings"]["z"]
               - pooled_39ary_six_readings["z"]) < 0.05

    # --- Re-derive the rejection decomposition from the
    # staged trace and compare with the staged analysis.
    # The digit range is the corrected-offset check: min
    # -19, max 19, and digits -19 and 19 must both appear.
    dec78 = _decompose_trace(s78["trace"], "fresh78_seed1937")
    assert dec78["challenge_digit_min"] == -19
    assert dec78["challenge_digit_max"] == 19
    assert dec78["challenge_digit_counts"][0] > 0, \
        "digit -19 must appear in the staged challenges"
    assert dec78["challenge_digit_counts"][38] > 0, \
        "digit 19 must appear in the staged challenges"
    stored = analysis["decomposition_78"]
    assert stored["per_position_rejection_counts"] \
        == dec78["per_position_rejection_counts"]
    assert stored["challenge_digit_counts"] \
        == dec78["challenge_digit_counts"]
    assert abs(stored["chi2_positions_vs_uniform_df13"]
               - dec78["chi2_positions_vs_uniform_df13"]) < 0.5
    assert abs(stored["challenge_digit_chi2_vs_uniform"]
               - dec78["challenge_digit_chi2_vs_uniform"]) < 0.5
    t_decomp = time.time()

    # --- Live set: re-verify one staged signature (fresh
    # group action, staged curve only as input), and one
    # live tamper check (wrong message on the first staged
    # signature must reject).
    entry = s78["signatures"][0]
    sig = _sig_from_json(entry)
    pk_curve = tuple(s78["public_curve"])
    message = s78["messages"][0]
    ok = probe_verify(pk_curve, message, sig, P78)
    assert ok, "staged signature 0 must verify live"
    tamper_message = probe_verify(
        pk_curve, message + " (forged)", sig, P78)
    assert not tamper_message, "forged message must be rejected"
    t_live = time.time()

    verdict = analysis["verdict"]
    assert verdict in (
        "parameter shift removes the excess, points at the A = 108 bound",
        "excess persists after the parameter shift, points at R = 129, the prime, or a parameter-invariant mechanism",
        "inconclusive"), verdict
    return {
        "scheme": (
            "SeaSign acceptance probe at the 78-bit prime "
            "(Round 193): parameter-shift 39-ary signing "
            "at (R, A) = (129, 98), rejection decomposition, "
            "pooled significance"),
        "prime_78": P78,
        "prime_bits_78": P78.bit_length(),
        "primality_bases": list(PRIMALITY_BASES),
        "primality_bases_extended": list(PRIMALITY_BASES_EXT),
        "primality_bases_seven": list(PRIMALITY_BASES_7),
        "primality_note": (
            "twelve prime bases 2..37 are deterministic below "
            "318665857834031151167461 (Sorenson-Webster); "
            "the prime is inside that bound, cross-checked "
            "with the thirteen bases 2..41 and with the seven "
            "bases 2, 3, 5, 7, 11, 13, 17"),
        "class_data": {
            "acting_group_order_floor": 940996953375,
            "class_number_max_order": 313665651125,
            "conductor_ratio": 3,
            "smallest_ideal_order_l11": 12546626045,
            "h_max_over_l11": 25,
            "h_floor_over_l11": 75,
            "source": "Round 174 shipped JSON, cross-checked live",
        },
        "expected_acceptance_rate": round(EXPECTED_ACCEPTANCE, 4),
        "expected_acceptance_formula": "(197/259)^14",
        "expected_acceptance_formula_old": "(217/259)^14",
        "expected_acceptance_rate_old": round(OLD_EXPECTED_ACCEPTANCE, 4),
        "expected_acceptance_recomputed_old": OLD_EXPECTED_ACCEPTANCE,
        "r_bound_new": R_BOUND,
        "a_bound_new": A_BOUND,
        "r_bound_old": 129,
        "a_bound_old": 108,
        "expected_acceptance_recomputed": EXPECTED_ACCEPTANCE,
        "fresh_secret_78": FRESH_SECRET_78,
        "fresh_seed_78": FRESH_SEED_78,
        "fresh78_total_trials": s78["total_trials"],
        "fresh78_acceptance_rate": s78["acceptance_rate"],
        "fresh78_mean_sign_seconds": s78["mean_sign_seconds"],
        "fresh78_max_sign_seconds": s78["max_sign_seconds"],
        "fresh78_verify_ok": s78["verify_ok"],
        "fresh78_none_commitments": s78["trace"]["none_commitments"],
        "fresh78_staged_seconds": s78["elapsed_seconds"],
        "fresh78_digit_min": dec78["challenge_digit_min"],
        "fresh78_digit_max": dec78["challenge_digit_max"],
        "fresh78_digit_minus19_count":
            dec78["challenge_digit_counts"][0],
        "fresh78_digit_plus19_count":
            dec78["challenge_digit_counts"][38],
        "round186_39ary_total_trials": ROUND186_39ARY_TRIALS,
        "round186_39ary_acceptance_rate":
            round(45 / ROUND186_39ARY_TRIALS, 4),
        "round186_39ary_stage3_acceptance_rate":
            s39["acceptance_rate"],
        "round186_39ary_single_z": round(
            (45 - ROUND186_39ARY_TRIALS * OLD_EXPECTED_ACCEPTANCE)
            / math.sqrt(ROUND186_39ARY_TRIALS
                        * OLD_EXPECTED_ACCEPTANCE
                        * (1.0 - OLD_EXPECTED_ACCEPTANCE)), 2),
        "seed1765_39ary_total_trials": ROUND1765_39ARY_TRIALS,
        "seed1765_39ary_acceptance_rate":
            round(45 / ROUND1765_39ARY_TRIALS, 4),
        "seed1765_39ary_stage1_acceptance_rate":
            s188["acceptance_rate"],
        "seed1765_39ary_single_z": round(
            (45 - ROUND1765_39ARY_TRIALS * OLD_EXPECTED_ACCEPTANCE)
            / math.sqrt(ROUND1765_39ARY_TRIALS
                        * OLD_EXPECTED_ACCEPTANCE
                        * (1.0 - OLD_EXPECTED_ACCEPTANCE)), 2),
        "seed1766_39ary_total_trials": ROUND1766_39ARY_TRIALS,
        "seed1766_39ary_acceptance_rate":
            round(45 / ROUND1766_39ARY_TRIALS, 4),
        "seed1766_39ary_stage1_acceptance_rate":
            s189["acceptance_rate"],
        "seed1766_39ary_single_z": round(
            (45 - ROUND1766_39ARY_TRIALS * OLD_EXPECTED_ACCEPTANCE)
            / math.sqrt(ROUND1766_39ARY_TRIALS
                        * OLD_EXPECTED_ACCEPTANCE
                        * (1.0 - OLD_EXPECTED_ACCEPTANCE)), 2),
        "round1907_39ary_total_trials": ROUND1907_39ARY_TRIALS,
        "round1907_39ary_acceptance_rate":
            round(45 / ROUND1907_39ARY_TRIALS, 4),
        "round1907_39ary_stage1_acceptance_rate":
            s190["acceptance_rate"],
        "round1907_39ary_single_z": round(
            (45 - ROUND1907_39ARY_TRIALS
             * _expected_acceptance(139, 118))
            / math.sqrt(ROUND1907_39ARY_TRIALS
                        * _expected_acceptance(139, 118)
                        * (1.0 - _expected_acceptance(139, 118))), 2),
        "round1907_observed_over_expected_ratio": round(
            (45 / ROUND1907_39ARY_TRIALS)
            / _expected_acceptance(139, 118), 3),
        "expected_acceptance_formula_up": "(237/279)^14",
        "expected_acceptance_rate_up": round(
            _expected_acceptance(139, 118), 4),
        "r_bound_up": 139,
        "a_bound_up": 118,
        "round1917_39ary_total_trials": ROUND1917_39ARY_TRIALS,
        "round1917_39ary_acceptance_rate":
            round(45 / ROUND1917_39ARY_TRIALS, 4),
        "round1917_39ary_stage1_acceptance_rate":
            s191["acceptance_rate"],
        "round1917_39ary_single_z": round(
            (45 - ROUND1917_39ARY_TRIALS
             * _expected_acceptance(119, 98))
            / math.sqrt(ROUND1917_39ARY_TRIALS
                        * _expected_acceptance(119, 98)
                        * (1.0 - _expected_acceptance(119, 98))), 2),
        "round1917_observed_over_expected_ratio": round(
            (45 / ROUND1917_39ARY_TRIALS)
            / _expected_acceptance(119, 98), 3),
        "expected_acceptance_formula_down": "(197/239)^14",
        "expected_acceptance_rate_down": round(
            _expected_acceptance(119, 98), 4),
        "r_bound_down": 119,
        "a_bound_down": 98,
        "round1927_39ary_total_trials": ROUND1927_39ARY_TRIALS,
        "round1927_39ary_acceptance_rate":
            round(45 / ROUND1927_39ARY_TRIALS, 4),
        "round1927_39ary_stage1_acceptance_rate":
            s192["acceptance_rate"],
        "round1927_39ary_single_z": round(
            (45 - ROUND1927_39ARY_TRIALS
             * _expected_acceptance(139, 108))
            / math.sqrt(ROUND1927_39ARY_TRIALS
                        * _expected_acceptance(139, 108)
                        * (1.0 - _expected_acceptance(139, 108))), 2),
        "round1927_observed_over_expected_ratio": round(
            (45 / ROUND1927_39ARY_TRIALS)
            / _expected_acceptance(139, 108), 3),
        "expected_acceptance_formula_asym_r": "(217/279)^14",
        "expected_acceptance_rate_asym_r": round(
            _expected_acceptance(139, 108), 4),
        "r_bound_asym_r": 139,
        "a_bound_asym_r": 108,
        "new1937_single_z": round(
            (45 - s78["total_trials"] * EXPECTED_ACCEPTANCE)
            / math.sqrt(s78["total_trials"]
                        * EXPECTED_ACCEPTANCE
                        * (1.0 - EXPECTED_ACCEPTANCE)), 2),
        "new1937_observed_over_expected_ratio": round(
            (45 / s78["total_trials"]) / EXPECTED_ACCEPTANCE, 3),
        "old_pooled_observed_over_expected_ratio": round(
            (pooled_39ary_three_readings["successes"]
             / pooled_39ary_three_readings["trials"])
            / OLD_EXPECTED_ACCEPTANCE, 3),
        "seed1754_19ary_acceptance_rate":
            round(45 / SEED1754_19ARY_TRIALS, 4),
        "seed1755_19ary_acceptance_rate":
            round(45 / SEED1755_19ARY_TRIALS, 4),
        "pooled_39ary_round186": pooled_39ary_round186,
        "pooled_39ary_round186_plus_1765":
            pooled_39ary_round186_plus_1765,
        "pooled_39ary_three_readings": pooled_39ary_three_readings,
        "pooled_39ary_four_readings": pooled_39ary_four_readings,
        "pooled_39ary_five_readings": pooled_39ary_five_readings,
        "pooled_39ary_six_readings": pooled_39ary_six_readings,
        "pooled_39ary_seven_readings": pooled_39ary_seven_readings,
        "decomposition_78": dec78,
        "live_signatures_reverified": [
            {"stage": "fresh78_seed1937", "verified": ok}],
        "live_tamper_message_rejected": not tamper_message,
        "verdict": verdict,
        "verdict_evidence": analysis["verdict_evidence"],
        "next_test_if_inconclusive": analysis["next_test"],
        "setup_seconds": round(t_setup - t0, 3),
        "class_check_seconds": round(t_class - t_setup, 3),
        "load_staged_seconds": round(t_load - t_class, 3),
        "recheck_staged_seconds": round(t_recheck - t_load, 3),
        "decomposition_seconds": round(t_decomp - t_recheck, 3),
        "live_seconds": round(t_live - t_decomp, 3),
        "total_seconds": round(time.time() - t0, 1),
        "staged_artifacts": [
            os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "csidh_seasign_78bit_39alphabet_parameter_asymmetric_a_" + n)
            for n in ("stage1_fresh78_seed1937.json",
                      "stage2_analysis.json")],
        "remaining_toy_simplifications": (
            "challenge space only 39^14 (~74.0 bits), still "
            "toy next to production SeaSign; one fresh secret "
            "cannot prove a key effect absent in general, it "
            "only shows whether this fresh key reads above "
            "expected or normal; class numbers and ideal orders "
            "are not re-derived here"),
    }


def demo() -> dict:
    """Short alias for the staged demo: loads the shipped
    staged JSONs, re-derives the acceptance rate, pooled
    tests and rejection decomposition, verifies the
    corrected challenge-digit range, and runs a small live
    set (re-verification of one staged signature, one live
    tamper check)."""
    return csidh_seasign_78bit_39alphabet_parameter_asymmetric_a_demo()


if __name__ == "__main__":
    # Running the file directly (python3 <module>.py) needs
    # the repo root on sys.path for the package import.
    _repo_root = os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.dirname(os.path.abspath(__file__)))))
    assert _repo_root == _REPO_ROOT, \
        "recomputed repo root must match the top-level bootstrap"
    if _repo_root not in sys.path:
        sys.path.insert(0, _repo_root)
    _result = demo()
    print("SeaSign 78-bit parameter probe, shifted (R, A) "
          "(Round 193):")
    print(f"  expected acceptance: "
          f"{_result['expected_acceptance_rate']}")
    print(f"  fresh 78-bit seed 1937 at (129, 98): "
          f"{_result['fresh78_acceptance_rate']} "
          f"over {_result['fresh78_total_trials']} trials")
    print(f"  digit range: {_result['fresh78_digit_min']}.."
          f"{_result['fresh78_digit_max']}, "
          f"-19 count {_result['fresh78_digit_minus19_count']}, "
          f"19 count {_result['fresh78_digit_plus19_count']}")
    print(f"  round 186 39-ary fixed secret: "
          f"{_result['round186_39ary_acceptance_rate']} "
          f"over {_result['round186_39ary_total_trials']} trials, "
          f"z={_result['round186_39ary_single_z']}")
    print(f"  pooled 39-ary round186+1765: "
          f"z={_result['pooled_39ary_round186_plus_1765']['z']}, "
          f"p={_result['pooled_39ary_round186_plus_1765']['p_two_sided']}")
    print(f"  pooled 39-ary three readings (old params): "
          f"z={_result['pooled_39ary_three_readings']['z']}, "
          f"p={_result['pooled_39ary_three_readings']['p_two_sided']}")
    print(f"  pooled 39-ary four readings (heterogeneous): "
          f"z={_result['pooled_39ary_four_readings']['z']}, "
          f"p={_result['pooled_39ary_four_readings']['p_two_sided']}")
    print(f"  pooled 39-ary five readings (heterogeneous): "
          f"z={_result['pooled_39ary_five_readings']['z']}, "
          f"p={_result['pooled_39ary_five_readings']['p_two_sided']}")
    print(f"  pooled 39-ary six readings (heterogeneous): "
          f"z={_result['pooled_39ary_six_readings']['z']}, "
          f"p={_result['pooled_39ary_six_readings']['p_two_sided']}")
    print(f"  pooled 39-ary seven readings (heterogeneous): "
          f"z={_result['pooled_39ary_seven_readings']['z']}, "
          f"p={_result['pooled_39ary_seven_readings']['p_two_sided']}")
    print(f"  new 1937 single z: {_result['new1937_single_z']}, "
          f"ratio: {_result['new1937_observed_over_expected_ratio']}")
    print(f"  pooled 39-ary round186 only: "
          f"z={_result['pooled_39ary_round186']['z']}, "
          f"p={_result['pooled_39ary_round186']['p_two_sided']}")
    print(f"  verdict: {_result['verdict']}")
    print(f"  live reverify: "
          f"{_result['live_signatures_reverified']}, tamper "
          f"rejected: {_result['live_tamper_message_rejected']}")
    print(f"  total seconds: {_result['total_seconds']}")
