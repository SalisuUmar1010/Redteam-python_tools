import socket

def grab_banner(ip, port):
    try:
        s = socket.socket()
        s.settimeout(5)
        s.connect((ip, int(port)))
        banner = s.recv(1024).decode(errors="ignore").strip()
        print(f"\n[+] Port {port} Banner:\n{banner}")
        s.close()
    except Exception as e:
        print(f"\n[-] Kuskure wajen haɗawa da Port {port}: {e}")

if __name__ == "__main__":
    print("=== RedTeam Banner Grabber (Python) ===")
    target = input("Shigar da Adireshi (misali: test.rebex.net): ")
    port = input("Shigar da Lambar Port (misali: 21): ")
    grab_banner(target, port)
