import socket

from protocolo import enviar_json, receber_json

SERVIDOR = ("127.0.0.1", 9500)

MENU = {
    "1": "CPUs",
    "2": "Memória RAM e virtual",
    "3": "Discos",
    "4": "Processos",
    "5": "Processos Top 5 CPU",
    "6": "Redes",
    "7": "Sistema (opção de minha escolha)",
    "8": "Sair",
}

def exibir_menu():
    print("\n=========== MENU ===========")
    for opcao, descricao in MENU.items():
        print(f"{opcao} - {descricao}")

def formatar_item(item):
    if not isinstance(item, dict):
        return str(item)
    partes = []
    for chave, valor in item.items():
        partes.append(f"{chave}: {valor}")
    return " | ".join(partes)

def exibir_resposta(titulo, resposta):
    print(f"\n----- {titulo} -----")
    for chave, valor in resposta.items():
        if isinstance(valor, list):
            print(f"{chave}:")
            for item in valor:
                print(f"   {formatar_item(item)}")
        else:
            print(f"{chave}: {valor}")

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.connect(SERVIDOR)
        while True:
            exibir_menu()
            opcao = input("Escolha uma opção: ").strip()
            if opcao == "8":
                print("Encerrando o cliente...")
                break
            if opcao not in MENU:
                print("Opção inválida!")
                continue
            enviar_json(sock, {"opcao": opcao})
            resposta = receber_json(sock)
            exibir_resposta(MENU[opcao], resposta)

if __name__ == "__main__":
    try:
        main()
    except ConnectionRefusedError:
        print("Erro: o servidor não está em execução")
    except ConnectionError:
        print("Erro: a conexão com o servidor foi perdida")
