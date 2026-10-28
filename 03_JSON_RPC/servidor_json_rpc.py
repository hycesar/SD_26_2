import json
import socket
import threading

HOST = '127.0.0.1'
PORT = 5002

def executar_metodo(method, params):
    """Executa a operação solicitada respeitando a estrutura do JSON-RPC."""
    if method == 'soma':
        return params[0] + params[1]
    elif method == 'subtracao':
        return params[0] - params[1]
    elif method == 'multiplicacao':
        return params[0] * params[1]
    elif method == 'divisao':
        if params[1] == 0:
            raise ValueError("Divisão por zero não é permitida.")
        return params[0] / params[1]
    elif method == 'expressao':
        expressao = params[0]
        return eval(expressao, {"__builtins__": None}, {})
    else:
        raise KeyError(f"Método '{method}' não encontrado no servidor.")

def tratar_cliente(conn, addr):
    """Processa as requisições em formato JSON-RPC 2.0."""
    print(f"[JSON-RPC] Conexão recebida de {addr}")
    try:
        while True:
            data = conn.recv(2048).decode('utf-8')
            if not data:
                break
            
            try:
                req = json.loads(data)
                req_id = req.get("id")
                method = req.get("method")
                params = req.get("params", [])
                
                resultado = executar_metodo(method, params)
                
                # Resposta de Sucesso conforme norma JSON-RPC 2.0
                resposta = {
                    "jsonrpc": "2.0",
                    "result": resultado,
                    "id": req_id
                }
            except KeyError as e:
                resposta = {
                    "jsonrpc": "2.0",
                    "error": {"code": -32601, "message": str(e)},
                    "id": req.get("id") if 'req' in locals() else None
                }
            except Exception as e:
                resposta = {
                    "jsonrpc": "2.0",
                    "error": {"code": -32603, "message": str(e)},
                    "id": req.get("id") if 'req' in locals() else None
                }
            
            conn.sendall(json.dumps(resposta).encode('utf-8'))
    except Exception as e:
        print(f"[JSON-RPC] Erro no atendimento de {addr}: {e}")
    finally:
        conn.close()

def iniciar_servidor():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen(5)
    print(f"[Servidor JSON-RPC] Inicializado em {HOST}:{PORT}...")
    
    while True:
        conn, addr = server.accept()
        threading.Thread(target=tratar_cliente, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    iniciar_servidor()