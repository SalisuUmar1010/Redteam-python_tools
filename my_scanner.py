import socket

target = input("Rubuta sunan shafin gwaji (misali nmap.org): ")
ports = [21, 22, 80, 443]

print("\nAna binciken:", target)

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(3)
    if s.connect_ex((target, port)) == 0:
        if port == 22:
            print(f"[OPEN] Port {port} (SSH) -> Gwada Brute-Force!")
        elif port == 80:
            print(f"[OPEN] Port {port} (HTTP) -> Gwada SQL Injection / XSS!")
        elif port == 443:
            print(f"[OPEN] Port {port} (HTTPS) -> Binciki Subdomains!")
        else:
            print(f"[OPEN] Port {port} tana a bude!")
    s.close()
