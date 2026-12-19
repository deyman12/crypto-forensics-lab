"""PSBT workflows: the five roles of BIP 174.

A Partially Signed Bitcoin Transaction moves
through roles: Creator builds the unsigned
transaction, Updater adds input/output data,
Signer adds partial signatures, Finalizer converts
them into scripts, Extractor pulls out the final
transaction. Each role only needs its own data, so
a multisig can be coordinated without sharing
private keys or a single trusted coordinator.
"""
import hashlib
import secrets


class Psbt:
    def __init__(self, txid):
        self.txid = txid
        self.inputs = []
        self.outputs = []
        self.signatures = {}
        self.finalized = False

    def add_input(self, outpoint, value):
        self.inputs.append({"outpoint": outpoint,
                            "value": value})

    def add_output(self, address, value):
        self.outputs.append({"address": address,
                             "value": value})

    def add_signature(self, pubkey, signature):
        self.signatures[pubkey] = signature

    def finalize(self):
        if len(self.signatures) < self.required_sigs:
            return False
        self.finalized = True
        return True

    def extract(self):
        if not self.finalized:
            return None
        return "02000000" + hashlib.sha256(
            self.txid.encode()).hexdigest()[:16]


def psbt_workflows_demo() -> dict:
    psbt = Psbt("a" * 64)
    psbt.required_sigs = 2
    # creator + updater
    psbt.add_input("b" * 64 + ":0", 100000)
    psbt.add_input("c" * 64 + ":1", 50000)
    psbt.add_output("bc1qrecipient", 120000)
    psbt.add_output("bc1qchange", 29000)
    # signer 1 signs, then signer 2
    sig1 = secrets.token_bytes(64)
    psbt.add_signature("pubkey-1", sig1)
    finalize_early = psbt.finalize()
    sig2 = secrets.token_bytes(64)
    psbt.add_signature("pubkey-2", sig2)
    finalized = psbt.finalize()
    extracted = psbt.extract()
    return {
        "inputs": len(psbt.inputs),
        "outputs": len(psbt.outputs),
        "total_input_sat": sum(i["value"]
                               for i in psbt.inputs),
        "total_output_sat": sum(o["value"]
                                for o in psbt.outputs),
        "finalize_with_one_sig_rejected": not finalize_early,
        "finalized_with_two_sigs": finalized,
        "extracted_tx_present": extracted is not None,
    }
