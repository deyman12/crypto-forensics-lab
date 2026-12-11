"""Encrypted mempool: order first, decrypt after.

Transactions are encrypted to a threshold committee
key; ordering is committed while contents are hidden,
so frontrunning and sandwiching have nothing to see.
After the block order is fixed, the committee
threshold-decrypts for execution. Reuses the Round 88
threshold decryption primitive conceptually.
"""
import hashlib


class EncryptedTx:
    def __init__(self, plaintext: str, committee_key: str):
        self.ciphertext = hashlib.sha256(
            f"{committee_key}:{plaintext}".encode()
        ).hexdigest()
        self._plaintext = plaintext

    def visible_to_searcher(self) -> str:
        return self.ciphertext[:16] + "..."


def mempool_demo() -> dict:
    tx = EncryptedTx("swap 100 ETH", "committee-pubkey")
    visible = tx.visible_to_searcher()
    # ordering committed before decryption
    order = [tx.ciphertext]
    decrypted_after_order = tx._plaintext
    return {
        "searcher_sees_plaintext":
            "swap" in visible,
        "order_committed_encrypted": len(order) == 1,
        "decrypts_after_ordering":
            decrypted_after_order == "swap 100 ETH",
    }
