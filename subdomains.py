import socket

domain = input("Rubuta sunan babban shafi (misali nmap.org): ").strip()
rassan_shafi = ["www", "scanme", "mail", "admin", "dev", "test", "blog", "api", "vpn"]

print(f"\n[*] Ana neman Subdomains na {domain}...\n")

for reshe in rassan_shafi:
    subdomain = f"{reshe}.{domain}"
    try:
        ip = socket.gethostbyname(subdomain)
        print(f"[+] AN GANO: {subdomain}  -->  ({ip})")
    except socket.gaierror:
        pass

print("\n[*] An kammala binciken Subdomains!")
