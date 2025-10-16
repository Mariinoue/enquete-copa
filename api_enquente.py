from flask import Flask, jsonify, request

pergunta = {
    "numero": 1,
    "textp": "O Brasil é favorito para ganhar a Copa?",
    "tipo": "UNICA",
    "alternativa": ["Sim","Não"]
}

app = Flask(__name__)

app.run(debug=True)