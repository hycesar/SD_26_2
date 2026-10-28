import time
import requests

URL_SERVIDOR = "http://127.0.0.1:5001/calcular"

def requisicao_rest_com_retry(url, payload, max_retries=3, backoff_factor=2):
    """Envia requisição POST HTTP com lógica de Wait & Retry (Backoff Exponencial)."""
    tempo_espera = 1
    for tentativa in range(1, max_retries + 1):
        try:
            resposta = requests.post(url, json=payload, timeout=3)
            resposta.raise_for_status()
            return resposta.json()
        except (requests.exceptions.RequestException, requests.exceptions.HTTPError) as err:
            print(f"[RETRY] Tentativa {tentativa}/{max_retries} falhou ({err}). Aguardando {tempo_espera}s...")
            time.sleep(tempo_espera)
            tempo_espera *= backoff_factor
    raise Exception("Falha de comunicação: Servidor indisponível após múltiplas tentativas.")

def menu():
    while True:
        print("\n" + "="*45)
        print("   CALCULADORA DISTRIBUÍDA (HTTP-REST + RETRY)")
        print("="*45)
        print("1. Operação Básica (+, -, *, /)")
        print("2. Calcular Expressão Inteira (No Servidor)")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ").strip()

        if opcao == '0':
            print("Encerrando cliente...")
            break
            
        elif opcao == '1':
            op = input("Operação (soma, subtracao, multiplicacao, divisao): ").strip()
            try:
                a = float(input("Digite o primeiro número (A): "))
                b = float(input("Digite o segundo número (B): "))
                payload = {"operacao": op, "a": a, "b": b}
                
                res = requisicao_rest_com_retry(URL_SERVIDOR, payload)
                if res.get("sucesso"):
                    print(f"\n>>> Resultado retornado pelo Servidor: {res.get('resultado')}")
                else:
                    print(f"\n>>> Erro no Servidor: {res.get('erro')}")
            except ValueError:
                print("Por favor, insira valores numéricos válidos.")
            except Exception as e:
                print(f"\n[FALHA CONEXÃO]: {e}")

        elif opcao == '2':
            exp = input("Digite a expressão matemática (ex: (10 + 15) * 4): ").strip()
            payload = {"operacao": "expressao", "expressao": exp}
            try:
                res = requisicao_rest_com_retry(URL_SERVIDOR, payload)
                if res.get("sucesso"):
                    print(f"\n>>> Resultado da Expressão: {res.get('resultado')}")
                else:
                    print(f"\n>>> Erro no Servidor: {res.get('erro')}")
            except Exception as e:
                print(f"\n[FALHA CONEXÃO]: {e}")

if __name__ == "__main__":
    menu()