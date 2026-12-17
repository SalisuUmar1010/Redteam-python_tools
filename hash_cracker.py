import hashlib
import itertools
import string

target_hash = input("Rubuta lambar Hash (MD5, SHA-1, ko SHA-256): ").strip()
tsayi_hash = len(target_hash)

if tsayi_hash == 32:
    naui = "MD5"
elif tsayi_hash == 40:
    naui = "SHA-1"
elif tsayi_hash == 64:
    naui = "SHA-256"
else:
    print("[!] Ba a gane wannan nau'in Hash ba (Dole ya zama haruffa 32, 40, ko 64).")
    exit()

def maida_hash(kalma):
    if naui == "MD5":
        return hashlib.md5(kalma.encode()).hexdigest()
    elif naui == "SHA-1":
        return hashlib.sha1(kalma.encode()).hexdigest()
    elif naui == "SHA-256":
        return hashlib.sha256(kalma.encode()).hexdigest()

print(f"\n[*] An gano nau'in Hash: {naui}")

try:
    with open("wordlist.txt", "r", errors="ignore") as f:
        kalmomi = f.read().splitlines()
except FileNotFoundError:
    kalmomi = ["admin", "password", "123456", "salisu", "qwerty"]

print(f"[*] Mataki na 1: Ana duba kalmomi {len(kalmomi)} daga wordlist...")
for kalma in kalmomi:
    if maida_hash(kalma) == target_hash:
        print(f"[+] AN SAMU A WORDLIST ({naui})! Kalmar ita ce: {kalma}")
        exit()

print("[-] Ba a samu a wordlist ba.")
print("[*] Mataki na 2: An fara Brute-Force (haruffa a-z da lambobi 0-9)...")

haruffa = string.ascii_lowercase + string.digits
for tsayi in range(1, 4):
    for hadi in itertools.product(haruffa, repeat=tsayi):
        gwaji_kalma = "".join(hadi)
        if maida_hash(gwaji_kalma) == target_hash:
            print(f"[+] AN KARYA SHI DA BRUTE-FORCE ({naui})! Kalmar ita ce: {gwaji_kalma}")
            exit()

print("[-] An gama duka matakan biyu ba a samu ba.")
