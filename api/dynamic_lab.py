from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs
import json

PRODUCTS = [
    {"name": "Firewall Basics", "category": "security"},
    {"name": "SQLi Training", "category": "security"},
    {"name": "Linux Networking", "category": "network"}
]

class LabHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)

        if url.path != "/search":
            self.send_error(404)
            return

        params = parse_qs(url.query, keep_blank_values=True)

        category = params.get("category", ["all"])[0]
        query = params.get("q", [""])[0]

        results = [
            item for item in PRODUCTS
            if (category == "all" or item["category"] == category)
            and query.lower() in item["name"].lower()
        ]

        data = {
            "category": category,
            "query": query,
            "count": len(results),
            "results": results
        }

        body = json.dumps(data, indent=2).encode()

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("127.0.0.1", 8001), LabHandler).serve_forever()
