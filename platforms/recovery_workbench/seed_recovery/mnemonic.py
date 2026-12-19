"""Missing-word recovery for the operator's own lab mnemonic."""
from labcore.bip import WORDS, first_bip44_address, mnemonic_valid


def checksum_survivors(words, missing_index: int) -> list:
    survivors = []
    for cand in WORDS:
        trial = list(words)
        trial[missing_index] = cand
        if mnemonic_valid(trial):
            survivors.append(cand)
    return survivors


def recover_missing_word(words, missing_index: int, target_address: str):
    """Return (word, derivations_tried) or (None, tried)."""
    tried = 0
    for cand in checksum_survivors(words, missing_index):
        tried += 1
        trial = list(words)
        trial[missing_index] = cand
        if first_bip44_address(trial) == target_address:
            return cand, tried
    return None, tried
