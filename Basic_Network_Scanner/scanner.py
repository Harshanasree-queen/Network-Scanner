import socket
from typing import List, Dict

def scan_tcp_ports(ip: str, ports: List[int]) -> Dict[int, str]:
    result = {}
    for port in ports:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            try:
                s.connect((ip, port))
                result[port] = "Open"
            except:
                result[port] = "Closed"
    return result

