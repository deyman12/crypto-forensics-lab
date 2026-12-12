"""MLS TreeKEM core (RFC 9420, simplified).

Members sit at leaves of a binary ratchet tree. Each
node holds a secret; a commit updates the committer's
leaf secret and encrypts fresh path secrets to the
copath resolutions, so every remaining member derives
the new epoch secret while a removed member - whose
leaf is blanked and who receives no path encryption -
cannot. Update cost is O(log n) encryptions, the
property that makes MLS scale to large groups.

Simplifications, disclosed: no proposals/commit
signing, no key packages or Welcome messages, node
encryption is DH + HKDF + HMAC-stream rather than
HPKE, and tree hashing is omitted.
"""
import hashlib
import hmac
import secrets

from labcore.crypto import G, N, point_mul


def hkdf(ikm, info, length=32):
    prk = hmac.new(b"\x00" * 32, ikm,
                   hashlib.sha256).digest()
    out, block, counter = b"", b"", 1
    while len(out) < length:
        block = hmac.new(prk, block + info +
                         bytes([counter]),
                         hashlib.sha256).digest()
        out += block
        counter += 1
    return out[:length]


def node_keypair(node_secret: bytes):
    scalar = int.from_bytes(
        hkdf(node_secret, b"mls/node-key"), "big") % N
    return scalar, point_mul(scalar, G)


def encrypt_to(public, plaintext: bytes) -> bytes:
    ephemeral = secrets.randbelow(N - 1) + 1
    ephemeral_public = point_mul(ephemeral, G)
    shared = point_mul(ephemeral, public)
    key = hkdf(shared[0].to_bytes(32, "big"),
               b"mls/path-encryption")
    stream = b""
    counter = 0
    while len(stream) < len(plaintext):
        stream += hmac.new(
            key, counter.to_bytes(4, "big"),
            hashlib.sha256).digest()
        counter += 1
    ciphertext = bytes(a ^ b for a, b in
                       zip(plaintext, stream))
    tag = hmac.new(key, ciphertext,
                   hashlib.sha256).digest()
    return (ephemeral_public[0].to_bytes(32, "big") +
            ephemeral_public[1].to_bytes(32, "big") +
            ciphertext + tag)


def decrypt_with(secret_scalar, blob: bytes):
    ephemeral_public = (
        int.from_bytes(blob[:32], "big"),
        int.from_bytes(blob[32:64], "big"))
    ciphertext, tag = blob[64:-32], blob[-32:]
    shared = point_mul(secret_scalar, ephemeral_public)
    key = hkdf(shared[0].to_bytes(32, "big"),
               b"mls/path-encryption")
    expected = hmac.new(key, ciphertext,
                        hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected):
        return None
    stream = b""
    counter = 0
    while len(stream) < len(ciphertext):
        stream += hmac.new(
            key, counter.to_bytes(4, "big"),
            hashlib.sha256).digest()
        counter += 1
    return bytes(a ^ b for a, b in zip(ciphertext, stream))


class Tree:
    """Binary tree over 2^depth leaves. Node indexing:
    leaves 0..n-1 at level 0 stored in dict by
    (level, index)."""

    def __init__(self, member_count: int):
        self.depth = (member_count - 1).bit_length()
        self.leaf_count = 1 << self.depth
        self.secrets = {}
        self.publics = {}
        self.blank = set()

    def parent(self, level, index):
        return level + 1, index // 2

    def path(self, leaf):
        nodes = []
        level, index = 0, leaf
        while level < self.depth:
            level, index = self.parent(level, index)
            nodes.append((level, index))
        return nodes

    def copath(self, leaf):
        nodes = []
        level, index = 0, leaf
        while level < self.depth:
            sibling = (level, index ^ 1)
            nodes.append(sibling)
            level, index = self.parent(level, index)
        return nodes

    def resolution(self, node):
        """Public keys covering a subtree: the node itself
        if populated, else its populated descendants."""
        if node not in self.blank and node in self.publics:
            return [node]
        level, index = node
        if level == 0:
            return []
        result = []
        for child in ((level - 1, 2 * index),
                      (level - 1, 2 * index + 1)):
            result.extend(self.resolution(child))
        return result

    def set_node(self, node, secret):
        self.secrets[node] = secret
        self.publics[node] = node_keypair(secret)[1]
        self.blank.discard(node)


def create_group(member_count: int):
    tree = Tree(member_count)
    # initial secrets: leaves random, internal nodes
    # derived from children for setup simplicity
    for leaf in range(tree.leaf_count):
        if leaf < member_count:
            tree.set_node((0, leaf),
                          secrets.token_bytes(32))
        else:
            tree.blank.add((0, leaf))
    for level in range(1, tree.depth + 1):
        for index in range(tree.leaf_count >> level):
            left = tree.secrets.get((level - 1, 2 * index),
                                    b"blank")
            right = tree.secrets.get(
                (level - 1, 2 * index + 1), b"blank")
            tree.set_node((level, index),
                          hkdf(left + right, b"mls/node"))
    return tree


def epoch_secret(tree: Tree, epoch: int) -> bytes:
    root_secret = tree.secrets[(tree.depth, 0)]
    return hkdf(root_secret,
                b"mls/epoch" + epoch.to_bytes(4, "big"))


def commit_update(tree: Tree, committer: int,
                  remove=None):
    """Committer refreshes its leaf; optionally blanks a
    removed member first. Returns (encryptions, new
    tree state applied in place)."""
    if remove is not None:
        # blank the removed leaf and its whole path, so
        # resolutions descend past nodes it knows
        for node in [(0, remove)] + tree.path(remove):
            tree.blank.add(node)
            tree.secrets.pop(node, None)
            tree.publics.pop(node, None)
    path_secret = secrets.token_bytes(32)
    encryptions = []
    copath = tree.copath(committer)
    path = tree.path(committer)
    # encrypt path secret to each copath resolution
    for sibling in copath:
        for node in tree.resolution(sibling):
            encryptions.append(
                (node, encrypt_to(tree.publics[node],
                                  path_secret)))
    # derive new secrets up the path
    secret = hkdf(path_secret, b"mls/leaf")
    tree.set_node((0, committer), secret)
    current = path_secret
    for node in path:
        current = hkdf(current, b"mls/path-node")
        tree.set_node(node, current)
    return encryptions


def member_can_decrypt(tree_before_publics, member,
                       encryptions, member_secrets):
    """Check a member holds a secret for some encrypted
    resolution node. member_secrets: dict node->secret
    the member knows (its leaf and path)."""
    for node, blob in encryptions:
        if node in member_secrets:
            scalar, _ = node_keypair(member_secrets[node])
            if decrypt_with(scalar, blob) is not None:
                return True
    return False


def mls_demo() -> dict:
    members = 8
    tree = create_group(members)
    epoch0 = epoch_secret(tree, 0)
    # snapshot member 7's knowledge before removal
    member7_secrets = {(0, 7): tree.secrets[(0, 7)]}
    for node in tree.path(7):
        member7_secrets[node] = tree.secrets[node]
    member1_secrets = {(0, 1): tree.secrets[(0, 1)]}
    for node in tree.path(1):
        member1_secrets[node] = tree.secrets[node]
    # member 0 commits an update removing member 7
    encryptions = commit_update(tree, committer=0,
                                remove=7)
    epoch1 = epoch_secret(tree, 1)
    return {
        "members": members,
        "tree_depth": tree.depth,
        "path_encryptions": len(encryptions),
        "epoch_secret_rotated": epoch0 != epoch1,
        "remaining_member_can_decrypt":
            member_can_decrypt(None, 1, encryptions,
                               member1_secrets),
        "removed_member_can_decrypt":
            member_can_decrypt(None, 7, encryptions,
                               member7_secrets),
    }
