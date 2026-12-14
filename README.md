# Subnet calculator

A small Python tool that shows the mask, network, broadcast and usable host range for an IPv4 address.

## Run it

Needs Python 3. No extra packages.

```
python subnet.py 192.168.1.10/26
```

## Example output

```
Address      192.168.1.10
Mask         255.255.255.192
Network      192.168.1.0
Broadcast    192.168.1.63
First host   192.168.1.1
Last host    192.168.1.62
Usable hosts 62
```

## What it covers

- Normal subnets, plus /31 and /32
- A clear message for invalid input
