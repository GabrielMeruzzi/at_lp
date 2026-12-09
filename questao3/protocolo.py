import json
from struct import pack, unpack

def enviar_json(sock, dados):
    mensagem = json.dumps(dados, ensure_ascii=False).encode("utf-8")
    sock.sendall(pack("!I", len(mensagem)) + mensagem)

def receber_bytes(sock, tamanho):
    dados = bytearray()
    while len(dados) < tamanho:
        bloco = sock.recv(tamanho - len(dados))
        if not bloco:
            return None
        dados.extend(bloco)
    return dados

def receber_json(sock):
    cabecalho = receber_bytes(sock, 4)
    if cabecalho is None:
        return None
    tamanho = unpack("!I", cabecalho)[0]
    mensagem = receber_bytes(sock, tamanho)
    if mensagem is None:
        return None
    return json.loads(mensagem.decode("utf-8"))
