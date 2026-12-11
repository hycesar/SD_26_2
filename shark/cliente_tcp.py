import socket

# Dica: use "127.0.0.1" (capturando na interface Loopback) ou o IP do Wi-Fi (ex: "192.168.1.140")
SERVIDOR_IP = "127.0.0.1"
PORTA = 5002

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

print("=== CLIENTE CONVERSOR DE MOEDAS (TCP) ===")
try:
    sock.connect((SERVIDOR_IP, PORTA))
    for i in range(1, 4):
        print(f"\n--- Requisição {i}/3 ---")
        valor = input("Informe o valor em Reais (ex: 10): ").strip()
        moeda = input("Informe a moeda desejada (ex: dolar, euro): ").strip()
        mensagem = f"{valor};{moeda}"

        sock.sendall(mensagem.encode("utf-8"))
        resposta = sock.recv(1024)
        print("Resposta do servidor:", resposta.decode("utf-8"))
except ConnectionRefusedError:
    print("[ERRO TCP] ConnectionRefusedError: o servidor TCP recusou ou não está ativo na porta.")
finally:
    sock.close()