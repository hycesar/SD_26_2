import socket
import random

HOST = "0.0.0.0"
PORTA = 5001

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORTA))
print(f"[SERVIDOR UDP] Aguardando requisições na porta {PORTA}...")

while True:
    dados, endereco_cliente = sock.recvfrom(1024)
    mensagem = dados.decode("utf-8").strip()
    print(f"[UDP] Recebido de {endereco_cliente}: {mensagem}")

    try:
        valor_str, moeda = mensagem.split(";")
        valor_brl = float(valor_str)
        cotacao = round(random.uniform(4.80, 6.20), 2)
        convertido = round(valor_brl / cotacao, 2)
        resposta = (
            f"Valor: R$ {valor_brl:.2f} | Moeda: {moeda.upper()} | "
            f"Cotação: R$ {cotacao:.2f} | Resultado: {convertido:.2f} {moeda.upper()}"
        )
    except Exception:
        resposta = "Formato inválido. Use: valor;moeda"

    sock.sendto(resposta.encode("utf-8"), endereco_cliente)