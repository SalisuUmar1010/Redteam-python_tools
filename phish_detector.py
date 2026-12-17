import re

url = input("Manna link ɗin da kake son bincika: ").strip()
maki_hadari = 0

print("\n[*] Ana binciken sahihancin link ɗin...\n")

# 1. Duba ko yana amfani da http mara tsaro
if url.startswith("http://"):
  print("[!] GARGADI: Link ɗin ba shi da tsaron HTTPS (http ne).")
  maki_hadari += 1

# 2. Duba ko akwai alamar @ a cikin link (dabarar yaudara)
if "@" in url:
  print("[!] GARGADI: An samu alamar '@' wadda ke ɓoye ainihin shafin.")
  maki_hadari += 2

# 3. Duba ko IP Address aka sanya a maimakon sunan kamfani
if re.search(r"https?://\d+\.\d+\.\d+\.\d+", url):
  print("[!] GARGADI: Link ɗin yana amfani da IP Address kai-tsaye.")
  maki_hadari += 2

if maki_hadari == 0:
  print("[+] Link ɗin yana da tsafta (Amma ka kula da sunan shafin).")
else:
  print(f"\n[!!!] HATSARI: Wannan link ɗin yana da alamomin Phishing (Maki: {maki_hadari})!")
