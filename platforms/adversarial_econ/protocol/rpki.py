"""RPKI route origin validation: who may announce a prefix.

Route Origin Authorizations (ROAs) are signed
statements: AS X may originate prefix P up to length
L. Routers classify announcements Valid, Invalid
(covered by a ROA but not authorized - hijack
signature), or NotFound. Dropping Invalid routes is
the deployment that blunts BGP hijacks.
"""
import ipaddress


class ROA:
    def __init__(self, prefix: str, max_length: int,
                 asn: int):
        self.network = ipaddress.ip_network(prefix)
        self.max_length = max_length
        self.asn = asn


def validate(roas: list, prefix: str, asn: int) -> str:
    announced = ipaddress.ip_network(prefix)
    covering = [r for r in roas
                if announced.subnet_of(r.network)]
    if not covering:
        return "NotFound"
    for roa in covering:
        if (roa.asn == asn
                and announced.prefixlen <= roa.max_length):
            return "Valid"
    return "Invalid"


def rpki_demo() -> dict:
    roas = [ROA("192.0.2.0/24", 24, 64496),
            ROA("198.51.100.0/22", 24, 64497)]
    return {
        "legitimate": validate(roas, "192.0.2.0/24", 64496),
        "hijack": validate(roas, "192.0.2.0/24", 64500),
        "more_specific_hijack":
            validate(roas, "192.0.2.128/25", 64496),
        "uncovered": validate(roas, "203.0.113.0/24", 64496),
        "subprefix_within_maxlen":
            validate(roas, "198.51.101.0/24", 64497),
    }
