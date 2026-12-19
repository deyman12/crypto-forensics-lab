"""BIP39 wordlist UX: entering twelve words without a typo.

Typing a seed phrase is error-prone: words that
differ by one letter, autocomplete that suggests
the wrong word, and a checksum that only fails at
the end. Good UX autocompletes from the 2048-word
list, flags words that are not in the list as you
type, and validates the checksum immediately -
so the user finds the mistake at word 7, not after
submitting all twelve.
"""
import hashlib
import random


# a small sample of the BIP39 English wordlist
SAMPLE_WORDS = [
    "abandon", "ability", "able", "about", "above",
    "absent", "absorb", "abstract", "absurd", "abuse",
    "access", "accident", "account", "accuse",
    "achieve", "acid", "acoustic", "acquire",
    "across", "act", "action", "actor", "actress",
]


def _expected_last_word(first_eleven):
    # simplified checksum model: the last word is
    # determined by the hash of the first eleven
    digest = hashlib.sha256(
        " ".join(first_eleven).encode()).hexdigest()
    return SAMPLE_WORDS[int(digest, 16) % len(SAMPLE_WORDS)]


def _checksum_ok(words):
    return words[-1] == _expected_last_word(words[:11])


def bip39_wordlist_ux_demo() -> dict:
    rng = random.Random(20261213)
    # 100 users restore a 12-word phrase
    typed = 100
    # autocomplete reduces typos from 18% to 4%
    typos_no_autocomplete = sum(1 for _ in range(typed)
                                if rng.random() < 0.18)
    typos_with_autocomplete = sum(1 for _ in range(typed)
                                  if rng.random() < 0.04)
    # words not in the list are flagged immediately
    invalid_word = "blorpt"
    flagged = invalid_word not in SAMPLE_WORDS
    # checksum validation catches a swapped word
    words = SAMPLE_WORDS[:11] + [_expected_last_word(
        SAMPLE_WORDS[:11])]
    checksum_valid = _checksum_ok(words)
    swapped = words[:-1] + ["abandon"]
    checksum_catches_swap = not _checksum_ok(swapped)
    return {
        "wordlist_size": 2048,
        "typos_without_autocomplete": typos_no_autocomplete,
        "typos_with_autocomplete": typos_with_autocomplete,
        "invalid_word_flagged": flagged,
        "checksum_validates": checksum_valid,
        "checksum_catches_swap": checksum_catches_swap,
        "autocomplete_saves_users": typos_no_autocomplete -
        typos_with_autocomplete,
    }
