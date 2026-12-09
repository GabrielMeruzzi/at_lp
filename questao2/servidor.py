import ssl
import sys
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from pathlib import Path

from sniffer import TEMPO_CAPTURA, capturar

HOST = "0.0.0.0"
PORTA_HTTP = 8080
PORTA_HTTPS = 4443
PASTA = Path(__file__).parent

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write("Login recebido! Bem-vindo ao sistema.".encode("utf-8"))

    def log_message(self, formato, *args):
        pass

def criar_servidor(usar_tls):
    if not usar_tls:
        return HTTPServer((HOST, PORTA_HTTP), Handler)

    servidor = HTTPServer((HOST, PORTA_HTTPS), Handler)
    contexto = ssl.create_default_context(ssl.Purpose.CLIENT_AUTH)
    contexto.load_cert_chain(certfile=PASTA / "cert.pem", keyfile=PASTA / "key.pem")
    servidor.socket = contexto.wrap_socket(servidor.socket, server_side=True)
    return servidor

def main():
    usar_tls = "tls" in sys.argv
    servidor = criar_servidor(usar_tls)
    protocolo = "HTTPS" if usar_tls else "HTTP"

    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    print(f"Servidor {protocolo} na porta {servidor.server_port}")
    print(f"Rode o cliente nos próximos {TEMPO_CAPTURA} segundos")
    capturar()

    servidor.shutdown()
    servidor.server_close()
    print("Servidor encerrado.")

if __name__ == "__main__":
    main()
