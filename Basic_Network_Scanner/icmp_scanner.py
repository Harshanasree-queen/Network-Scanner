# icmp_scanner.py
import subprocess
from typing import List

def icmp_ping(host: str) -> bool:
    try:
        output = subprocess.run(["ping", "-c", "1", "-W", "1", host],
                                stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL)
        return output.returncode == 0
    except Exception:
        return False

def scan_icmp_hosts(ip_list: List[str]) -> List[str]:
    alive = []
    for ip in ip_list:
        if icmp_ping(ip):
            alive.append(ip)
    return alive
