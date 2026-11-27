from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs
import sqlite3
import json

db = sqlite3.connect(":memory:", check_same_thread=False)

db.executescript("""
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT
);

INSERT INTO products VALUES (1, 'Firewall Basics');
INSERT INTO products VALUES (2, 'Linux Networking');
INSERT INTO products VALUES (3, 'SQL Injection Training');
""")

class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)

        if url.path != "/item":
            self.send_error(404)
            return

        item_id = parse_qs(url.query).get("id", ["1"])[0]

        # REMEDIATED - PARAMETERIZED SQL QUERY
        query = "SELECT id, name FROM products WHERE id = ?"

        try:
            rows = db.execute(query, (item_id,)).fetchall()
            data = {
                "items": [
                    {"id": row[0], "name": row[1]}
                    for row in rows
                ]
            }
        except sqlite3.Error:
            data = {"items": []}

        body = json.dumps(data).encode()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("127.0.0.1", 8002), LabHandler).serve_forever()
