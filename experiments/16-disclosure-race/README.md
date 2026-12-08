# Experiment 16 — The disclosure race

Run:

```bash
python3 disclosure_race.py
```

Experiment 15 ended when a weakness class got a name. This one
asks what happens next, when the disclosure is read by three
audiences at once: the vendor (must ship a fix), the owners
(must migrate — and 40% of them, in this model, are dormant and
never act), and the sweepers (for whom the disclosure is a
free, complete vulnerability report).

A population-level competing-risks Monte Carlo over 365 days
from private discovery, 10,000 vulnerable wallets, 12 runs per
scenario. Measured results:

- **A — coordinated disclosure, patch on day 90:** 60.3%
  swept, 39.7% saved. Even perfect coordination saves only the
  reachable owners; the dormant share is swept in full.
- **B — disclosure first, patch 30 days late:** 84.0% swept,
  16.0% saved. The most expensive failure in the table:
  announcing before owners can act roughly doubles the loss.
- **C — leak at day 60, disclosure at day 90:** 64.9% swept,
  35.1% saved. The race started before the owners heard the gun.
- **D — no disclosure, quiet rediscovery at day 180:** 52.5%
  swept in 185 days of silent work, 0% saved, 47.5% still
  exposed at the horizon — the Randstorm pattern, where quiet
  exploitation ran for years before the 2023 disclosure.

Parameters are illustrative but shaped by the cases in the
research report (Coldcard, Milk Sad, Puzzle #66). The model's
conclusion is structural, not parametric: in a named weakness
class, time only helps whoever can act — and dormant owners,
by definition, cannot.
