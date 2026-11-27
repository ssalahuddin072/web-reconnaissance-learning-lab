from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs
from configparser import ConfigParser
from pathlib import Path
import pymysql
import json

config = ConfigParser()
config.read(Path.home() / "recon-lab/mariadb-lab.cnf")

def get_connection():
    return pymysql.connect(
        unix_socket=config["client"]["socket"],
        user=config["client"]["user"],
        password=config["client"]["password"],
        database="recon_training"
    )

class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)

        if url.path != "/item":
            self.send_error(404)
            return

        item_id = parse_qs(url.query).get("id", ["1"])[0]

        if not (
            item_id.isascii()
            and item_id.isdecimal()
            and 1 <= len(item_id) <= 9
        ):
            body = b'{"error":"Invalid product ID"}'
            self.send_response(400)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return


        # REMEDIATED - PARAMETER BINDING AND INPUT VALIDATION
        query = "SELECT id, name FROM products WHERE id = %s"

        try:
            conn = get_connection()
            try:
                with conn.cursor() as cursor:
                    cursor.execute(query, (int(item_id),))
                    rows = cursor.fetchall()
            finally:
                conn.close()

            data = {
                "items": [
                    {"id": row[0], "name": row[1]}
                    for row in rows
                ]
            }
        except pymysql.MySQLError:
            data = {"items": []}

        body = json.dumps(data).encode()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("127.0.0.1", 8003), LabHandler).serve_forever()
