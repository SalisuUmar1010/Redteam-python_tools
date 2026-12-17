# Jerin IP da aka haramta (Blacklist) da Ports da aka rufe
blocked_ips = ["45.33.32.156", "10.0.0.99"]
allowed_ports = [80, 443]

print("=== TSARIN FIREWALL NA KAMFANI ===")
ip = input("Rubuta IP Address ɗin da ke neman shiga: ").strip()
port = int(input("Rubuta lambar Port ɗin da yake nema (misali 22, 80, 443): "))

print("\n[*] Firewall tana binciken dokoki...\n")

if ip in blocked_ips:
    print(f"[X] AN TOSHE (BLOCKED): IP {ip} yana cikin jerin masu laifi!")
elif port not in allowed_ports:
    print(f"[X] AN TOSHE (BLOCKED): Port {port} yana a rufe a kan Firewall!")
else:
    print(f"[+] AN BADA IZINI (ALLOWED): Saƙo daga {ip} zuwa Port {port} ya wuce!")
