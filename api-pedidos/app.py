from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

pedidos = []

@app.route('/pedidos', methods=['GET'])
def listar_pedidos():

    return jsonify(pedidos)

@app.route('/pedidos', methods=['POST'])
def criar_pedido():

    dados = request.json

    clientes = requests.get(
        'http://api-clientes:5000/clientes'
    ).json()

    produtos = requests.get(
        'http://api-produtos:5001/produtos'
    ).json()

    pedido = {
        'id': len(pedidos) + 1,
        'cliente': dados['cliente'],
        'produto': dados['produto'],
        'status': 'Recebido'
    }

    pedidos.append(pedido)

    return jsonify({
        'mensagem': 'Pedido criado com sucesso',
        'pedido': pedido
    })

@app.route('/pedidos/<int:id>', methods=['DELETE'])
def remover_pedido(id):

    for pedido in pedidos:

        if pedido['id'] == id:

            pedidos.remove(pedido)

            return jsonify({
                'mensagem': 'Pedido removido'
            })

    return jsonify({
        'erro': 'Pedido não encontrado'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)