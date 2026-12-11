import socket
import random

HOST = "0.0.0.0"
PORTA = 5002

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.bind((HOST, PORTA))
sock.listen(1)
print(f"[SERVIDOR TCP] Aguardando conexões na porta {PORTA}...")

while True:
    conn, endereco_cliente = sock.accept()
    print(f"[TCP] Conexão estabelecida com {endereco_cliente}")
    with conn:
        while True:
            dados = conn.recv(1024)
            if not dados:
                break
            mensagem = dados.decode("utf-8").strip()
            print(f"[TCP] Recebido: {mensagem}")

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

            conn.sendall(resposta.encode("utf-8"))
    print(f"[TCP] Conexão encerrada com {endereco_cliente}")