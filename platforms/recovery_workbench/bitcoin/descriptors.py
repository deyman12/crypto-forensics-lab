"""Output script descriptors and the BIP380 checksum.

A seed phrase alone does not say which addresses a
wallet owns - script type and derivation path live
outside it, which is why restored wallets disagree.
Descriptors fix that by naming the whole output
template: wpkh([fingerprint/84h/0h/0h]xpub.../0/*) says
exactly which scripts to watch. The trailing 8-character
checksum is a BCH code over a 96-character input
alphabet arranged in three groups of 32, designed so
single-symbol errors - including case errors - are
always detected. Implemented from BIP380 and verified
against its test vectors.
"""

INPUT_CHARSET = (
    "0123456789()[],'/*abcdefgh@:$%{}"
    "IJKLMNOPQRSTUVWXYZ&+-.;<=>?!^_|~"
    "ijklmnopqrstuvwxyzABCDEFGH`#\"\\ ")
CHECKSUM_CHARSET = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"
GENERATOR = [0xF5DEE51989, 0xA9FDCA3312, 0x1BAB10E32D,
             0x3706B1677A, 0x644D626FFD]


def _polymod(symbols) -> int:
    chk = 1
    for value in symbols:
        top = chk >> 35
        chk = (chk & 0x7FFFFFFFF) << 5 ^ value
        for i in range(5):
            if (top >> i) & 1:
                chk ^= GENERATOR[i]
    return chk


def _expand(text: str):
    groups = []
    symbols = []
    for char in text:
        pos = INPUT_CHARSET.find(char)
        if pos < 0:
            return None
        symbols.append(pos & 31)
        groups.append(pos >> 5)
        if len(groups) == 3:
            symbols.append(groups[0] * 9 + groups[1] * 3
                           + groups[2])
            groups = []
    if len(groups) == 1:
        symbols.append(groups[0])
    elif len(groups) == 2:
        symbols.append(groups[0] * 3 + groups[1])
    return symbols


def checksum_create(descriptor: str) -> str:
    symbols = _expand(descriptor)
    if symbols is None:
        raise ValueError("character outside descriptor set")
    checksum = _polymod(symbols + [0] * 8) ^ 1
    suffix = "".join(
        CHECKSUM_CHARSET[(checksum >> (5 * (7 - i))) & 31]
        for i in range(8))
    return descriptor + "#" + suffix


def checksum_check(descriptor: str) -> bool:
    if len(descriptor) < 9 or descriptor[-9] != "#":
        return False
    if not all(c in CHECKSUM_CHARSET
               for c in descriptor[-8:]):
        return False
    expanded = _expand(descriptor[:-9])
    if expanded is None:
        return False
    symbols = expanded + [CHECKSUM_CHARSET.find(c)
                          for c in descriptor[-8:]]
    return _polymod(symbols) == 1


def descriptors_demo() -> dict:
    # BIP380 test vectors
    valid = checksum_check("raw(deadbeef)#89f8spxm")
    created = checksum_create("raw(deadbeef)")
    payload_error = checksum_check("raw(deedbeef)#89f8spxm")
    # a realistic wpkh descriptor shape
    wpkh = checksum_create(
        "wpkh([d34db33f/84h/0h/0h]"
        "xpub6DJ2dNUysrn5Vt36jHLMkQv5K9eWdhkGzQy"
        "3fKxJ8mQvQvQvQvQvQvQvQvQvQvQvQvQvQvQvQv/0/*)")
    return {
        "spec_vector_valid": valid,
        "spec_vector_created": created,
        "payload_error_detected": not payload_error,
        "wpkh_checksum_ok": checksum_check(wpkh),
        "wpkh_checksum": wpkh[-8:],
        "case_error_detected": not checksum_check(
            created.replace("raw", "rAw")),
    }
