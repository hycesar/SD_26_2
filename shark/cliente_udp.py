import socket

# Dica: use "127.0.0.1" (capturando na interface Loopback) ou o IP do Wi-Fi (ex: "192.168.1.140")
SERVIDOR_IP = "127.0.0.1"
PORTA = 5001

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.settimeout(3.0)  # Evita travar indefinidamente se o servidor estiver offline

print("=== CLIENTE CONVERSOR DE MOEDAS (UDP) ===")
for i in range(1, 4):
    print(f"\n--- Requisição {i}/3 ---")
    valor = input("Informe o valor em Reais (ex: 10): ").strip()
    moeda = input("Informe a moeda desejada (ex: dolar, euro): ").strip()
    mensagem = f"{valor};{moeda}"

    sock.sendto(mensagem.encode("utf-8"), (SERVIDOR_IP, PORTA))
    try:
        resposta, _ = sock.recvfrom(1024)
        print("Resposta do servidor:", resposta.decode("utf-8"))
    except socket.timeout:
        print("[ERRO UDP] Tempo esgotado (timeout): nenhuma resposta recebida do servidor.")

sock.close()