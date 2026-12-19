"""Keyspace pricing model, re-exported from Experiment 00."""
import sys

from labcore import ROOT

sys.path.insert(0, str(ROOT / "tools"))
from keyspace_calculator import (  # noqa: E402,F401
    fmt_years,
    hit_probability,
    years_to_exhaust,
)
