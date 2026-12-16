import hashlib

target_hash = "e10adc3949ba59abbe56e057f20f883e"
kalmomi = ["admin", "password", "12345", "123456", "salisu", "qwerty"]

print(f"[*] Ana karya Hash: {target_hash}\n")

for kalma in kalmomi:
  gwaji = hashlib.md5(kalma.encode()).hexdigest()
  if gwaji == target_hash:
    print(f"[+] AN KARYA SHI! Kalmar sirrin ita ce: {kalma}")
    break
  else:
    print(f"[-] An gwada '{kalma}' -> Bai yi daidai ba")
