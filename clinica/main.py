from flask import Flask, jsonify, request
import mysql.connector
from flask_cors import CORS

def criar_conexao():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='rafaelbnl',
            password='R@fael01',
            database='clinica'
        )
        print('Conexão estabelecida!')
        return conn
    except Exception as e:
        raise ConnectionError(f"Erro ao conectar {e}")

app = Flask(__name__)
CORS(app)

@app.route('/api/clinica', methods=["POST"])
def cadastrar_paciente():
    dados = request.json
    try:
        with criar_conexao() as connect:
            with connect.cursor(dictionary=True) as cursor:
                cursor.execute(
                    """
                    INSERT INTO pacientes
                        (nome, data_nascimento, cpf, telefone, email)
                            VALUES (%s, %s, %s, %s, %s)
                                """, (dados["nome"], dados["data_nascimento"], dados["cpf"], dados["telefone"], dados["email"])
                )
                connect.commit()
        return jsonify({"mensagem": "Paciente cadastrado!"}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500
    
@app.route('/api/clinica', methods=["GET"])
def listar_pacientes():
    try:
        with criar_conexao() as connect:
            with connect.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "SELECT * FROM pacientes"
                )
                lista_pacientes = cursor.fetchall()
                return jsonify(lista_pacientes), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route('/api/clinica/<int:id>', methods=["PUT"])
def alterar_paciente(id:int):
    dados = request.json
    try:
        with criar_conexao() as connect:
            with connect.cursor(dictionary=True) as cursor:
                cursor.execute(
                    """
                    UPDATE pacientes
                        SET telefone = %s, email = %s
                        WHERE id = %s
                    """, (dados["telefone"], dados["email"], id)
                )
            return jsonify({"mensagem": "Paciente alterado!"}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@app.route('/api/clinica/<int:id>', methods=["DELETE"])
def excluir_paciente(id):
    try:
        with criar_conexao() as connect:
            with connect.cursor(dictionary=True) as cursor:
                cursor.execute(
                    "DELETE FROM pacientes WHERE id = %s", (id,)
                )
            return jsonify({"mensagem": "Paciente excluído!"}), 200
    except Exception as e:
        return jsonify({"erro": str(e)}), 500



if __name__ == '__main__':
    app.run(debug=True)