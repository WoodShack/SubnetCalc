import ipaddress


def get_ip_class(ip_address):
    first_octet = int(str(ip_address).split(".")[0])
    if 1 <= first_octet <= 126:
        return "A"
    if 128 <= first_octet <= 191:
        return "B"
    if 192 <= first_octet <= 223:
        return "C"
    if 224 <= first_octet <= 239:
        return "D (Multicast)"
    if 240 <= first_octet <= 255:
        return "E (Reserved)"
    return "Unknown"


def to_binary_octets(ip_address):
    octets = str(ip_address).split(".")
    return ".".join(format(int(octet), "08b") for octet in octets)


def calculate_subnet(ip_string, prefix):
    network = ipaddress.IPv4Network(f"{ip_string}/{prefix}", strict=False)
    address = ipaddress.IPv4Address(ip_string)

    total_addresses = network.num_addresses
    if prefix >= 31:
        usable_hosts = total_addresses
        first_usable = str(network.network_address)
        last_usable = str(network.broadcast_address)
    else:
        usable_hosts = total_addresses - 2
        first_usable = str(list(network.hosts())[0])
        last_usable = str(list(network.hosts())[-1])

    result = {
        "input_ip": ip_string,
        "prefix": prefix,
        "network_address": str(network.network_address),
        "broadcast_address": str(network.broadcast_address),
        "subnet_mask": str(network.netmask),
        "wildcard_mask": str(network.hostmask),
        "ip_class": get_ip_class(address),
        "total_addresses": total_addresses,
        "usable_hosts": usable_hosts,
        "first_usable": first_usable,
        "last_usable": last_usable,
        "binary_ip": to_binary_octets(address),
        "binary_mask": to_binary_octets(network.netmask),
        "binary_network": to_binary_octets(network.network_address),
        "binary_broadcast": to_binary_octets(network.broadcast_address),
        "is_private": address.is_private,
    }
    return result
