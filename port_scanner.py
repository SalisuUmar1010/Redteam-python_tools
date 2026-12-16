from concurrent.futures import ThreadPoolExecutor
import socket

target = input("Rubuta IP Address ko sunan shafi: ")
print(f"\n[*] Ana binciken ports 1 zuwa 100 a kan {target}...\n")


def scan_port(port):
  try:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1.5)
    if s.connect_ex((target, port)) == 0:
      try:
        s.send(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = s.recv(1024).decode(errors="ignore").strip().split("\n")[0]
      except:
        banner = "Ba a samu sunan manhaja ba"
      print(f"[+] Port {port} OPEN  -->  {banner}")
    s.close()
  except:
    pass


with ThreadPoolExecutor(max_workers=30) as executor:
  executor.map(scan_port, range(1, 101))

print("\n[*] An kammala bincike!")
