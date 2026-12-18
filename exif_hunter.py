#!/usr/bin/env python3
import os
import re

def extract_metadata(file_path):
    if not os.path.exists(file_path):
        print(f"[!] Ba a sami fayil din ba: {file_path}")
        return

    print(f"\n[*] Ana tona asirin Metadata na: {file_path}")
    print(f"[+] Girman fayil (Size): {os.path.getsize(file_path)} bytes")

    try:
        with open(file_path, "rb") as f:
            data = f.read()

        strings = re.findall(b"[ -~]{5,}", data)
        interesting_keywords = [
            b"Make", b"Model", b"Software", b"DateTime", b"GPS", 
            b"Apple", b"Samsung", b"Xiaomi", b"Tecno", b"Infinix", 
            b"Redmi", b"Android", b"Photoshop", b"Canon", b"Nikon", b"202"
        ]

        found = []
        for s in strings:
            for kw in interesting_keywords:
                if kw.lower() in s.lower() and s not in found:
                    found.append(s)

        print("\n" + "="*50)
        print("   BAYANAN DA AKA GANO A CIKIN FAYIL DIN:")
        print("="*50)
        if found:
            for item in found[:25]:
                print(f" -> {item.decode('utf-8', errors='ignore')}")
        else:
            print("[-] Ba a sami boyayyun bayanan kyamara ba (watakila an goge su).")

    except Exception as e:
        print(f"[!] Kuskure: {e}")

if __name__ == "__main__":
    print("="*50)
    print("      REDTEAM OSINT METADATA & EXIF HUNTER")
    print("="*50)
    path = input("\n[+] Shigar da hanyar hoto ko fayil (misali ~/redteam/toolkit.py): ").strip()
    if path:
        extract_metadata(os.path.expanduser(path))
