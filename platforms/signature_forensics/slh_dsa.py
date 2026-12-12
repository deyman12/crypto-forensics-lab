"""SLH-DSA-SHAKE-128s (FIPS 205): hash-based signatures.

SPHINCS+ standardized: WOTS+ one-time signatures in
XMSS trees, stacked into a hypertree of 7 layers, with
a FORS few-time signature at the bottom. Security rests
only on hash-function properties - no lattice, no
number theory. Price: 7856-byte signatures for a
32-byte public key. Structured per FIPS 205; verified
by sign/verify and tamper tests, not official vectors.
"""
import hashlib
import secrets

N = 16
H = 63
D = 7
H_PRIME = 9
A = 12
K = 14
W = 16
LEN1 = 32
LEN2 = 3
LEN = LEN1 + LEN2
M = 30

WOTS_HASH, WOTS_PK, TREE = 0, 1, 2
FORS_TREE, FORS_ROOTS, WOTS_PRF, FORS_PRF = 3, 4, 5, 6


class Adrs:
    def __init__(self):
        self.layer = 0
        self.tree = 0
        self.type = 0
        self.keypair = 0
        self.chain = 0
        self.hash = 0

    def copy(self):
        other = Adrs()
        other.layer, other.tree, other.type = (
            self.layer, self.tree, self.type)
        other.keypair, other.chain, other.hash = (
            self.keypair, self.chain, self.hash)
        return other

    def compressed(self) -> bytes:
        return (bytes([self.layer]) +
                self.tree.to_bytes(8, "big") +
                bytes([self.type]) +
                self.keypair.to_bytes(4, "big") +
                self.chain.to_bytes(4, "big") +
                self.hash.to_bytes(4, "big"))


def shake(data: bytes, out: int) -> bytes:
    return hashlib.shake_256(data).digest(out)


def f_hash(pk_seed, adrs, m1):
    return shake(pk_seed + adrs.compressed() + m1, N)


def h_hash(pk_seed, adrs, m2):
    return shake(pk_seed + adrs.compressed() + m2, N)


def t_hash(pk_seed, adrs, ml):
    return shake(pk_seed + adrs.compressed() + ml, N)


def prf(pk_seed, sk_seed, adrs):
    return shake(pk_seed + adrs.compressed() + sk_seed, N)


def base_w(data: bytes, out_len: int):
    digits = []
    for byte in data:
        digits.append(byte >> 4)
        digits.append(byte & 0xF)
    return digits[:out_len]


def chain(x, start, steps, pk_seed, adrs):
    result = x
    for i in range(start, start + steps):
        adrs.hash = i
        result = f_hash(pk_seed, adrs, result)
    return result


def wots_pk_gen(sk_seed, pk_seed, adrs):
    tmp = []
    sk_adrs = adrs.copy()
    sk_adrs.type = WOTS_PRF
    sk_adrs.keypair = adrs.keypair
    for i in range(LEN):
        sk_adrs.chain = i
        sk = prf(pk_seed, sk_seed, sk_adrs)
        adrs.chain = i
        tmp.append(chain(sk, 0, W - 1, pk_seed, adrs))
    pk_adrs = adrs.copy()
    pk_adrs.type = WOTS_PK
    pk_adrs.keypair = adrs.keypair
    return t_hash(pk_seed, pk_adrs, b"".join(tmp))


def wots_sign(message_digest, sk_seed, pk_seed, adrs):
    digits = base_w(message_digest, LEN1)
    checksum = sum(W - 1 - d for d in digits)
    checksum_bytes = (checksum << 4).to_bytes(2, "big")
    digits += base_w(checksum_bytes, LEN2)
    sig = []
    sk_adrs = adrs.copy()
    sk_adrs.type = WOTS_PRF
    sk_adrs.keypair = adrs.keypair
    for i in range(LEN):
        sk_adrs.chain = i
        sk = prf(pk_seed, sk_seed, sk_adrs)
        adrs.chain = i
        sig.append(chain(sk, 0, digits[i], pk_seed, adrs))
    return sig


def wots_pk_from_sig(sig, message_digest, pk_seed, adrs):
    digits = base_w(message_digest, LEN1)
    checksum = sum(W - 1 - d for d in digits)
    checksum_bytes = (checksum << 4).to_bytes(2, "big")
    digits += base_w(checksum_bytes, LEN2)
    tmp = []
    for i in range(LEN):
        adrs.chain = i
        tmp.append(chain(sig[i], digits[i],
                         W - 1 - digits[i], pk_seed, adrs))
    pk_adrs = adrs.copy()
    pk_adrs.type = WOTS_PK
    pk_adrs.keypair = adrs.keypair
    return t_hash(pk_seed, pk_adrs, b"".join(tmp))


def xmss_node(sk_seed, index, height, pk_seed, adrs):
    if height == 0:
        leaf_adrs = adrs.copy()
        leaf_adrs.type = WOTS_HASH
        leaf_adrs.keypair = index
        return wots_pk_gen(sk_seed, pk_seed, leaf_adrs)
    left = xmss_node(sk_seed, 2 * index, height - 1,
                     pk_seed, adrs)
    right = xmss_node(sk_seed, 2 * index + 1, height - 1,
                      pk_seed, adrs)
    node_adrs = adrs.copy()
    node_adrs.type = TREE
    node_adrs.chain = height
    node_adrs.hash = index
    return h_hash(pk_seed, node_adrs, left + right)


def xmss_sign(digest, sk_seed, index, pk_seed, adrs):
    auth = []
    for j in range(H_PRIME):
        sibling = (index >> j) ^ 1
        auth.append(xmss_node(sk_seed, sibling, j,
                              pk_seed, adrs))
    leaf_adrs = adrs.copy()
    leaf_adrs.type = WOTS_HASH
    leaf_adrs.keypair = index
    sig = wots_sign(digest, sk_seed, pk_seed, leaf_adrs)
    return sig, auth


def xmss_pk_from_sig(index, sig, auth, digest, pk_seed,
                     adrs):
    leaf_adrs = adrs.copy()
    leaf_adrs.type = WOTS_HASH
    leaf_adrs.keypair = index
    node = wots_pk_from_sig(sig, digest, pk_seed,
                            leaf_adrs)
    for j in range(H_PRIME):
        node_adrs = adrs.copy()
        node_adrs.type = TREE
        node_adrs.chain = j + 1
        node_adrs.hash = index >> (j + 1)
        if (index >> j) & 1 == 0:
            node = h_hash(pk_seed, node_adrs,
                          node + auth[j])
        else:
            node = h_hash(pk_seed, node_adrs,
                          auth[j] + node)
    return node


def fors_sk_gen(sk_seed, pk_seed, adrs, index):
    sk_adrs = adrs.copy()
    sk_adrs.type = FORS_PRF
    sk_adrs.keypair = adrs.keypair
    sk_adrs.chain = 0
    sk_adrs.hash = index
    return prf(pk_seed, sk_seed, sk_adrs)


def fors_node(sk_seed, index, height, pk_seed, adrs):
    if height == 0:
        sk = fors_sk_gen(sk_seed, pk_seed, adrs, index)
        leaf_adrs = adrs.copy()
        leaf_adrs.type = FORS_TREE
        leaf_adrs.chain = 0
        leaf_adrs.hash = index
        return f_hash(pk_seed, leaf_adrs, sk)
    left = fors_node(sk_seed, 2 * index, height - 1,
                     pk_seed, adrs)
    right = fors_node(sk_seed, 2 * index + 1, height - 1,
                      pk_seed, adrs)
    node_adrs = adrs.copy()
    node_adrs.type = FORS_TREE
    node_adrs.chain = height
    node_adrs.hash = index
    return h_hash(pk_seed, node_adrs, left + right)


def fors_indices(digest):
    bits = int.from_bytes(digest, "big")
    total_bits = K * A
    indices = []
    for i in range(K):
        shift = total_bits - A * (i + 1)
        indices.append((bits >> shift) & ((1 << A) - 1))
    return indices


def fors_sign(digest, sk_seed, pk_seed, adrs):
    indices = fors_indices(digest)
    sig = []
    for i in range(K):
        base = i * (1 << A)
        sk = fors_sk_gen(sk_seed, pk_seed, adrs,
                         base + indices[i])
        auth = []
        for j in range(A):
            sibling = (indices[i] >> j) ^ 1
            auth.append(fors_node(
                sk_seed, (base >> j) + sibling, j,
                pk_seed, adrs))
        sig.append((sk, auth))
    return sig


def fors_pk_from_sig(sig, digest, pk_seed, adrs):
    indices = fors_indices(digest)
    roots = []
    for i in range(K):
        sk, auth = sig[i]
        leaf_adrs = adrs.copy()
        leaf_adrs.type = FORS_TREE
        leaf_adrs.chain = 0
        leaf_adrs.hash = i * (1 << A) + indices[i]
        node = f_hash(pk_seed, leaf_adrs, sk)
        index = indices[i]
        for j in range(A):
            node_adrs = adrs.copy()
            node_adrs.type = FORS_TREE
            node_adrs.chain = j + 1
            node_adrs.hash = (i * (1 << (A - j - 1)) +
                              (index >> (j + 1)))
            if (index >> j) & 1 == 0:
                node = h_hash(pk_seed, node_adrs,
                              node + auth[j])
            else:
                node = h_hash(pk_seed, node_adrs,
                              auth[j] + node)
        roots.append(node)
    roots_adrs = adrs.copy()
    roots_adrs.type = FORS_ROOTS
    roots_adrs.keypair = adrs.keypair
    return t_hash(pk_seed, roots_adrs, b"".join(roots))


def ht_sign(digest, sk_seed, pk_seed, tree_index,
            leaf_index):
    adrs = Adrs()
    adrs.layer = 0
    adrs.tree = tree_index
    sig, auth = xmss_sign(digest, sk_seed, leaf_index,
                          pk_seed, adrs)
    signatures = [(sig, auth)]
    root = xmss_pk_from_sig(leaf_index, sig, auth, digest,
                            pk_seed, adrs)
    for layer in range(1, D):
        leaf_index = tree_index & ((1 << H_PRIME) - 1)
        tree_index >>= H_PRIME
        adrs = Adrs()
        adrs.layer = layer
        adrs.tree = tree_index
        sig, auth = xmss_sign(root, sk_seed, leaf_index,
                              pk_seed, adrs)
        signatures.append((sig, auth))
        root = xmss_pk_from_sig(leaf_index, sig, auth,
                                root, pk_seed, adrs)
    return signatures


def ht_verify(digest, signatures, pk_seed, tree_index,
              leaf_index, pk_root):
    adrs = Adrs()
    adrs.layer = 0
    adrs.tree = tree_index
    sig, auth = signatures[0]
    node = xmss_pk_from_sig(leaf_index, sig, auth, digest,
                            pk_seed, adrs)
    for layer in range(1, D):
        leaf_index = tree_index & ((1 << H_PRIME) - 1)
        tree_index >>= H_PRIME
        adrs = Adrs()
        adrs.layer = layer
        adrs.tree = tree_index
        sig, auth = signatures[layer]
        node = xmss_pk_from_sig(leaf_index, sig, auth,
                                node, pk_seed, adrs)
    return node == pk_root


def keygen():
    sk_seed = secrets.token_bytes(N)
    sk_prf = secrets.token_bytes(N)
    pk_seed = secrets.token_bytes(N)
    adrs = Adrs()
    adrs.layer = D - 1
    adrs.tree = 0
    pk_root = xmss_node(sk_seed, 0, H_PRIME, pk_seed, adrs)
    pk = pk_seed + pk_root
    sk = sk_seed + sk_prf + pk
    return pk, sk


def sign(sk: bytes, message: bytes) -> bytes:
    sk_seed, sk_prf = sk[:N], sk[N:2 * N]
    pk_seed, pk_root = sk[2 * N:3 * N], sk[3 * N:4 * N]
    opt_rand = pk_seed
    randomness = shake(sk_prf + opt_rand + message, N)
    digest = shake(randomness + pk_seed + pk_root +
                   message, M)
    # split digest: md (k*a bits), tree index, leaf index
    md_bytes = (K * A + 7) // 8
    md = digest[:md_bytes]
    tree_bytes = (H - H_PRIME + 7) // 8
    tree_index = int.from_bytes(
        digest[md_bytes:md_bytes + tree_bytes], "big")
    tree_index &= (1 << (H - H_PRIME)) - 1
    leaf_bytes = (H_PRIME + 7) // 8
    leaf_index = int.from_bytes(
        digest[md_bytes + tree_bytes:
               md_bytes + tree_bytes + leaf_bytes], "big")
    leaf_index &= (1 << H_PRIME) - 1
    adrs = Adrs()
    adrs.layer = 0
    adrs.tree = tree_index
    adrs.type = FORS_TREE
    adrs.keypair = leaf_index
    fors_sig = fors_sign(md, sk_seed, pk_seed, adrs)
    fors_pk = fors_pk_from_sig(fors_sig, md, pk_seed, adrs)
    ht_sig = ht_sign(fors_pk, sk_seed, pk_seed,
                     tree_index, leaf_index)
    out = [randomness]
    for sk_value, auth in fors_sig:
        out.append(sk_value)
        out.extend(auth)
    for sig, auth in ht_sig:
        out.extend(sig)
        out.extend(auth)
    return b"".join(out)


def verify(pk: bytes, message: bytes,
           signature: bytes) -> bool:
    pk_seed, pk_root = pk[:N], pk[N:2 * N]
    randomness = signature[:N]
    pos = N
    fors_sig = []
    for _ in range(K):
        sk_value = signature[pos:pos + N]
        pos += N
        auth = [signature[pos + N * j:pos + N * (j + 1)]
                for j in range(A)]
        pos += N * A
        fors_sig.append((sk_value, auth))
    ht_sig = []
    for _ in range(D):
        sig = [signature[pos + N * j:pos + N * (j + 1)]
               for j in range(LEN)]
        pos += N * LEN
        auth = [signature[pos + N * j:pos + N * (j + 1)]
                for j in range(H_PRIME)]
        pos += N * H_PRIME
        ht_sig.append((sig, auth))
    digest = shake(randomness + pk_seed + pk_root +
                   message, M)
    md_bytes = (K * A + 7) // 8
    md = digest[:md_bytes]
    tree_bytes = (H - H_PRIME + 7) // 8
    tree_index = int.from_bytes(
        digest[md_bytes:md_bytes + tree_bytes], "big")
    tree_index &= (1 << (H - H_PRIME)) - 1
    leaf_bytes = (H_PRIME + 7) // 8
    leaf_index = int.from_bytes(
        digest[md_bytes + tree_bytes:
               md_bytes + tree_bytes + leaf_bytes], "big")
    leaf_index &= (1 << H_PRIME) - 1
    adrs = Adrs()
    adrs.layer = 0
    adrs.tree = tree_index
    adrs.type = FORS_TREE
    adrs.keypair = leaf_index
    fors_pk = fors_pk_from_sig(fors_sig, md, pk_seed, adrs)
    return ht_verify(fors_pk, ht_sig, pk_seed,
                     tree_index, leaf_index, pk_root)


def slh_dsa_demo() -> dict:
    import time
    start = time.time()
    pk, sk = keygen()
    message = b"round 104 test message"
    signature = sign(sk, message)
    valid = verify(pk, message, signature)
    wrong = verify(pk, b"different message", signature)
    return {
        "parameter_set": "SLH-DSA-SHAKE-128s",
        "public_key_bytes": len(pk),
        "secret_key_bytes": len(sk),
        "signature_bytes": len(signature),
        "signature_valid": valid,
        "wrong_message_rejected": not wrong,
        "seconds": round(time.time() - start, 2),
    }
