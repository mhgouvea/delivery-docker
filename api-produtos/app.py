from flask import Flask, request, jsonify
from pymongo import MongoClient
import os

app = Flask(__name__)

client = MongoClient(os.getenv('MONGO_URI'))

db = client.delivery

colecao = db.produtos

@app.route('/produtos', methods=['GET'])
def listar_produtos():

    produtos = []

    for produto in colecao.find():

        produtos.append({
            'id': str(produto['_id']),
            'nome': produto['nome'],
            'preco': produto['preco']
        })

    return jsonify(produtos)

@app.route('/produtos', methods=['POST'])
def cadastrar_produto():

    dados = request.json

    produto = {
        'nome': dados['nome'],
        'preco': dados['preco']
    }

    colecao.insert_one(produto)

    return jsonify({
        'mensagem': 'Produto cadastrado com sucesso'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)