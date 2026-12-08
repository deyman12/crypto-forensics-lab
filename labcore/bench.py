"""Timing helpers that record what a run actually cost."""
import platform
import sys
import time


def timed(fn, *args, **kwargs):
    """Run fn and return (result, elapsed_seconds)."""
    started = time.perf_counter()
    result = fn(*args, **kwargs)
    return result, time.perf_counter() - started


def environment():
    return {
        "python": platform.python_version(),
        "implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "executable": sys.executable,
    }
