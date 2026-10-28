import Pyro5.api
import Pyro5.errors

@Pyro5.api.expose
class CalculadoraRMI(object):
    def soma(self, a, b):
        return float(a) + float(b)

    def subtracao(self, a, b):
        return float(a) - float(b)

    def multiplicacao(self, a, b):
        return float(a) * float(b)

    def divisao(self, a, b):
        if float(b) == 0:
            raise ValueError("Divisão por zero não é permitida.")
        return float(a) / float(b)

    def expressao(self, exp):
        return eval(exp, {"__builtins__": None}, {})

def main():
    try:
        daemon = Pyro5.api.Daemon()
        ns = Pyro5.api.locate_ns()                  # Tenta localizar o Name Server
        uri = daemon.register(CalculadoraRMI)       # Registra o objeto remoto
        ns.register("calculadora.rmi", uri)         # Vincula o objeto ao nome 'calculadora.rmi'

        print("[Servidor RMI Pyro5] Registrado com sucesso no Name Server!")
        print("[Servidor RMI Pyro5] Aguardando chamadas remotas...")
        daemon.requestLoop()

    except Pyro5.errors.NamingError:
        print("\n" + "!"*60)
        print("[ERRO]: O Servidor de Nomes (Name Server) do Pyro5 não está rodando!")
        print("Para corrigir, abra um terminal e execute:")
        print("   python -m Pyro5.nameserver")
        print("!"*60 + "\n")
    except Exception as e:
        print(f"\n[ERRO DE EXECUÇÃO]: {e}\n")

if __name__ == "__main__":
    main()