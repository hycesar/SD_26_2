import socket
import json

HOST = '127.0.0.1'
PORT = 5003

def enviar_requisicao(payload):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.connect((HOST, PORT))
        sock.sendall(json.dumps(payload).encode('utf-8'))
        resposta_bytes = sock.recv(2048)
        return json.loads(resposta_bytes.decode('utf-8'))
    finally:
        sock.close()

def menu():
    while True:
        print("\n" + "="*45)
        print("     CALCULADORA DISTRIBUÍDA (Sockets TCP)")
        print("="*45)
        print("1. Soma (+)")
        print("2. Subtração (-)")
        print("3. Multiplicação (*)")
        print("4. Divisão (/)")
        print("5. Calcular Expressão Completa")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == '0':
            print("Encerrando cliente Socket...")
            break

        elif opcao in ['1', '2', '3', '4']:
            mapeamento = {'1': 'soma', '2': 'subtracao', '3': 'multiplicacao', '4': 'divisao'}
            op = mapeamento[opcao]
            try:
                a = float(input("Digite o primeiro número (A): "))
                b = float(input("Digite o segundo número (B): "))
                payload = {"operacao": op, "a": a, "b": b}

                res = enviar_requisicao(payload)
                if res.get("sucesso"):
                    print(f"\n>>> [Resposta Socket TCP] Resultado: {res.get('resultado')}")
                else:
                    print(f"\n>>> [Erro Socket TCP]: {res.get('erro')}")
            except ValueError:
                print("Por favor, insira números válidos.")
            except Exception as e:
                print(f"\n[FALHA DE CONEXÃO]: {e}")

        elif opcao == '5':
            exp = input("Digite a expressão matemática (ex: (8 + 2) * 5): ").strip()
            payload = {"operacao": "expressao", "expressao": exp}
            try:
                res = enviar_requisicao(payload)
                if res.get("sucesso"):
                    print(f"\n>>> [Resposta Socket TCP] Resultado: {res.get('resultado')}")
                else:
                    print(f"\n>>> [Erro Socket TCP]: {res.get('erro')}")
            except Exception as e:
                print(f"\n[FALHA DE CONEXÃO]: {e}")

if __name__ == "__main__":
    menu()