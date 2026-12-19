"""Smart contract wallets v2: modules, plugins, and upgradeability.

Version 2 deepens account abstraction (Round 119):
the wallet is a contract with pluggable modules -
a session-key module, a spending-limit module, a
recovery module - each installable and removable
without redeploying the wallet. Upgradeability is
the risk: a malicious upgrade can drain the wallet,
so upgrades need a timelock and guardian approval.
Batching stays the headline win: five calls in one
transaction.
"""
import hashlib


class SmartWalletV2:
    def __init__(self, owner):
        self.owner = owner
        self.modules = set()
        self.upgrade_pending = None
        self.upgrade_eta = 0

    def install_module(self, module):
        self.modules.add(module)
        return True

    def remove_module(self, module):
        self.modules.discard(module)
        return True

    def propose_upgrade(self, new_code, day):
        self.upgrade_pending = new_code
        self.upgrade_eta = day + 7  # timelock
        return True

    def execute_upgrade(self, day, guardian_approved):
        if self.upgrade_pending is None:
            return False
        if day < self.upgrade_eta:
            return False
        if not guardian_approved:
            return False
        self.upgrade_pending = None
        return True

    def batch(self, calls):
        return len(calls)


def smart_contract_wallets_v2_demo() -> dict:
    wallet = SmartWalletV2("owner-1")
    wallet.install_module("session_keys")
    wallet.install_module("spending_limits")
    wallet.install_module("recovery")
    removed = wallet.remove_module("spending_limits")
    wallet.propose_upgrade("code-v2", day=0)
    early_upgrade = wallet.execute_upgrade(day=3,
                                           guardian_approved=True)
    no_guardian = wallet.execute_upgrade(day=8,
                                         guardian_approved=False)
    upgraded = wallet.execute_upgrade(day=8,
                                      guardian_approved=True)
    batched = wallet.batch(["transfer", "approve", "swap",
                            "stake", "vote"])
    return {
        "modules_installed": sorted(wallet.modules),
        "module_removed": removed,
        "upgrade_before_timelock_rejected": not early_upgrade,
        "upgrade_without_guardian_rejected": not no_guardian,
        "upgrade_executed": upgraded,
        "batched_calls": batched,
        "timelock_days": 7,
    }
