print("=== KWAİKWAYON LINUX PRIVILEGE ESCALATION ===")
print("[*] Matsayinka a yanzu: user (Ƙaramin Ma'aikaci)")
print("[*] An gano Cron Job na Root yana kunna fayil: /opt/backup.sh")

izini = input("\nShin kowa zai iya gyara /opt/backup.sh? (eh/aa): ").strip().lower()

if izini == "eh":
    print("\n[!] AN SAMU RAUNI (Writable Cron Script)!")
    print("[*] Hacker ya sanya umarnin ba da izinin Root a cikin backup.sh...")
    print("[+] NASARA! Bayan minti 1, Root ya kunna fayil ɗin -> Yanzu kai ne ROOT (#)!")
else:
    print("\n[-] BABU RAUNI: Root kaɗai ke da ikon gyara fayil ɗin.")
