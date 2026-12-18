#!/usr/bin/env python3
import requests

def scan_cors(url):
    if not url.startswith("http"):
        url = "https://" + url

    evil_origin = "https://evil-attacker.com"
    headers = {"Origin": evil_origin}

    print(f"\n[*] Ana binciken CORS a kan: {url}")
    try:
        res = requests.get(url, headers=headers, timeout=10)
        acao = res.headers.get("Access-Control-Allow-Origin")
        acac = res.headers.get("Access-Control-Allow-Credentials")

        print(f"[+] Access-Control-Allow-Origin: {acao}")
        print(f"[+] Access-Control-Allow-Credentials: {acac}")

        if acao == evil_origin:
            if acac and acac.lower() == "true":
                print("\n[🚨 CRITICAL VULNERABILITY!]")
                print("Server yana yarda da kowane Origin tare da Credentials (Cookies/Tokens)!")
                print("Dan kutse zai iya satar bayanan masu amfani da wannan shafin!")
            else:
                print("\n[⚠️ MEDIUM RISK] Server yana nuna Origin din da aka aiko masa.")
        elif acao == "*":
            print("\n[ℹ️ INFO] Server yana amfani da Wildcard (*) - jama'a na iya karanta bayanan.")
        else:
            print("\n[✅ SAFE] Ba a ga raunin CORS mai hadari ba.")
    except Exception as e:
        print(f"[!] Kuskure wajen bincike: {e}")

if __name__ == "__main__":
    print("="*50)
    print("      REDTEAM CORS VULNERABILITY SCANNER")
    print("="*50)
    target = input("\n[+] Shigar da URL (misali https://example.com): ").strip()
    if target:
        scan_cors(target)
