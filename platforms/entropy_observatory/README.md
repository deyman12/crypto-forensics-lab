# Flagship 2, Weak Entropy Observatory

Run: `python3 -m platforms.entropy_observatory.run` or
`python3 main.py run F2`.

Modules:

- `families/families.py`, budgeted candidate spaces per generator family
- `families/population.py`, configurable synthetic populations with
  planted weak slices and ground-truth labels
- `discovery/discovery.py`, hypothesis testing against victim pubkeys;
  candidate conversion uses labcore.fastpub (Round 15)
  with candidate accounting (Experiment 15's loop, generalized)
- `discovery/decoys.py`, mixed-family victim sets: single-hit
  discovery misattributes, confirmed discovery
  attributes per family with an unexplained count
- `discovery/mutate4.py`, mutation for MWC multiplier pairs: a
  variant-pair victim identified after 1,501 candidates;
  documents the dead-second-limb trap for small seeds
- `families/calendar_prior.py`, search orderings: calendar eras
  by deployment plausibility, human secrets by Zipf
  frequency; ordering is free budget
- `families/mtclone.py`. MT19937 state cloning by untempering:
  624 outputs determine the state, the continuation is
  predicted exactly (the Milk Sad family, demonstrated)
- `discovery/mutate3.py`, mutation for salted counter-hash: salt
  dictionary in both concatenation orders finds victims
  invisible to unsalted plans
- `discovery/mutate2.py`, mutation for the affine-hash family:
  small human-chosen coefficient pairs (31,17), (33,7), ...
- `discovery/mutate.py`, learned templates: LCG constant mutation
  through the historically deployed table (glibc, MSVC,
  Borland, ...) finds victims no fixed template lists
- `discovery/hybrid.py`, phase-2 discovery: when every registered
  family fails, DSL template specs are compiled and tested
- `discovery/sequential.py`, iterative-deepening discovery: persistent
  iterators, posterior re-ranking after failed rounds
- `discovery/adaptive.py`, posterior-sized discovery plans; finds
  victims the fixed plan's budgets cannot reach
- `discovery/distributed.py`, simulated distributed discovery across
  families, with wall-step vs. total-candidate accounting
- `families/batch.py`, batch-inversion census, with its measured
  negative result documented
- `discovery/bayes.py`, naive-Bayes hypothesis ranking with stated
  priors and likelihoods, comparable across cases
- `families/dsl.py`, generator families defined as data and compiled;
  new classes need no new code
- `discovery/prioritize.py`, evidence-based hypothesis ranking with
  transparent, named scoring rules
- `discovery/trials.py`, randomized-flaw trials: the planted family is
  chosen by a seeded RNG, plus a false-discovery control on a
  strong victim (never matched)
- `run.py`, family registry, population census, and a discovery
  run that finds an LCG32 victim after the earlier families fail

Unifies Experiments 01, 03, 06, 10, and 15. Generator families
live in `labcore/rng.py`.

Round 33: `families/java_random.py` adds the java.util.Random family - a 48-bit LCG whose full state falls to two observed nextInt() outputs (65,536 candidates for the 16 hidden bits); the demo clones the generator and predicts a victim's key exactly, verified against Java's canonical seed-42 output.

Round 36: `families/generators2.py` clones SplitMix64 and xorshift64* from single outputs, replays PCG32 seeds, and models the Profanity 32-bit-seed failure with a measured replay rate.
