import Pyro5.api

def menu():
    try:
        # Obtém o Proxy do objeto remoto cadastrado no Name Server
        calculadora = Pyro5.api.Proxy("PYRONAME:calculadora.rmi")
    except Exception as e:
        print(f"[ERRO DE CONEXÃO] Não foi possível localizar o serviço RMI: {e}")
        return

    while True:
        print("\n" + "="*45)
        print("     CALCULADORA DISTRIBUÍDA (RMI - Pyro5)")
        print("="*45)
        print("1. Soma (+)")
        print("2. Subtração (-)")
        print("3. Multiplicação (*)")
        print("4. Divisão (/)")
        print("5. Calcular Expressão Completa")
        print("0. Sair")

        opcao = input("Escolha uma opção: ").strip()

        if opcao == '0':
            print("Encerrando cliente RMI...")
            break

        elif opcao in ['1', '2', '3', '4']:
            try:
                a = float(input("Digite o primeiro número (A): "))
                b = float(input("Digite o segundo número (B): "))

                if opcao == '1':
                    res = calculadora.soma(a, b)
                elif opcao == '2':
                    res = calculadora.subtracao(a, b)
                elif opcao == '3':
                    res = calculadora.multiplicacao(a, b)
                elif opcao == '4':
                    res = calculadora.divisao(a, b)

                print(f"\n>>> [Resposta RMI] Resultado: {res}")
            except Exception as e:
                print(f"\n[ERRO RMI]: {e}")

        elif opcao == '5':
            exp = input("Digite a expressão matemática (ex: (12 + 8) / 2): ").strip()
            try:
                res = calculadora.expressao(exp)
                print(f"\n>>> [Resposta RMI] Resultado: {res}")
            except Exception as e:
                print(f"\n[ERRO RMI]: {e}")

if __name__ == "__main__":
    menu()