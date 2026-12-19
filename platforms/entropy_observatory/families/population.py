"""Configurable synthetic populations for the observatory."""
from labcore.crypto import address_of
from labcore.populations import strong_population
from labcore.rng import FAMILIES


def build_population(n_strong=200, weak_slices=None):
    """weak_slices: {family_name: [parameters]} planted in the
    population with ground-truth labels."""
    pop = strong_population(n_strong, prefix="obs")
    for family, params in (weak_slices or {}).items():
        gen = FAMILIES[family]["generate"]
        for param in params:
            pop[address_of(gen(param))] = family
    return pop
