import hashlib

target_hash = "827ccb0eea8a706c4c34a16891f84e7b"
wordlist = ["1234", "admin", "password", "12345", "kano123"]

for word in wordlist:
    hashed = hashlib.md5(word.encode()).hexdigest()
    if hashed == target_hash:
        print(f"[NASARA!] An gano Password din: {word}")
        break
