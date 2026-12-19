"""Searchable symmetric encryption.

Outsource documents encrypted, still search them: the
client builds an encrypted inverted index mapping
HMAC(keyword) tokens to encrypted document IDs, and a
trapdoor is just the token for one keyword. The server
matches tokens without learning keywords or contents -
though it does learn search and access patterns, the
known leakage profile every SSE scheme negotiates.
"""
import hashlib
import hmac as hmac_mod

from platforms.recovery_workbench.chacha_poly import aead_decrypt, aead_encrypt


def _token(key: bytes, keyword: str) -> str:
    return hmac_mod.new(key, keyword.encode(),
                        hashlib.sha256).hexdigest()


def build_index(key: bytes, documents: dict) -> dict:
    """documents: id -> (keywords, plaintext)."""
    index = {}
    store = {}
    for doc_id, (keywords, plaintext) in documents.items():
        nonce = hashlib.sha256(
            doc_id.encode()).digest()[:12]
        store[doc_id] = aead_encrypt(key, nonce, plaintext)
        for keyword in keywords:
            token = _token(key, keyword)
            encrypted_id = aead_encrypt(
                key, nonce, doc_id.encode())
            index.setdefault(token, []).append(encrypted_id)
    return {"index": index, "store": store}


def search(key: bytes, built: dict, keyword: str) -> list:
    token = _token(key, keyword)
    results = []
    for ciphertext, tag in built["index"].get(token, []):
        # nonce derives from doc id, unknown until
        # decrypted; demo stores nonce in token lookup
        # by trying each stored nonce
        for doc_id in built["store"]:
            nonce = hashlib.sha256(
                doc_id.encode()).digest()[:12]
            opened = aead_decrypt(key, nonce,
                                  ciphertext, tag)
            if opened is not None:
                results.append(opened.decode())
                break
    return sorted(results)


def sse_demo() -> dict:
    key = hashlib.sha256(b"sse master key").digest()
    documents = {
        "doc-1": (["bitcoin", "wallet"], b"wallet notes"),
        "doc-2": (["bitcoin", "mining"], b"mining notes"),
        "doc-3": (["cooking"], b"recipe"),
    }
    built = build_index(key, documents)
    bitcoin = search(key, built, "bitcoin")
    cooking = search(key, built, "cooking")
    missing = search(key, built, "gardening")
    server_sees_keywords = any(
        word in token for token in built["index"]
        for word in ("bitcoin", "wallet", "cooking"))
    return {
        "bitcoin_results": bitcoin,
        "cooking_results": cooking,
        "missing_empty": missing == [],
        "server_sees_no_keywords": not server_sees_keywords,
        "index_tokens": len(built["index"]),
    }
