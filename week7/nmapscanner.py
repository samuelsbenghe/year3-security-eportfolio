import nmap


def nmap_scan(host: str, port_range: str):  # type: ignore
    nm = nmap.PortScanner()

    try:
        nm.scan(host, port_range, arguments="-sV")  # -sV for service version detection

        for host in nm.all_hosts():
            print(f"Host: {host} ({nm[host].hostname()})")
            print(f"State: {nm[host].state()}")

            for proto in nm[host].all_protocols():
                print(f"Protocol: {proto}")

                lport = nm[host][proto].keys()

                for port in sorted(lport):
                    service = nm[host][proto][port]

                    print(
                        f"Port: {port}\t"
                        f"State: {service['state']}\t"
                        f"Service: {service.get('name', 'unknown')} "
                        f"{service.get('version', '')}"
                    )

    except Exception as e:
        print(f"Error: {e}")


# Example: Scan localhost
nmap_scan("127.0.0.1", "1-1024")
