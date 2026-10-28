import json
import socket

HOST = '127.0.0.1'
PORT = 5002

class ClienteJSONRPC:
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.req_id = 1

    def chamar_metodo(self, method, params):
        # Monta o payload no padrão JSON-RPC 2.0
        payload = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": self.req_id
        }
        self.req_id += 1

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            sock.connect((self.host, self.port))
            sock.sendall(json.dumps(payload).encode('utf-8'))
            
            resposta_raw = sock.recv(2048).decode('utf-8')
            return json.loads(resposta_raw)
        finally:
            sock.close()

def menu():
    cliente = ClienteJSONRPC(HOST, PORT)
    
    while True:
        print("\n" + "="*45)
        print("     CALCULADORA DISTRIBUÍDA (JSON-RPC 2.0)")
        print("="*45)
        print("1. Soma (+)")
        print("2. Subtração (-)")
        print("3. Multiplicação (*)")
        print("4. Divisão (/)")
        print("5. Expressão Matemática Completa")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == '0':
            print("Encerrando cliente JSON-RPC...")
            break
            
        elif opcao in ['1', '2', '3', '4']:
            mapeamento = {'1': 'soma', '2': 'subtracao', '3': 'multiplicacao', '4': 'divisao'}
            metodo = mapeamento[opcao]
            try:
                a = float(input("Digite o primeiro número (A): "))
                b = float(input("Digite o segundo número (B): "))
                
                res = cliente.chamar_metodo(metodo, [a, b])
                
                if "result" in res:
                    print(f"\n>>> [Resposta JSON-RPC] Resultado: {res['result']}")
                else:
                    print(f"\n>>> [Erro JSON-RPC]: {res.get('error', {}).get('message')}")
            except ValueError:
                print("Por favor, digite números válidos.")
            except Exception as e:
                print(f"\n[FALHA DE CONEXÃO]: {e}")
                
        elif opcao == '5':
            exp = input("Digite a expressão matemática (ex: (10 + 5) * 3): ").strip()
            try:
                res = cliente.chamar_metodo("expressao", [exp])
                if "result" in res:
                    print(f"\n>>> [Resposta JSON-RPC] Resultado: {res['result']}")
                else:
                    print(f"\n>>> [Erro JSON-RPC]: {res.get('error', {}).get('message')}")
            except Exception as e:
                print(f"\n[FALHA DE CONEXÃO]: {e}")

if __name__ == "__main__":
    menu()