import multiprocessing
import time

from scanner import SUBREDE, listar_hosts, escanear_host, exibir_resultados

NUM_PROCESSOS = 32

def main():
    hosts = listar_hosts(SUBREDE)
    print(f"Port scanner multiprocessos - sub-rede {SUBREDE} ({len(hosts)} hosts)")
    inicio = time.perf_counter()

    with multiprocessing.Pool(processes=NUM_PROCESSOS) as pool:
        resultados = pool.map(escanear_host, hosts)

    exibir_resultados(resultados, time.perf_counter() - inicio)

if __name__ == "__main__":
    main()
