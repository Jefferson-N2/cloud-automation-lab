import os
from http.server import HTTPServer, BaseHTTPRequestHandler

class CustomServer(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        if self.path == "/health":
            self.wfile.write(b"OK")
        else:
            message = os.environ.get("APP_MESSAGE", "Hello World by default")
            environment = os.environ.get("APP_ENV", "development")
            response = f"{environment}: {message}"
            self.wfile.write(response.encode("utf-8"))

    def log_message(self, format, *args):
        if "/health" not in args[0]:
            super().log_message(format, *args)

if __name__ == "__main__":
    port = int(os.environ.get("DOCKER_PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), CustomServer)
    print(f"Server active on port {port}...", flush=True)
    server.serve_forever()
