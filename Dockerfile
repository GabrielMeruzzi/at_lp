# Linux só com terminal para rodar as questões 1 a 4
FROM python:3.12-slim-bookworm

# ping (questão 1), libpcap para o filtro do Scapy (questões 2 e 4) e openssl (certificado da questão 2)
RUN apt-get update \
    && apt-get install -y --no-install-recommends iputils-ping libpcap0.8 openssl \
    && rm -rf /var/lib/apt/lists/*

# scapy (sniffers das questões 2 e 4) e psutil (questão 3)
RUN pip install --no-cache-dir scapy psutil

# Não cria a pasta __pycache__ dentro de scripts
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR /app
