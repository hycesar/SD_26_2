from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/calcular', methods=['POST'])
def calcular():
    data = request.get_json()
    if not data:
        return jsonify({"sucesso": False, "erro": "Payload inválido"}), 400

    operacao = data.get('operacao')

    # Modo 1: Avaliação de expressão inteira no Servidor
    if operacao == 'expressao':
        expressao = data.get('expressao', '')
        try:
            resultado = eval(expressao, {"__builtins__": None}, {})
            return jsonify({"sucesso": True, "resultado": resultado})
        except Exception as e:
            return jsonify({"sucesso": False, "erro": f"Expressão inválida: {str(e)}"}), 400

    # Modo 2: Operações básicas elementares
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
                return jsonify({"sucesso": False, "erro": "Divisão por zero"}), 400
            res = a / b
        else:
            return jsonify({"sucesso": False, "erro": "Operação não suportada"}), 400
            
        return jsonify({"sucesso": True, "resultado": res})
    except Exception as e:
        return jsonify({"sucesso": False, "erro": str(e)}), 400

if __name__ == '__main__':
    print("[Servidor REST] Inicializado na porta 5001...")
    app.run(host='127.0.0.1', port=5001, debug=False)