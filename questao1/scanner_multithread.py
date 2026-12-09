import threading
import time

from scanner import SUBREDE, listar_hosts, escanear_host, exibir_resultados

def escanear_na_posicao(hosts, posicao, resultados):
    resultados[posicao] = escanear_host(hosts[posicao])

def main():
    hosts = listar_hosts(SUBREDE)
    print(f"Port scanner multithread - sub-rede {SUBREDE} ({len(hosts)} hosts)")
    inicio = time.perf_counter()

    resultados = [None] * len(hosts)
    threads = []
    for posicao in range(len(hosts)):
        thread = threading.Thread(target=escanear_na_posicao,
                                  args=(hosts, posicao, resultados))
        thread.start()
        threads.append(thread)

    for thread in threads:
        thread.join()

    exibir_resultados(resultados, time.perf_counter() - inicio)

if __name__ == "__main__":
    main()
