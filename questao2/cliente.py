import socket
import ssl
from pathlib import Path

SERVIDOR_IP = "127.0.0.1"
USAR_TLS = False
PORTA_HTTP = 8080
PORTA_HTTPS = 4443
CAMINHO_CERT = Path(__file__).parent / "cert.pem"

def conectar(host, usar_tls):
    if not usar_tls:
        return socket.create_connection((host, PORTA_HTTP), timeout=10)

    sock = socket.create_connection((host, PORTA_HTTPS), timeout=10)
    contexto = ssl.create_default_context(cafile=str(CAMINHO_CERT))
    return contexto.wrap_socket(sock, server_hostname=host)

def enviar_requisicao(sock, host):
    requisicao = (
        "GET /login?usuario=aluno&senha=infnet123 HTTP/1.1\r\n"
        f"Host: {host}\r\n"
        "Connection: close\r\n\r\n"
    )
    sock.sendall(requisicao.encode("utf-8"))

def receber_resposta(sock):
    resposta = bytearray()
    while True:
        dados = sock.recv(4096)
        if not dados:
            break
        resposta.extend(dados)
    return resposta.decode("utf-8", errors="ignore")

def main():
    with conectar(SERVIDOR_IP, USAR_TLS) as sock:
        if USAR_TLS:
            print(f"Conexão segura: {sock.version()} | Cifra: {sock.cipher()[0]}")
        enviar_requisicao(sock, SERVIDOR_IP)
        print(receber_resposta(sock))

if __name__ == "__main__":
    main()
