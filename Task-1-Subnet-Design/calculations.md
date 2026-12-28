# Task 1 – Subnet Design

## 1. Given Network

- Network block: `10.44.20.0/24`
- Total addresses: 256
- Allocation method: Variable Length Subnet Masking (VLSM)

## 2. Requirements

| Group | Required Hosts |
|---|---:|
| Training | 60 |
| Staff | 28 |
| Services | 12 |

## 3. Subnet Calculations

Formula:

`2^h - 2 >= Required Hosts`

**Training**

- Required hosts: 60
- Calculation: 2^6 - 2 = 62
- Block size: 64 addresses
- CIDR: /26
- Subnet mask: 255.255.255.192

**Staff**

- Required hosts: 28
- Calculation: 2^5 - 2 = 30
- Block size: 32 addresses
- CIDR: /27
- Subnet mask: 255.255.255.224

**Services**

- Required hosts: 12
- Calculation: 2^4 - 2 = 14
- Block size: 16 addresses
- CIDR: /28
- Subnet mask: 255.255.255.240

## 4. Allocation Order

Subnets were allocated from largest to smallest, starting at the lowest available address.

1. Training: 10.44.20.0/26
2. Staff: 10.44.20.64/27
3. Services: 10.44.20.96/28

## 5. Remaining Address Range

- First unallocated address: 10.44.20.112
- Last unallocated address: 10.44.20.255
- Remaining addresses: 144

## 6. Verification

- All subnet allocations are non-overlapping.
- Each subnet provides sufficient usable addresses.
- All allocations are within 10.44.20.0/24.
- The allocation follows the largest-first rule.

**Result:** Three non-overlapping subnets were successfully allocated using VLSM.
