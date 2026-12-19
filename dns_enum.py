#!/usr/bin/env python3
import requests

def query_dns(domain, record_type):
    base = "https://dns.google"
    path = "/resolve"
    params = {"name": domain, "type": record_type}
    try:
        res = requests.get(base + path, params=params, timeout=8).json()
        answers = res.get("Answer", [])
        return [ans.get("data") for ans in answers]
    except Exception as e:
        return [f"Error: {e}"]

def main():
    print("="*55)
    print("   REDTEAM DNS & EMAIL SECURITY RECON AUDITOR")
    print("="*55)
    domain = input("\n[+] Shigar da Domain (misali hackerone.com): ").strip()
    if not domain:
        return

    record_types = ["A", "AAAA", "MX", "NS", "TXT"]
    print(f"\n[*] Ana tattara bayanan DNS na: {domain}\n")

    for rtype in record_types:
        results = query_dns(domain, rtype)
        print(f"[{rtype} Records]")
        if results:
            for item in results:
                print(f"  -> {item}")
        else:
            print("  -> Babu bayani")
        print("-" * 40)

    txt_records = query_dns(domain, "TXT")
    dmarc_records = query_dns(f"_dmarc.{domain}", "TXT")
    
    has_spf = any("v=spf1" in str(r).lower() for r in txt_records)
    has_dmarc = any("v=dmarc1" in str(r).lower() for r in dmarc_records)

    print("\n[🛡️ EMAIL SPOOFING SECURITY AUDIT]")
    print(f"  -> SPF Protection:   {'[✅ AKWAI]' if has_spf else '[⚠️ BABU - Hadarin Spoofing!]'}")
    print(f"  -> DMARC Protection: {'[✅ AKWAI]' if has_dmarc else '[⚠️ BABU - Hadarin Phishing!]'}")

if __name__ == "__main__":
    main()
