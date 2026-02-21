import nmap
import sys
from datetime import datetime

def scan_target(target, scan_type):
    scanner = nmap.PortScanner()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n{'='*50}")
    print(f"Port Scanner")
    print(f"{'='*50}")
    print(f"Target   : {target}")
    print(f"Scan Type: {scan_type}")
    print(f"Time     : {timestamp}")
    if scan_type == "1":
        print("[*] Running Basic Scan (Top 1000 ports)...")
        scanner.scan(target, arguments="-F")
    elif scan_type == "2":
        print("[*] Running Service Version Scan...")
        scanner.scan(target, arguments="-sV")
    elif scan_type == "3":
        print("[*] Running Full Port Scan (All 65535 ports)...")
        scanner.scan(target, arguments="-p-")
    else:
        print("[-] Invalid scan type selected.")
        return
    if target not in scanner.all_hosts():
        print(f"[-] Host {target} appears to be down or unreachable.")
        return
    host = scanner[target]
    print(f"[+] Host Status : {host.state()}")
    print(f"[+] IP Address  : {target}\n")
    for protocol in host.all_protocols():
        print(f"Protocol: {protocol.upper()}")
        print(f"{'-'*40}")
        ports = sorted(host[protocol].keys())
        for port in ports:
            port_info = host[protocol][port]
            state   = port_info["state"]
            service = port_info["name"]
            version = port_info.get("version", "")
            if version:
                print(f"  Port {port:<6} | {state:<10} | {service} {version}")
            else:
                print(f"  Port {port:<6} | {state:<10} | {service}")
    print(f"\n[*] Scan complete.")

def main():
    target = input("\nEnter target IP or hostname: ").strip()
    if not target:
        print("[-] No target entered. Exiting.")
        sys.exit(1)
    print("\nSelect scan type:")
    print("  1 - Basic Scan (fast, top 1000 ports)")
    print("  2 - Service Version Scan (detect what's running)")
    print("  3 - Full Scan (all 65535 ports, slow)")
    scan_type = input("\nEnter choice (1/2/3): ").strip()
    scan_target(target, scan_type)

if __name__ == "__main__":
    main()