from flask import Flask, request, jsonify
import psycopg2
import os

app = Flask(__name__)

conn = psycopg2.connect(
    host=os.getenv('DB_HOST'),
    database=os.getenv('DB_NAME'),
    user=os.getenv('DB_USER'),
    password=os.getenv('DB_PASSWORD')
)

cur = conn.cursor()

cur.execute('''
CREATE TABLE IF NOT EXISTS clientes (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    email VARCHAR(100)
)
''')

conn.commit()

@app.route('/clientes', methods=['GET'])
def listar_clientes():

    cur.execute('SELECT * FROM clientes')

    dados = cur.fetchall()

    clientes = []

    for c in dados:
        clientes.append({
            'id': c[0],
            'nome': c[1],
            'email': c[2]
        })

    return jsonify(clientes)

@app.route('/clientes', methods=['POST'])
def cadastrar_cliente():

    dados = request.json

    cur.execute(
        'INSERT INTO clientes (nome, email) VALUES (%s, %s)',
        (dados['nome'], dados['email'])
    )

    conn.commit()

    return jsonify({
        'mensagem': 'Cliente cadastrado com sucesso'
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)