from scapy.all import sniff, conf, TCP, Raw

INTERFACE = conf.iface
PORTAS = {8080: "HTTP", 4443: "HTTPS"}
FILTRO = "tcp port 8080 or tcp port 4443"
TEMPO_CAPTURA = 30

def exibir_pacote(pkt):
    if not pkt.haslayer(Raw):
        return
    tcp = pkt[TCP]
    if tcp.dport in PORTAS:
        protocolo = PORTAS[tcp.dport]
    else:
        protocolo = PORTAS[tcp.sport]
    carga = pkt[Raw].load
    print(f"[{protocolo}] porta {tcp.sport} -> porta {tcp.dport} | {len(carga)} bytes")
    print(carga[:120])
    print("-" * 80)

def capturar():
    print(f"Capturando na interface '{INTERFACE}' por {TEMPO_CAPTURA} segundos...")
    sniff(iface=INTERFACE, filter=FILTRO, prn=exibir_pacote, timeout=TEMPO_CAPTURA)
    print("Captura finalizada")

if __name__ == "__main__":
    capturar()
