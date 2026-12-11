"""Bridge trust models: where the security actually sits.

Multisig bridges trust a small committee - most
bridge hacks compromised validator keys. Light-client
bridges verify the source chain's consensus on the
destination, trusting only the source validators.
Optimistic bridges trust that one honest watcher
disputes within the window. Cost of corruption
differs by orders of magnitude.
"""


def corruption_cost(model: str, tvl: float) -> float:
    if model == "multisig_5_of_9":
        return 5 * 1_000_000  # bribe/compromise 5 keys
    if model == "light_client":
        return tvl * 2  # stake-weighted consensus attack
    if model == "optimistic":
        return 10_000_000  # must suppress all watchers
    raise ValueError(model)


def bridge_demo() -> dict:
    tvl = 500_000_000
    costs = {m: corruption_cost(m, tvl) for m in
             ["multisig_5_of_9", "light_client",
              "optimistic"]}
    return {
        "tvl": tvl,
        "multisig_cost": costs["multisig_5_of_9"],
        "light_client_cost": costs["light_client"],
        "optimistic_cost": costs["optimistic"],
        "multisig_cheapest_to_corrupt":
            costs["multisig_5_of_9"]
            == min(costs.values()),
        "security_ratio_light_vs_multisig": round(
            costs["light_client"]
            / costs["multisig_5_of_9"]),
    }
