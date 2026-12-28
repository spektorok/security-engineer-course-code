"""When the address can be any: look where the name leads and let only public addresses through.

  python3 is_public.py
After the check connect to the address you have checked, not to the name: next time the name may lead elsewhere.
Use a fresh Python: the list of internal addresses inside it is updated."""
import ipaddress
import socket

# an internal address can hide inside these: an IPv4 address in an IPv6 one, and a small service block
TRICKY = [ipaddress.ip_network(net) for net in ("64:ff9b::/96", "2002::/16", "192.0.0.0/24")]


def is_open(address):
    """True for an ordinary address of the open internet."""
    ip = ipaddress.ip_address(address)
    return ip.is_global and not ip.is_multicast and not any(ip in net for net in TRICKY)


def public_address(host):
    """Returns a public IP address of the host, or None if at least one of its addresses is internal."""
    found = {item[4][0].split("%")[0] for item in socket.getaddrinfo(host, 80, type=socket.SOCK_STREAM)}
    if all(is_open(address) for address in found):
        return sorted(found)[0]
    return None


if __name__ == "__main__":
    for host in ("1.1.1.1", "127.0.0.1", "2130706433", "localhost", "10.0.0.5", "192.168.1.1", "169.254.169.254",
                 "224.0.0.1", "::1", "64:ff9b::7f00:1"):
        print(f"{host:16}", public_address(host) or "internal, we do not go")
