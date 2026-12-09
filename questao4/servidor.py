import socket

HOST = "0.0.0.0"
PORTA = 9000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    servidor.bind((HOST, PORTA))
    servidor.listen(1)
    print(f"Servidor aguardando conexões na porta {PORTA}...")
    conexao, endereco = servidor.accept()
    with conexao:
        mss = conexao.getsockopt(socket.IPPROTO_TCP, socket.TCP_MAXSEG)
        print(f"Conexão estabelecida com {endereco} | MSS (getsockopt): {mss} bytes")
        mensagem = conexao.recv(1024)
        print(f"Mensagem recebida: {mensagem.decode('utf-8')}")
        conexao.sendall("Olá cliente!".encode("utf-8"))
