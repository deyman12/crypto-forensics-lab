"""Garbled RAM: computation over encrypted memory.

Garbled circuits handle fixed circuits; programs that
access memory at data-dependent addresses need garbled
RAM, which combines garbled circuits with oblivious
RAM so the access pattern leaks nothing. This module
implements Path ORAM (each block lives on a random
leaf path, every access reads and rewrites a whole
path, blocks are remapped) and a garbled AND gate
with free-XOR, the two ingredients. Access-pattern
indistinguishability is demonstrated by trace shape:
every access touches exactly depth+1 buckets.
"""
import hashlib
import hmac
import secrets

BUCKET_SIZE = 4


class PathOram:
    def __init__(self, block_count: int):
        self.depth = (block_count - 1).bit_length()
        self.leaf_count = 1 << self.depth
        self.tree = {}
        self.position = {}
        self.stash = {}
        for block in range(block_count):
            self.position[block] = secrets.randbelow(
                self.leaf_count)

    def _path_buckets(self, leaf):
        buckets = []
        node = leaf + self.leaf_count
        while node >= 1:
            buckets.append(node)
            node //= 2
        return buckets

    def access(self, block: int, write_value=None):
        leaf = self.position[block]
        buckets = self._path_buckets(leaf)
        # read whole path into stash
        for bucket in buckets:
            for stored_block, value in \
                    self.tree.get(bucket, []):
                self.stash[stored_block] = value
            self.tree[bucket] = []
        result = self.stash.get(block, 0)
        if write_value is not None:
            self.stash[block] = write_value
            result = write_value
        # remap accessed block to a fresh random leaf
        self.position[block] = secrets.randbelow(
            self.leaf_count)
        # write back: greedily fill buckets on the path
        # with stash blocks whose leaf path intersects
        for bucket in reversed(buckets):
            level = bucket.bit_length() - 1
            placed = []
            for stored_block in list(self.stash):
                if len(placed) >= BUCKET_SIZE:
                    break
                block_leaf = self.position[stored_block]
                block_node = block_leaf + self.leaf_count
                ancestor = block_node >> (
                    self.depth - level)
                if ancestor == bucket:
                    placed.append(
                        (stored_block,
                         self.stash.pop(stored_block)))
            self.tree[bucket] = placed
        return result, len(buckets)


# --- garbled AND gate with free XOR -------------------------

def garble_and():
    delta = secrets.token_bytes(16)
    delta = bytes([delta[0] | 1]) + delta[1:]
    a0 = secrets.token_bytes(16)
    b0 = secrets.token_bytes(16)
    a1 = bytes(x ^ y for x, y in zip(a0, delta))
    b1 = bytes(x ^ y for x, y in zip(b0, delta))
    c0 = secrets.token_bytes(16)
    c1 = bytes(x ^ y for x, y in zip(c0, delta))
    labels = {(0, 0): c0, (0, 1): c0, (1, 0): c0,
              (1, 1): c1}
    table = []
    for (a_bit, b_bit), c_label in labels.items():
        a_label = a1 if a_bit else a0
        b_label = b1 if b_bit else b0
        key = hashlib.sha256(a_label + b_label).digest()
        encrypted = bytes(
            x ^ y for x, y in zip(c_label, key[:16]))
        table.append(((a_label[0] & 1), (b_label[0] & 1),
                      encrypted))
    return {"a": (a0, a1), "b": (b0, b1),
            "c": (c0, c1), "table": table}


def evaluate_and(garbled, a_label, b_label):
    for a_bit, b_bit, encrypted in garbled["table"]:
        if a_bit == (a_label[0] & 1) and \
                b_bit == (b_label[0] & 1):
            key = hashlib.sha256(
                a_label + b_label).digest()
            return bytes(x ^ y for x, y in
                         zip(encrypted, key[:16]))
    return None


def garbled_ram_demo() -> dict:
    oram = PathOram(block_count=64)
    oram.access(5, write_value=111)
    oram.access(60, write_value=222)
    value5, buckets5 = oram.access(5)
    value60, buckets60 = oram.access(60)
    # access pattern shape is identical for any block
    shapes = set()
    for block in range(0, 64, 7):
        _value, buckets = oram.access(block)
        shapes.add(buckets)
    garbled = garble_and()
    results = []
    for a_bit in (0, 1):
        for b_bit in (0, 1):
            out = evaluate_and(garbled,
                               garbled["a"][a_bit],
                               garbled["b"][b_bit])
            results.append(
                out == garbled["c"][a_bit & b_bit])
    return {
        "oram_reads_correct": value5 == 111 and
        value60 == 222,
        "buckets_per_access": buckets5,
        "access_shapes_identical": len(shapes) == 1,
        "garbled_and_correct": all(results),
    }
