import os
import platform
import datetime
import psutil
import socket

def get_system_info():
    """Returns system information as a dictionary."""
    boot_time = datetime.datetime.fromtimestamp(psutil.boot_time())
    return {
        "username": os.environ.get('USER'),
        "hostname": platform.node(),
        "os": platform.system(),
        "os_version": platform.mac_ver()[0],
        "uptime": str(datetime.datetime.now() - boot_time).split(".")[0]
    }
def check_open_ports():
    """Check common ports and return their status."""
    ports = {
        22: "SSH",
        80: "HTTP",
        443: "HTTPS",
        3306: "MySQL",
        8080: "HTTP Alt"
    }
    results = {}
    for port, service in ports.items():
        s = socket.socket()
        result = s.connect_ex(('localhost', port))
        s.close()
        results[f"{port}/{service}"] = "OPEN" if result == 0 else "CLOSED"  # ← هنا
    return results
def generate_report():
    """Generate a security audit report."""
    info = get_system_info()
    ports = check_open_ports()
    
    print("=============================")
    print("   SECURITY AUDIT REPORT")
    print("=============================")
    print(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d')}")
    print(f"Username: {info['username']}")
    print(f"Hostname: {info['hostname']}")
    print(f"OS: {info['os']} {info['os_version']}")
    print(f"Uptime: {info['uptime']}")
    print("\n--- Port Status ---")
    for port, status in ports.items():
        icon = "⚠️ " if status == "OPEN" else "✅"
        print(f"{port}: {icon} {status}")
    print("=============================")

if __name__ == "__main__":
    generate_report()