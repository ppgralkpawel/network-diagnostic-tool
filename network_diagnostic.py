import socket
import subprocess
import platform
from datetime import datetime


def ping_host(host):
    system = platform.system().lower()

    if system == "windows":
        command = ["ping", "-n", "4", host]
    else:
        command = ["ping", "-c", "4", host]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            return "OK"
        else:
            return "FAILED"

    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def check_dns(domain):
    try:
        ip_address = socket.gethostbyname(domain)
        return ip_address
    except socket.gaierror:
        return "DNS ERROR"


def save_report(results):
    file_name = "network_report.txt"

    with open(file_name, "w", encoding="utf-8") as file:
        file.write("NETWORK DIAGNOSTIC REPORT\n")
        file.write("=========================\n")
        file.write(f"Generated: {datetime.now()}\n\n")

        for line in results:
            file.write(line + "\n")

    print(f"\nReport saved to: {file_name}")


def main():
    print("=== NETWORK DIAGNOSTIC TOOL ===\n")

    results = []

    hosts = [
        "8.8.8.8",
        "1.1.1.1",
        "google.com",
        "github.com"
    ]

    for host in hosts:
        ping_result = ping_host(host)
        result_line = f"Ping {host}: {ping_result}"
        print(result_line)
        results.append(result_line)

    print("\nDNS checks:")
    results.append("\nDNS checks:")

    domains = [
        "google.com",
        "github.com",
        "microsoft.com"
    ]

    for domain in domains:
        dns_result = check_dns(domain)
        result_line = f"{domain} -> {dns_result}"
        print(result_line)
        results.append(result_line)

    save_report(results)


if __name__ == "__main__":
    main()