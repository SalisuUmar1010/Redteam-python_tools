import socket
import ssl

domain = input("Rubuta sunan shafi (misali nmap.org): ").strip()
context = ssl.create_default_context()

try:
  with socket.create_connection((domain, 443), timeout=5) as sock:
    with context.wrap_socket(sock, server_hostname=domain) as ssock:
      cert = ssock.getpeercert()
      print(f"\n[+] Shafin {domain} yana da cikakken tsaron HTTPS (SSL)!")
      print(f"[*] Kamfanin da ya ba da shaidar: {cert['issuer'][1][0][1]}")
      print(f"[*] Ranar da shaidar za ta ƙare: {cert['notAfter']}")
except Exception as e:
  print(f"\n[!] GARGADI: Shafin {domain} yana da matsalar tsaron SSL: {e}")
