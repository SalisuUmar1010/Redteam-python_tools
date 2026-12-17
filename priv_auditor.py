# 1. Kiran kayan aikin sarrafa tsarin Linux (os)
import os

folder = input("Rubuta hanyar foldar da za a bincika (misali . ko /tmp): ").strip()

print(f"\n[*] Ana binciken izinin fayiloli a cikin '{folder}'...\n")

try:
    # os.listdir yana jero dukkan fayilolin da ke cikin foldar
    for fayil in os.listdir(folder):
        cikakken_sunan = os.path.join(folder, fayil)

        # Duba ko kowa zai iya gyara fayil ɗin (os.W_OK)
        if os.path.isfile(cikakken_sunan) and os.access(cikakken_sunan, os.W_OK):
            print(f"[!] RAUNI (Writable): Kowa zai iya gyara -> {fayil}")
except Exception as e:
    print(f"[!] Kuskure: {e}")
