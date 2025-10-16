from flask import Flask, jsonify, request

pergunta = {
    "numero": 1,
    "texto": "O Brasil é favorito para ganhar a Copa?",
    "tipo": "UNICA",
    "alternativa": ["Sim","Não"]
}

app = Flask(__name__)

lista_perguntas=[]
lista_respostas=[]

@app.route("/pergunta", methods=['POST'])
def cadastro_pergunta():
    pergunta=request.json
    lista_perguntas.append(pergunta)
    return (jsonify(pergunta),201)

@app.route("/pergunta",methods=['GET'])
def consulta_pergunta():
    if len(lista_perguntas) == 0:
        return lista_perguntas, 404
    else:
        return jsonify(lista_perguntas), 200


@app.route("/resposta", methods=['POST'])
def cadastra_resposta():
    info = request.json
    lista_respostas.append(info)
    return jsonify(info),201 

app.run(debug=True)