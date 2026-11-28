import socket


def scan_ports(host: str, ports: list[int]) -> list[int]:
    open_ports = []
    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex((host, port))
        if result == 0:
            open_ports.append(port)  # type: ignore
        sock.close()
    return open_ports  # type: ignore


host = "127.0.0.1"
common_ports = [
    20,
    21,
    22,
    23,
    25,
    53,
    67,
    68,
    69,
    80,
    110,
    111,
    119,
    123,
    135,
    137,
    138,
    139,
    143,
    161,
    162,
    179,
    389,
    443,
    445,
    465,
    500,
    514,
    587,
    631,
    636,
    993,
    995,
    1080,
    1194,
    1433,
    1434,
    1521,
    1723,
    1883,
    2049,
    2375,
    2376,
    3000,
    3128,
    3306,
    3389,
    4500,
    5000,
    5060,
    5061,
    5432,
    5672,
    5900,
    5985,
    5986,
    6379,
    6443,
    8000,
    8080,
    8443,
    8883,
    8888,
    9000,
    9090,
    9200,
    9300,
    11211,
    25565,
    27017,
    51820,
]
open_ports = scan_ports(host, common_ports)
print(f"Open ports on {host}: {open_ports}")
