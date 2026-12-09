import time

from scanner import SUBREDE, listar_hosts, escanear_host, exibir_resultados

def main():
    hosts = listar_hosts(SUBREDE)
    print(f"Port scanner monothread - sub-rede {SUBREDE} ({len(hosts)} hosts)")
    inicio = time.perf_counter()

    resultados = []
    for ip in hosts:
        resultados.append(escanear_host(ip))

    exibir_resultados(resultados, time.perf_counter() - inicio)

if __name__ == "__main__":
    main()
