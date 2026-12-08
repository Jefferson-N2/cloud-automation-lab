import os
from http.server import HTTPServer, BaseHTTPRequestHandler

class MiServidor(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write("Hola Mundo desde Docker, Python y Kubernetes!".encode("utf-8"))

if __name__ == "__main__":
    puerto = int(os.environ.get("DOCKER_PORT", 8080))
    servidor = HTTPServer(("0.0.0.0", puerto), MiServidor)
    print(f"Servidor activo en el puerto {puerto}...")
    servidor.serve_forever()
