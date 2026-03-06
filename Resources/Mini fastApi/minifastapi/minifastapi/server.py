from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
import json

def run(app, host="127.0.0.1", port=8000):

    class Handler(BaseHTTPRequestHandler):

        def do_GET(self):
            self.handle_request("GET")

        def do_POST(self):
            self.handle_request("POST")

        def handle_request(self, method):
            parsed = urlparse(self.path)
            path = parsed.path

            content_length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(content_length).decode() if content_length else None

            status, response = app.handle_request(method, path, body)

            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(response).encode())

    server = HTTPServer((host, port), Handler)
    print(f"MiniFastAPI running on http://{host}:{port}")
    server.serve_forever()