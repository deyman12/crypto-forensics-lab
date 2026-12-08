"""Shared foundation for the Crypto Forensics Lab platforms.

The experiments began as standalone scripts. The flagship
platforms share this package instead of duplicating curve math,
BIP39/BIP32 code, generator families, statistics, benchmarking,
synthetic populations, and evidence manifests.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
