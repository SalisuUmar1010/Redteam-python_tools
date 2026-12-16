import hashlib

captured_handshake = "e807f1fcf82d132f9bb018ca6738a19f"
wifi_wordlist = ["starlink", "12345678", "password", "kontagora123", "admin123"]

print("Ana kokarin karya password din Wi-Fi daga Handshake...")

for pwd in wifi_wordlist:
    test_hash = hashlib.md5(pwd.encode()).hexdigest()
    if test_hash == captured_handshake:
        print(f"[NASARA!] An karya Wi-Fi Password din: {pwd}")
        break
