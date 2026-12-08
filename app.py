import os
from http.server import HTTPServer, BaseHTTPRequestHandler

class MiServidor(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain; charset=utf-8")
        self.end_headers()
        if self.path == "/health":
            self.wfile.write(b"OK")
        else:
            message = os.environ.get("APP_MENSAJE", "Hola Mundo por defecto")
            enviroment = os.environ.get("APP_ENV", "desarrollo")
            self.wfile.write(+ enviroment + ": " + message )


    # Evita llenar los logs con cada chequeo de salud de Kubernetes
    def log_message(self, format, *args):
        if "/health" not in args[0]:
            super().log_message(format, *args)

if __name__ == "__main__":
    puerto = int(os.environ.get("DOCKER_PORT", 8080))
    servidor = HTTPServer(("0.0.0.0", puerto), MiServidor)
    print(f"Servidor activo en el puerto {puerto}...", flush=True)
    servidor.serve_forever()
