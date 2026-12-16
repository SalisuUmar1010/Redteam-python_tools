port = input("Rubuta lambar Port (misali 22, 80, ko 443): ")

if port == "22":
    print("[SSH] Za mu iya gwada Brute-Force password!")
elif port == "80":
    print("[HTTP] Ba shi da tsaro! Za mu iya gwada SQL Injection ko XSS.")
elif port == "443":
    print("[HTTPS] Yana da tsaro (Encrypted), mu binciki Subdomains.")
else:
    print("Wannan kofa ce ta daban:", port)
