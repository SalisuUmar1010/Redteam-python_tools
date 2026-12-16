import urllib.request

target = "http://nmap.org"
folders = ["admin", "login", "images", "shared", "backup"]

print("Ana neman boyayyun shafuka a:", target)

for folder in folders:
    url = f"{target}/{folder}"
    try:
        res = urllib.request.urlopen(url, timeout=3)
        print(f"[200 OK] An gano shafi: {url}")
    except Exception:
        print(f"[404] Babu: {url}")
