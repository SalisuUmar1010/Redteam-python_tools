# 1. Kiran kayan aikin kunna umarnin Linux (subprocess)
import subprocess

target = input("Rubuta IP ko shafin da Nmap zai bincika (misali scanme.nmap.org): ").strip()

print(f"\n[*] Python tana kunna Nmap a kan {target}...\n")

# 2. Kunna Nmap a ɓoye da karɓo sakamakon
umarni = ["nmap", "-F", target]
sakamako = subprocess.run(umarni, capture_output=True, text=True)

# 3. Tace layukan da ke da kalmar 'open' kawai
for layi in sakamako.stdout.splitlines():
    if "open" in layi:
        print(f"[+] AN GANO: {layi}")
