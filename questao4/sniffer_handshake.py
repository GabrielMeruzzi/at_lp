from scapy.all import sniff, conf, IP, TCP

INTERFACE = conf.iface
PORTA_SERVIDOR = 9000

NOMES_FLAGS = {"S": "SYN", "SA": "SYN-ACK", "A": "ACK"}

def obter_mss(tcp):
    for nome, valor in tcp.options:
        if nome == "MSS":
            return valor
    return None

def exibir_segmento(numero, pkt):
    ip = pkt[IP]
    tcp = pkt[TCP]
    flags = str(tcp.flags)
    print(f"\n{numero}) {NOMES_FLAGS.get(flags, flags)}")
    print(f"   {ip.src}:{tcp.sport} -> {ip.dst}:{tcp.dport}")
    print(f"   Seq: {tcp.seq} | Ack: {tcp.ack} | Janela: {tcp.window}")
    print(f"   Opções TCP: {tcp.options}")

def main():
    print(f"Aguardando o handshake na porta {PORTA_SERVIDOR} (interface {INTERFACE})...")
    pacotes = sniff(iface=INTERFACE, filter=f"tcp port {PORTA_SERVIDOR}", count=3)

    for numero, pkt in enumerate(pacotes, start=1):
        exibir_segmento(numero, pkt)

    mss_cliente = obter_mss(pacotes[0][TCP])
    mss_servidor = obter_mss(pacotes[1][TCP])
    print(f"\nMSS anunciado pelo cliente (SYN): {mss_cliente} bytes")
    print(f"MSS anunciado pelo servidor (SYN-ACK): {mss_servidor} bytes")
    mss_usado = min(mss_cliente, mss_servidor)
    print(f"MSS usado na troca de dados (o menor dos dois): {mss_usado} bytes")

if __name__ == "__main__":
    main()
