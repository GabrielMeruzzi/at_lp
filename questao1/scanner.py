import ipaddress
import socket
import subprocess

SUBREDE = "192.168.1.0/24"
TIMEOUT_PORTA = 0.5

PORTAS = {
    20: "FTP",
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP",
    443: "HTTPS",
}

def listar_hosts(subrede):
    try:
        rede = ipaddress.ip_network(subrede, strict=False)
    except ValueError:
        rede = ipaddress.ip_network(socket.gethostbyname(subrede))
    hosts = []
    for ip in rede.hosts():
        hosts.append(str(ip))
    return hosts

def host_ativo(ip):
    comando = ["ping", "-c", "1", "-W", "1", ip]
    resultado = subprocess.run(comando, capture_output=True)
    return resultado.returncode == 0

def porta_aberta(ip, porta):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(TIMEOUT_PORTA)
        return sock.connect_ex((ip, porta)) == 0

def escanear_host(ip):
    if not host_ativo(ip):
        return None
    portas_abertas = []
    for porta in PORTAS:
        if porta_aberta(ip, porta):
            portas_abertas.append(porta)
    return ip, portas_abertas

def formatar_portas(portas_abertas):
    if not portas_abertas:
        return "nenhuma porta principal aberta"
    textos = []
    for porta in portas_abertas:
        textos.append(f"{porta} ({PORTAS[porta]})")
    return ", ".join(textos)

def exibir_resultados(resultados, tempo_total):
    print("\nHosts ativos e portas abertas:")
    for resultado in resultados:
        if resultado is None:
            continue
        ip, portas_abertas = resultado
        print(f"  {ip:<15} -> {formatar_portas(portas_abertas)}")
    print(f"\nTempo total: {tempo_total:.2f} segundos")
