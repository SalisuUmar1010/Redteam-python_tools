import sqlite3

# 1. Ƙirƙirar rumbun bayanai (Database) a cikin ƙwaƙwalwar wayar
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()
cursor.execute("CREATE TABLE users (username TEXT, password TEXT)")
cursor.execute("INSERT INTO users VALUES ('admin', 'Sirri@2026')")
conn.commit()

print("=== SHAFIN SHIGA (LOGIN) MAI RAUNI ===")
user = input("Rubuta Username: ")
pwd = input("Rubuta Password: ")

# 2. Hanyar da ba ta da tsaro (Haɗa rubutu kai-tsaye)
query = f"SELECT * FROM users WHERE username = '{user}' AND password = '{pwd}'"
print(f"\n[Tambayar da ta shiga Database]:\n{query}\n")

try:
  cursor.execute(query)
  result = cursor.fetchone()
  if result:
    print(f"[+] NASARA! Ka shiga asusun: {result[0]} ba tare da sanin kalmar sirri ba!")
  else:
    print("[-] AN HANA SHIGA: Sunan ko kalmar sirri ba daidai ba ne.")
except Exception as e:
  print(f"[!] Kuskuren Database: {e}")
