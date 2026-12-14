"""Subnet calculator: python subnet.py 192.168.1.10/26"""
import ipaddress
import sys


def describe(cidr):
    """Return the subnet details for an IPv4 address such as 10.0.0.5/24."""
    iface = ipaddress.IPv4Interface(cidr)
    net = iface.network
    if net.prefixlen >= 31:  # point-to-point and single host: every address is usable
        first, last, usable = net[0], net[-1], net.num_addresses
    else:
        first, last, usable = net[1], net[-2], net.num_addresses - 2
    return {
        "Address": iface.ip,
        "Mask": net.netmask,
        "Network": net.network_address,
        "Broadcast": net.broadcast_address if net.prefixlen < 31 else "none",
        "First host": first,
        "Last host": last,
        "Usable hosts": usable,
    }


def main():
    cidr = sys.argv[1] if len(sys.argv) > 1 else input("Address/prefix (e.g. 192.168.1.10/26): ")
    try:
        result = describe(cidr.strip())
    except ValueError:
        sys.exit("That is not a valid IPv4 address and prefix. Try 192.168.1.10/26.")
    for name, value in result.items():
        print(f"{name:<13}{value}")


if __name__ == "__main__":
    main()
