"""Coin control: choosing which UTXOs fund a payment.

Which coins a wallet spends decides what an
observer learns: spending a KYC-tagged coin with a
donation links them. Coin control lets the user
pick the inputs, and the wallet's strategies trade
fees against privacy: smallest-first fragments
change, largest-first consolidates, and
privacy-aware selection avoids mixing labeled
coins in one transaction.
"""
import random


def _select(utxos, target, strategy):
    ordered = list(utxos)
    if strategy == "smallest_first":
        ordered.sort(key=lambda u: u["value"])
    elif strategy == "largest_first":
        ordered.sort(key=lambda u: -u["value"])
    elif strategy == "fifo":
        ordered.sort(key=lambda u: u["age"])
    elif strategy == "privacy_aware":
        ordered.sort(key=lambda u: (u["label"] != "clean",
                                    u["value"]))
    chosen = []
    total = 0
    for utxo in ordered:
        chosen.append(utxo)
        total += utxo["value"]
        if total >= target:
            break
    return chosen, total


def coin_control_demo() -> dict:
    rng = random.Random(20261213)
    utxos = [
        {"value": rng.randint(1, 100), "age": i,
         "label": rng.choice(["clean", "clean", "kyc"])}
        for i in range(20)]
    target = 120
    results = {}
    for strategy in ("smallest_first", "largest_first",
                     "fifo", "privacy_aware"):
        chosen, total = _select(utxos, target, strategy)
        mixed_labels = len({u["label"] for u in chosen}) > 1
        results[strategy] = {
            "inputs": len(chosen),
            "total": total,
            "change": total - target,
            "mixed_labels": mixed_labels,
        }
    privacy = results["privacy_aware"]
    return {
        "target": target,
        "utxos": len(utxos),
        "smallest_first_inputs": results["smallest_first"]["inputs"],
        "largest_first_inputs": results["largest_first"]["inputs"],
        "privacy_aware_inputs": privacy["inputs"],
        "privacy_aware_mixed_labels": privacy["mixed_labels"],
        "privacy_aware_change": privacy["change"],
    }
