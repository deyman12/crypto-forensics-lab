"""BIP352 silent payments: reusable, static payment
codes that are not linkable on-chain.

A silent payment address encodes two public keys -
a scan key B_scan and a spend key B_spend. The sender
hashes the smallest input outpoint together with the
summed input pubkey A, and folds that hash into the
ECDH shared secret as a scalar:

    input_hash = H_BIP0352/Inputs(smallest_outpoint || serP(A))
    S          = (input_hash * a_sum) * B_scan
    t_k        = H_BIP0352/SharedSecret(serP(S) || ser32(k))
    P_k        = B_spend + t_k * G   (the P2TR output key)

The receiver recomputes the same point as
b_scan * (input_hash * A), applies the same tweaks, and
recognizes its outputs - while the chain only shows
ordinary, unlinkable P2TR outputs.

Implemented from BIP352 and verified against the
official send_and_receive_test_vectors.json: the
sending side reproduces the vectors' input pubkey sums,
private-key sums, shared secrets and output keys.
Input kinds covered: P2PKH, P2WPKH and P2TR (with the
specification's even-Y sign normalization, which is
where naive implementations diverge).
"""
import hashlib

from labcore.crypto import N, P, point_add, point_mul
from labcore.fastpub import point_mul_fast

from platforms.recovery_workbench.segwit import _convertbits, bech32_encode

G = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)


def _tagged(tag: str, msg: bytes) -> bytes:
    t = hashlib.sha256(tag.encode()).digest()
    return hashlib.sha256(t + t + msg).digest()


def _ser_p(point) -> bytes:
    x, y = point
    return (b"\x02" if y % 2 == 0 else b"\x03") + x.to_bytes(32, "big")


def _lift_x(x: int):
    y2 = (pow(x, 3, P) + 7) % P
    y = pow(y2, (P + 1) // 4, P)
    return (x, y if y % 2 == 0 else P - y)


def _decompress(data: bytes):
    x = int.from_bytes(data[1:], "big")
    y2 = (pow(x, 3, P) + 7) % P
    y = pow(y2, (P + 1) // 4, P)
    if (y % 2 == 0) != (data[0] == 0x02):
        y = P - y
    return (x, y)


def _neg(point):
    return (point[0], P - point[1])


def _even(point):
    return point if point[1] % 2 == 0 else _neg(point)


def _parse_pushes(script: bytes):
    pushes, i = [], 0
    while i < len(script):
        op = script[i]
        i += 1
        if op == 0:
            pushes.append(b"")
        elif op < 0x4C:
            pushes.append(script[i:i + op])
            i += op
        elif op == 0x4C:
            ln = script[i]
            i += 1
            pushes.append(script[i:i + ln])
            i += ln
        else:
            break
    return pushes


def _parse_witness(hexstr: str):
    if not hexstr:
        return []
    raw = bytes.fromhex(hexstr)
    count, i = raw[0], 1
    items = []
    for _ in range(count):
        ln = raw[i]
        i += 1
        items.append(raw[i:i + ln])
        i += ln
    return items


NUMS_H_X = bytes.fromhex(
    "50929b74c1a04954b78b4b6035e97a5e078a5a0f28ec96d547bfee9ace803ac0")


def input_pubkey_point(vin: dict):
    """The pubkey point of one input, as the receiver
    reconstructs it (taproot: the even-Y lift of the
    output key). Returns None for a taproot script-path
    input whose internal key is the NUMS point - such
    inputs are skipped by BIP352, contributing neither
    to A nor to a_sum."""
    spk = vin["prevout"]["scriptPubKey"]["hex"]
    if spk.startswith("5120"):
        witness = _parse_witness(vin.get("txinwitness", ""))
        stack = list(witness)
        if len(stack) >= 2:
            if stack[-1][:1] == b"\x50":
                stack.pop()
            if len(stack) >= 2:
                control = stack[-1]
                if control[1:33] == NUMS_H_X:
                    return None
        return _lift_x(int(spk[4:68], 16))
    if spk.startswith("76a914"):
        # P2PKH, including malleated scriptSigs: scan the
        # scriptSig backwards for a 33-byte window whose
        # hash160 matches the prevout's pubkey hash. An
        # uncompressed key finds no compressed window and
        # the input is skipped, as BIP352 requires.
        from labcore.crypto import hash160
        want = bytes.fromhex(spk[6:46])
        sig = bytes.fromhex(vin.get("scriptSig", ""))
        for i in range(len(sig), 32, -1):
            window = sig[i - 33:i]
            if len(window) == 33 and window[0] in (2, 3) \
                    and hash160(window) == want:
                return _decompress(window)
        return None
    if spk.startswith("a914"):
        # P2SH: only a P2WPKH redeem script contributes;
        # anything else is skipped
        pushes = _parse_pushes(bytes.fromhex(
            vin.get("scriptSig", "")))
        if not pushes or len(pushes[-1]) != 22 \
                or pushes[-1][:2] != b"\x00\x14":
            return None
    witness = _parse_witness(vin.get("txinwitness", ""))
    if witness:
        # P2WPKH and P2SH-P2WPKH: the pubkey is the last
        # witness item, and only in compressed form
        last = witness[-1]
        if len(last) == 33 and last[0] in (2, 3):
            return _decompress(last)
    return None


def summed_input_pubkey(vins) -> object:
    """A: the plain sum of the input pubkeys. Only
    taproot inputs need care - their key enters through
    the even-Y lift of the output key, the only form the
    receiver can reconstruct."""
    total = None
    for vin in vins:
        pt = input_pubkey_point(vin)
        if pt is None:
            continue
        total = pt if total is None else point_add(total, pt)
    return total


def input_private_key_sum(vins) -> int:
    """a_sum: the plain sum of the input private keys,
    except that a taproot input's (tweaked) key is
    negated when its output key has odd Y - the lift the
    receiver performs is even-Y, and a_sum * G must
    equal A exactly."""
    total = 0
    for vin in vins:
        pt = input_pubkey_point(vin)
        if pt is None:
            continue
        a = int(vin["private_key"], 16)
        raw = point_mul_fast(a)
        if raw == pt:
            total += a
        elif raw == _neg(pt):
            total += N - a
        else:
            raise ValueError("private key does not match input pubkey")
    return total % N


def smallest_outpoint(vins) -> bytes:
    outs = []
    for vin in vins:
        txid = bytes.fromhex(vin["txid"])[::-1]
        outs.append(txid + vin["vout"].to_bytes(4, "little"))
    return min(outs)


def input_hash(vins, a_point) -> bytes:
    return _tagged("BIP0352/Inputs",
                   smallest_outpoint(vins) + _ser_p(a_point))


def shared_secret_sender(a_sum: int, b_scan_point,
                         in_hash: bytes):
    """S = (input_hash * a_sum) * B_scan."""
    scalar = int.from_bytes(in_hash, "big") % N * a_sum % N
    return point_mul_fast(scalar, b_scan_point)


def shared_secret_receiver(b_scan: int, a_point, in_hash: bytes):
    """S = b_scan * (input_hash * A) - the same point."""
    tweak_point = point_mul_fast(
        int.from_bytes(in_hash, "big") % N, a_point)
    return point_mul_fast(b_scan, tweak_point)


def output_key(b_spend_point, shared_secret_point, k: int):
    """(P_k, t_k) for the k-th output to one scan group."""
    t = int.from_bytes(_tagged(
        "BIP0352/SharedSecret",
        _ser_p(shared_secret_point) + k.to_bytes(4, "big")),
        "big") % N
    return point_add(b_spend_point, point_mul_fast(t)), t


def label_scalar(b_scan: int, m: int) -> int:
    """The BIP0352 label tweak for label index m."""
    return int.from_bytes(_tagged(
        "BIP0352/Label",
        b_scan.to_bytes(32, "big") + m.to_bytes(4, "big")),
        "big") % N


def _from5bit(values):
    """5-bit to 8-bit regrouping that tolerates the zero
    padding of a bech32 payload (the segwit helper rejects
    any leftover bits, which addresses legitimately have)."""
    acc, bits, out = 0, 0, []
    for v in values:
        acc = (acc << 5) | v
        bits += 5
        while bits >= 8:
            bits -= 8
            out.append((acc >> bits) & 0xFF)
    return out


def decode_sp_address(address: str):
    """Returns (scan_point, spend_point) from an sp1...
    address (bech32m, version 0)."""
    if not (address.startswith("sp1") or address.startswith("tsp1")):
        raise ValueError("not a silent payment address")
    hrp = "sp" if address.startswith("sp1") else "tsp"
    data = address[len(hrp) + 1:]
    # bech32m decode via the lab's bech32 helpers
    from platforms.recovery_workbench.segwit import _hrp_expand, _polymod
    values = []
    charset = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"
    for ch in data:
        values.append(charset.index(ch))
    if _polymod(_hrp_expand(hrp) + values) != 0x2bc830a3:
        raise ValueError("bech32m checksum mismatch")
    if values[0] != 0:
        raise ValueError("unsupported silent payment version")
    payload = bytes(_from5bit(values[1:-6]))
    scan = _decompress(payload[0:33])
    spend = _decompress(payload[33:66])
    return scan, spend


def encode_sp_address(scan_point, spend_point, testnet=False) -> str:
    payload = _ser_p(scan_point) + _ser_p(spend_point)
    data5 = [0] + _convertbits(list(payload), 8, 5, True)
    return bech32_encode("tsp" if testnet else "sp", data5,
                         spec="bech32m")


def send(vins, recipients) -> dict:
    """recipients: list of silent payment addresses.
    Recipients sharing one scan key form a group; the
    output counter k increments inside the group.
    Returns {address: [P_k x-only hex]} plus the shared
    secret per group, following the test-vector shape."""
    a_sum = input_private_key_sum(vins)
    a_point = summed_input_pubkey(vins)
    if a_point is None or a_sum == 0:
        # no valid inputs, or the keys cancel: BIP352
        # senders generate no outputs at all
        return {"outputs": {}, "shared_secrets": [],
                "input_hash": None}
    in_hash = input_hash(vins, a_point)
    groups = {}
    order = []
    for address in recipients:
        b_scan, b_spend = decode_sp_address(address)
        key = _ser_p(b_scan)
        if key not in groups:
            groups[key] = (b_scan, [])
            order.append(key)
        groups[key][1].append((address, b_spend))
    if any(len(groups[key][1]) > 2323 for key in order):
        # per-group recipient limit (K_max) exceeded
        return {"outputs": {}, "shared_secrets": [],
                "input_hash": in_hash.hex()}
    outputs, secrets = {}, []
    for key in order:
        b_scan, members = groups[key]
        secret = shared_secret_sender(a_sum, b_scan, in_hash)
        secrets.append(_ser_p(secret).hex())
        for k, (address, b_spend) in enumerate(members):
            p_k, _t = output_key(b_spend, secret, k)
            outputs.setdefault(address, []).append(
                p_k[0].to_bytes(32, "big").hex())
    return {"outputs": outputs, "shared_secrets": secrets,
            "input_hash": in_hash.hex()}


def silent_payments_demo() -> dict:
    """A synthetic end-to-end round trip: two P2PKH-style
    inputs pay a silent payment address; the receiver's
    scan finds the output and the tweak."""
    from labcore.crypto import hash160
    b_scan = 12345678901234567890
    b_spend = 98765432109876543210
    B_scan, B_spend = point_mul_fast(b_scan), point_mul_fast(b_spend)
    address = encode_sp_address(B_scan, B_spend)
    vins = []
    for i, a in enumerate((111111, 222222)):
        pub = _ser_p(point_mul_fast(a))
        spk = "76a914" + hash160(pub).hex() + "88ac"
        sig = bytes([0x47]) + b"\x30" * 71 + bytes([len(pub)]) + pub
        vins.append({"txid": f"{i+1:064x}", "vout": 0,
                     "scriptSig": sig.hex(), "txinwitness": "",
                     "prevout": {"scriptPubKey": {"hex": spk}},
                     "private_key": f"{a:064x}"})
    sent = send(vins, [address])
    out_x = int(sent["outputs"][address][0], 16)
    found = scan(b_scan, B_spend, vins, [out_x])
    return {"address": address,
            "output_x": sent["outputs"][address][0],
            "scan_found": len(found) == 1 and found[0][0] == 0}


def scan(b_scan: int, b_spend_point, vins, output_xs,
         labels: dict = None, max_k: int = 8) -> list:
    """Receiver side: returns [(output_index, k, tweak)]
    for outputs belonging to the (scan, spend) pair.
    `labels` maps serP(label * G) hex -> label scalar,
    for labeled spend keys."""
    a_point = summed_input_pubkey(vins)
    in_hash = input_hash(vins, a_point)
    secret = shared_secret_receiver(b_scan, a_point, in_hash)
    remaining = dict(enumerate(output_xs))
    found = []
    k = 0
    while remaining and k < max_k and len(found) < 2323:
        p_k, t = output_key(b_spend_point, secret, k)
        hit = None
        for idx, x in remaining.items():
            if p_k[0] == x:
                hit = (idx, k, t)
                break
            if labels:
                out_pt = _lift_x(x)
                for cand in (point_add(out_pt, _neg(p_k)),
                             point_add(_neg(out_pt), _neg(p_k))):
                    if _ser_p(cand).hex() in labels:
                        hit = (idx, k,
                               (t + labels[_ser_p(cand).hex()]) % N)
                        break
            if hit:
                break
        if hit:
            found.append(hit)
            del remaining[hit[0]]
        k += 1
    return found
