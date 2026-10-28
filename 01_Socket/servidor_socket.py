import socket
import json
import threading

HOST = '127.0.0.1'
PORT = 5003

def calcular(data):
    operacao = data.get('operacao')

    if operacao == 'expressao':
        exp = data.get('expressao', '')
        try:
            res = eval(exp, {"__builtins__": None}, {})
            return {"sucesso": True, "resultado": res}
        except Exception as e:
            return {"sucesso": False, "erro": f"Expressão inválida: {str(e)}"}

    a = data.get('a', 0)
    b = data.get('b', 0)
    try:
        if operacao == 'soma':
            res = a + b
        elif operacao == 'subtracao':
            res = a - b
        elif operacao == 'multiplicacao':
            res = a * b
        elif operacao == 'divisao':
            if b == 0:
                return {"sucesso": False, "erro": "Divisão por zero"}
            res = a / b
        else:
            return {"sucesso": False, "erro": "Operação não suportada"}
            
        return {"sucesso": True, "resultado": res}
    except Exception as e:
        return {"sucesso": False, "erro": str(e)}

def tratar_cliente(conn, addr):
    print(f"[Socket TCP] Conexão estabelecida com {addr}")
    try:
        while True:
            data_bytes = conn.recv(2048)
            if not data_bytes:
                break
            
            req = json.loads(data_bytes.decode('utf-8'))
            resposta = calcular(req)
            conn.sendall(json.dumps(resposta).encode('utf-8'))
    except Exception as e:
        print(f"[Socket TCP] Conexão encerrada com {addr}: {e}")
    finally:
        conn.close()

def iniciar_servidor():
    try:
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen(5)
        print(f"[Servidor Socket TCP] Aguardando conexões na porta {PORT}...")

        while True:
            conn, addr = server.accept()
            threading.Thread(target=tratar_cliente, args=(conn, addr), daemon=True).start()

    except OSError as e:
        print("\n" + "!"*60)
        print(f"[ERRO DE SOCKET]: A porta {PORT} já está em uso por outro processo!")
        print(f"Detalhes: {e}")
        print("Solução: Feche os terminais anteriores ou mude a variável PORT para 5004.")
        print("!"*60 + "\n")
    except Exception as e:
        print(f"\n[ERRO DE EXECUÇÃO]: {e}\n")

if __name__ == "__main__":
    iniciar_servidor()