"""Covenant vault design: trigger, delay, recovery.

A vault coin can only move to a trigger output; from
there, after a relative timelock, to the withdrawal
address - or at any time during the delay, a recovery
key sweeps it to cold storage. A thief who steals the
hot key starts a public countdown the owner can beat;
the recovery key itself never needs to be online.
State machine model with attacker/owner race timing.
"""


class Vault:
    def __init__(self, amount_sat: int, delay_blocks: int):
        self.amount = amount_sat
        self.delay = delay_blocks
        self.state = "deposited"
        self.trigger_height = None

    def trigger(self, height: int) -> bool:
        if self.state != "deposited":
            return False
        self.state = "triggered"
        self.trigger_height = height
        return True

    def withdraw(self, height: int) -> bool:
        if self.state != "triggered":
            return False
        if height < self.trigger_height + self.delay:
            return False
        self.state = "withdrawn"
        return True

    def recover(self, height: int) -> bool:
        if self.state not in ("deposited", "triggered"):
            return False
        self.state = "recovered"
        return True


def race_outcome(delay_blocks: int,
                 owner_response_blocks: int) -> str:
    """Attacker triggers at height 0; owner notices and
    broadcasts recovery after owner_response_blocks.
    Recovery wins if it confirms before the delay
    expires (1 block confirmation assumed)."""
    if owner_response_blocks + 1 <= delay_blocks:
        return "owner recovers"
    return "attacker withdraws"


def vault_demo() -> dict:
    vault = Vault(100_000_000, delay_blocks=144)
    vault.trigger(height=900_000)
    early = vault.withdraw(height=900_100)
    recovered = vault.recover(height=900_101)
    late_vault = Vault(100_000_000, delay_blocks=144)
    late_vault.trigger(height=900_000)
    withdrawn = late_vault.withdraw(height=900_144)
    return {
        "early_withdrawal_blocked": not early,
        "recovery_during_delay_works": recovered,
        "withdrawal_after_delay_works": withdrawn,
        "race_owner_responds_1_day":
            race_outcome(144, 144),
        "race_owner_responds_12_hours":
            race_outcome(144, 72),
    }
