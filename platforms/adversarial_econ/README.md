# Flagship 5, Adversarial Economics Simulator

Run: `python3 -m platforms.adversarial_econ.run` or
`python3 main.py run F5`.

Modules:

- `disclosure_race/tournament.py`. Experiment 14b's strategy tournament with
  configurable population size and budgets
- `disclosure_race/scenarios.py`. Experiment 16's disclosure-race scenarios
  with averaged run summaries
- `disclosure_race/overlap.py`, overlapping disclosures with owner
  fatigue: costs ~1.2 saved points at low sweeper
  capacity, nothing at high capacity
- `disclosure_race/triage.py`, value-based sweeper triage: saved count
  barely moves (20.0% vs 19.3%) while saved value
  collapses (19.9% -> 8.7%)
- `disclosure_race/adaptive.py`, adaptive adversaries: sweeper capacity
  tripling plus owner panic still nets fewer saved
  (27.9% vs 32.6%) - attackers adapt faster
- `disclosure_race/incident.py`, stylized calibration to the documented
  hardware-wallet incident: ~86% swept despite a day-2
  fix requires a ~70% dormant share; capacity weakly
  identified, dormant share is not
- `disclosure_race/cliff.py`, the intervention timing curve at 50%
  coverage: passive saved 40.4% (day 90) -> 28.4% (100) ->
  8.4% (110) -> 2.7% (120+); the cliff edge is days 100-120
- `disclosure_race/passive.py`, custodian-escalation intervention for the
  passive segment: coverage helps on day 90 (2.7% -> 40.4%
  passive saved at 50%), nothing on day 150 - timing
  dominates coverage
- `disclosure_race/segments.py`, segmented disclosure: targeted outreach
  lifts saved share (32.6% -> 55.6%) in reachable segments;
  passive holders barely move either way
- `disclosure_race/competition.py`, competing sweeper groups: saved share
  tracks total early capacity, not the number of rivals
- `disclosure_race/hub_defense.py`, hub-first intervention: migrating the
  top 1% of owners at patch day lifts the saved share
- `disclosure_race/topology.py`, scale-free vs. random owner networks at
  equal average degree; hubs help modestly
- `disclosure_race/network.py`, owner-network variant: word-of-mouth
  notifications pull migration days forward; saved share
  roughly triples at the reference parameters
- `disclosure_race/bootstrap.py`. Monte Carlo 95% intervals for the headline
  saved shares (scenario A and the agent model)
- `disclosure_race/recheck.py`, reproducibility audit: reruns this platform's
  published headline numbers and reports drift vs. tolerance
- `disclosure_race/calibrate.py`, grid-search calibration of the agent model
  against the aggregate scenario-A outcome, with an
  identifiability note
- `disclosure_race/agents.py`, agent-based disclosure race (individual owner
  delays, finite sweeper capacity) cross-checking the aggregate
  model of Experiment 16
- `disclosure_race/sweep.py`, sensitivity sweep: saved share across dormant
  owner fraction x patch delay
- `run.py`, a mini tournament plus the four disclosure
  scenarios on one page

Unifies Experiments 08, 14, and 16.

Round 36: `disclosure_race/puzzle_econ.py` prices Puzzle 71 scanning from a December 2026 snapshot - expected cost, EV per range, and break-even BTC price.
