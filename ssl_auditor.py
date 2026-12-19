#!/usr/bin/env python3
import ssl
import socket
from datetime import datetime

def audit_ssl(hostname, port=443):
    """Yana binciken takardar shaidar SSL/TLS da ranar karewarta."""
    context = ssl.create_default_context()
    try:
        with socket.create_connection((hostname, port), timeout=8) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()
                cipher = ssock.cipher()
                version = ssock.version()

                subject = dict(x[0] for x in cert.get("subject", []))
                issuer = dict(x[0] for x in cert.get("issuer", []))
                not_after = cert.get("notAfter")

                expire_date = datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z")
                days_left = (expire_date - datetime.utcnow()).days

                print("\n" + "=" * 55)
                print(f"   SSL/TLS SECURITY REPORT: {hostname}")
                print("=" * 55)
                print(f"[+] Issued To (Common Name): {subject.get('commonName')}")
                print(f"[+] Issued By (CA):          {issuer.get('organizationName')}")
                print(f"[+] TLS Protocol Version:    {version}")
                print(f"[+] Encryption Cipher:       {cipher[0]} ({cipher[2]} bits)")
                print(f"[+] Expires On:              {not_after} (Saura kwanaki {days_left})")

                if version in ["TLSv1", "TLSv1.1"]:
                    print("\n[🚨 WARNING] Server tana amfani da tsohon TLS mai rauni!")
                elif days_left < 15:
                    print("\n[⚠️ WARNING] Takardar SSL ta kusa karewa!")
                else:
                    print("\n[✅ SAFE] Tsaron SSL/TLS yana da inganci sosai.")

    except Exception as e:
        print(f"\n[!] Kuskuren binciken SSL: {e}")

def main():
    print("=" * 55)
    print("      REDTEAM SSL/TLS CERTIFICATE AUDITOR")
    print("=" * 55)
    target = input("\n[+] Shigar da Domain (misali github.com): ").strip()
    if target:
        target = target.replace("https://", "").replace("http://", "").split("/")[0]
        audit_ssl(target)

if __name__ == "__main__":
    main()
