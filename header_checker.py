# 1. Kiran kayan aiki
import requests

# 2. Karɓar adireshin shafi
url = input("Rubuta adireshin shafi (misali https://nmap.org): ").strip()
if not url.startswith("http"):
  url = "https://" + url

print(f"\n[*] Ana binciken tsaron {url}...\n")

# 3. Kare kuskure (try/except) da tura saƙo
try:
  amsa = requests.get(url, timeout=5)
  headers = amsa.headers

  # Nuna irin manhajar da ke kan shafin
  server = headers.get("Server", "An ɓoye sunan Server")
  print(f"[+] Nau'in Server: {server}")

  # 4. Jerin matakan tsaro da za a duba (List)
  tsaro = ["X-Frame-Options", "Content-Security-Policy", "Strict-Transport-Security"]

  # 5. Maimaita bincike (Loop) da yanke shawara (if/else)
  for doka in tsaro:
    if doka in headers:
      print(f"[+] YANA DA TSARO: {doka}")
    else:
      print(f"[-] RAUNI (Babu shi): {doka}")

except Exception as e:
  print(f"[!] Matsalar haɗi: {e}")
