import sqlite3
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

conn = sqlite3.connect(":memory:")
c = conn.cursor()
c.execute("CREATE TABLE users (username TEXT, password TEXT, role TEXT)")
c.execute("INSERT INTO users VALUES ('admin', 'Sirri@2026!', 'Babban Shugaba (Admin)')")

class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        html = """
        <h2>Bankin Gwaji (SQL Injection Lab)</h2>
        <form method="POST">
            Username: <input type="text" name="user"><br><br>
            Password: <input type="password" name="pass"><br><br>
            <input type="submit" value="Login">
        </form>
        """
        self.wfile.write(html.encode())

    def do_POST(self):
        length = int(self.headers['Content-Length'])
        data = parse_qs(self.rfile.read(length).decode())
        u = data.get('user', [''])[0]
        p = data.get('pass', [''])[0]
        query = f"SELECT * FROM users WHERE username = '{u}' AND password = '{p}'"
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        try:
            res = c.execute(query).fetchone()
            if res:
                msg = f"<h2 style='color:green'>BARKA! Ka yi kutse cikin asusun: {res[0]} ({res[2]})</h2><p><b>Query da ta yi aiki:</b> {query}</p>"
            else:
                msg = f"<h2 style='color:red'>KUSKURE: Sunan ko Password ba daidai ba ne!</h2><p><b>Query:</b> {query}</p>"
        except Exception as e:
            msg = f"<h3 style='color:orange'>SQL Error: {e}</h3>"
        self.wfile.write(msg.encode())

print("Dakin gwaji ya tashi! Shiga Chrome ka rubuta: http://127.0.0.1:8080")
HTTPServer(('127.0.0.1', 8080), LabHandler).serve_forever()
