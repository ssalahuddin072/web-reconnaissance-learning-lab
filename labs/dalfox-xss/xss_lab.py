from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs
from html import escape

class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)

        if url.path != "/search":
            self.send_error(404)
            return

        q = parse_qs(url.query).get("q", [""])[0]

        # REMEDIATED - HTML OUTPUT ENCODING
        html = f"""<!DOCTYPE html>
<html lang="en">
<head><meta charset="UTF-8"><title>XSS Recon Lab</title></head>
<body>
<h1>Search Results</h1>
<p id="result">{escape(q, quote=True)}</p>
</body>
</html>"""

        body = html.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("127.0.0.1", 8004), LabHandler).serve_forever()
