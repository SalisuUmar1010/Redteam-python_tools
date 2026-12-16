9.3      scanner.py
‎import socket
‎
‎target = "ack.nmap.org"
‎ports = [21, 22, 80]
‎
‎print("Ana binciken:", target)
‎
‎for port in ports:
‎    s = socket.socket(socket.AF_INET, socket.S>
‎    s.settimeout(2)
‎    if s.connect_ex((target, port)) == 0:
‎        print(f"[OPEN] Port {port} tana a bude>
‎    else:
‎        print(f"[CLOSED] Port {port} a kulle t>
‎    s.close()



