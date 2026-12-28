import ipaddress

# Allocated subnets
subnets = [
    ipaddress.ip_network("10.44.20.0/26"),
    ipaddress.ip_network("10.44.20.64/27"),
    ipaddress.ip_network("10.44.20.96/28")
]

required_hosts = [60, 28, 12]
groups = ["Training", "Staff", "Services"]

print("NORTHSTAR SUBNET VERIFICATION")
print("-" * 45)

for group, network, required in zip(groups, subnets, required_hosts):
    usable = network.num_addresses - 2

    print(f"\nGroup: {group}")
    print(f"Network: {network}")
    print(f"Subnet Mask: {network.netmask}")
    print(f"First Host: {network.network_address + 1}")
    print(f"Last Host: {network.broadcast_address - 1}")
    print(f"Broadcast: {network.broadcast_address}")
    print(f"Usable Addresses: {usable}")
    print(f"Required Addresses: {required}")
    print(f"Capacity Check: {'PASS' if usable >= required else 'FAIL'}")

# Check subnet overlaps
overlap = any(
    a.overlaps(b)
    for i, a in enumerate(subnets)
    for b in subnets[i + 1:]
)

print("\nOverlap Check:", "FAIL" if overlap else "PASS")

# Calculate remaining addresses
remaining = 256 - sum(net.num_addresses for net in subnets)

print("Remaining Addresses:", remaining)
print("Remaining Range: 10.44.20.112 - 10.44.20.255")
