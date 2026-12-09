import socket
import time

import psutil

from protocolo import enviar_json, receber_json

HOST = "127.0.0.1"
PORTA = 9500

def em_gb(valor_bytes):
    return round(valor_bytes / 1024 ** 3, 2)

def em_mb(valor_bytes):
    return round(valor_bytes / 1024 ** 2, 2)

def obter_cpus():
    uso_por_nucleo = psutil.cpu_percent(interval=1, percpu=True)
    nucleos = []
    for numero, uso in enumerate(uso_por_nucleo):
        nucleos.append({"Núcleo": numero, "Uso (%)": uso})
    frequencia = psutil.cpu_freq()
    return {
        "Núcleos físicos": psutil.cpu_count(logical=False),
        "Núcleos lógicos": psutil.cpu_count(logical=True),
        "Frequência (MHz)": round(frequencia.current) if frequencia else "indisponível",
        "Uso total (%)": round(sum(uso_por_nucleo) / len(uso_por_nucleo), 1),
        "Uso por núcleo": nucleos,
    }

def obter_memoria():
    ram = psutil.virtual_memory()
    swap = psutil.swap_memory()
    return {
        "RAM total (GB)": em_gb(ram.total),
        "RAM usada (GB)": em_gb(ram.used),
        "RAM disponível (GB)": em_gb(ram.available),
        "RAM em uso (%)": ram.percent,
        "Memória virtual (swap) total (GB)": em_gb(swap.total),
        "Memória virtual (swap) usada (GB)": em_gb(swap.used),
        "Memória virtual (swap) em uso (%)": swap.percent,
    }

def obter_discos():
    discos = []
    for particao in psutil.disk_partitions():
        try:
            uso = psutil.disk_usage(particao.mountpoint)
        except OSError:
            continue
        discos.append({
            "Dispositivo": particao.device,
            "Montagem": particao.mountpoint,
            "Tipo": particao.fstype,
            "Total (GB)": em_gb(uso.total),
            "Usado (GB)": em_gb(uso.used),
            "Uso (%)": uso.percent,
        })
    return {"Partições": discos}

def obter_processos():
    processos = []
    for processo in psutil.process_iter(["pid", "name", "status"]):
        processos.append({
            "PID": processo.info["pid"],
            "Nome": processo.info["name"],
            "Status": processo.info["status"],
        })
    return {"Total de processos": len(processos), "Processos": processos}

def obter_top5_cpu():
    processos = list(psutil.process_iter(["name"]))
    for processo in processos:
        try:
            processo.cpu_percent()
        except psutil.Error:
            pass
    time.sleep(1)

    num_nucleos = psutil.cpu_count()
    medicoes = []
    for processo in processos:
        if processo.pid == 0:
            continue
        try:
            uso = round(processo.cpu_percent() / num_nucleos, 1)
            medicoes.append({
                "PID": processo.pid,
                "Nome": processo.info["name"],
                "CPU (%)": uso,
            })
        except psutil.Error:
            pass

    medicoes.sort(key=lambda medicao: medicao["CPU (%)"], reverse=True)
    return {"Top 5 processos (uso de CPU)": medicoes[:5]}

def obter_redes():
    estados = psutil.net_if_stats()
    interfaces = []
    for nome, enderecos in psutil.net_if_addrs().items():
        ipv4 = "-"
        mac = "-"
        for endereco in enderecos:
            if endereco.family == socket.AF_INET:
                ipv4 = endereco.address
            elif endereco.family == psutil.AF_LINK:
                mac = endereco.address
        ativa = nome in estados and estados[nome].isup
        interfaces.append({
            "Interface": nome,
            "IPv4": ipv4,
            "MAC": mac,
            "Ativa": "sim" if ativa else "não",
        })
    trafego = psutil.net_io_counters()
    return {
        "Interfaces": interfaces,
        "Total enviado (MB)": em_mb(trafego.bytes_sent),
        "Total recebido (MB)": em_mb(trafego.bytes_recv),
    }

def obter_sistema():
    inicio = psutil.boot_time()
    usuarios = []
    for usuario in psutil.users():
        usuarios.append(usuario.name)
    return {
        "Hostname": socket.gethostname(),
        "Ligado desde": time.strftime("%d/%m/%Y %H:%M:%S", time.localtime(inicio)),
        "Tempo ligado (horas)": round((time.time() - inicio) / 3600, 1),
        "Usuários logados": ", ".join(usuarios) or "nenhum",
    }

OPCOES = {
    "1": obter_cpus,
    "2": obter_memoria,
    "3": obter_discos,
    "4": obter_processos,
    "5": obter_top5_cpu,
    "6": obter_redes,
    "7": obter_sistema,
}

def processar(pedido):
    funcao = OPCOES.get(pedido.get("opcao"))
    if funcao is None:
        return {"Erro": "Opção inválida"}
    return funcao()

def atender_cliente(conexao, endereco):
    print(f"Cliente conectado: {endereco}")
    with conexao:
        while True:
            pedido = receber_json(conexao)
            if pedido is None:
                break
            print(f"Opção recebida de {endereco}: {pedido.get('opcao')}")
            enviar_json(conexao, processar(pedido))
    print(f"Cliente desconectado: {endereco}")

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, PORTA))
        servidor.listen(5)
        print(f"Servidor aguardando conexões em {HOST}:{PORTA}...")
        while True:
            conexao, endereco = servidor.accept()
            try:
                atender_cliente(conexao, endereco)
            except ConnectionError:
                print(f"Conexão perdida com {endereco}")

if __name__ == "__main__":
    main()
