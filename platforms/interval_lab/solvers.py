"""Interval solvers, re-exported from Experiment 04."""
import sys

from labcore import ROOT

sys.path.insert(0, str(ROOT / "experiments" / "04-interval-ecdlp"))
from interval_solver import (  # noqa: E402,F401
    bsgs_interval,
    kangaroo_interval,
    make_lab_puzzle,
)
