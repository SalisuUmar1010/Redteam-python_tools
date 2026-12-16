from concurrent.futures import ThreadPoolExecutor
import requests

target = input("Rubuta adireshin shafin (misali https://nmap.org): ").strip(
    "/"
)
if not target.startswith("http"):
  target = "https://" + target

try:
  with open("wordlist.txt", "r") as file:
    # Ɗauki kalmomi 100 na farko don gwaji mai sauri
    shafuka = file.read().splitlines()[:100]
except FileNotFoundError:
  print("[!] Ba a samu wordlist.txt ba, za a yi amfani da na gwaji...")
  shafuka = ["book", "docs", "admin", "login", "download", "api"]

print(f"\n[*] Ana binciken shafuka {len(shafuka)} a kan {target}...\n")

def duba_shafi(shafi):
  url = f"{target}/{shafi}/"
  try:
    amsa = requests.get(url, timeout=4)
    if amsa.status_code == 200:
      print(f"[+] AN GANO (200): {url}")
    elif amsa.status_code == 403:
      print(f"[!] AN HANA SHIGA (403): {url}")
  except:
    pass

with ThreadPoolExecutor(max_workers=20) as executor:
  executor.map(duba_shafi, shafuka)

print("\n[*] An kammala bincike!")
