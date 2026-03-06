from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json

class MiniFlask:
    def __init__(self):
        # routes = {("/hello", "GET"): handler_function}
        self.routes = {}

    def route(self, path, methods=["GET"]):
        # This is the decorator
        def decorator(func):
            for method in methods:
                self.routes[(path, method)] = func
            return func
        return decorator

    def run(self, host="127.0.0.1", port=5000):
        app = self

        class RequestHandler(BaseHTTPRequestHandler):
            def do_GET(self):
                self.handle_request("GET")

            def do_POST(self):
                self.handle_request("POST")

            def handle_request(self, method):
                parsed_path = urlparse(self.path)
                path = parsed_path.path

                handler = app.routes.get((path, method))

                if not handler:
                    self.send_response(404)
                    self.end_headers()
                    self.wfile.write(b"404 Not Found")
                    return

                # Handle POST body
                data = None
                if method == "POST":
                    content_length = int(self.headers.get("Content-Length", 0))
                    body = self.rfile.read(content_length).decode()
                    data = parse_qs(body)

                response = handler(data)

                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()

                self.wfile.write(
                    json.dumps(response).encode()
                )

        server = HTTPServer((host, port), RequestHandler)
        print(f"MiniFlask running on http://{host}:{port}")
        server.serve_forever()