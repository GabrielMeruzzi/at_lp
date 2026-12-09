import socket
import sys

PORTA = 9000

if len(sys.argv) < 2:
    sys.exit("Uso: python cliente.py <ip_do_servidor>")
servidor_ip = sys.argv[1]

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
    cliente.connect((servidor_ip, PORTA))
    mss = cliente.getsockopt(socket.IPPROTO_TCP, socket.TCP_MAXSEG)
    print(f"Conectado a {servidor_ip}:{PORTA} | MSS (getsockopt): {mss} bytes")
    cliente.sendall("Olá servidor!".encode("utf-8"))
    print("Resposta:", cliente.recv(1024).decode("utf-8"))
