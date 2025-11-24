from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def index():
    return jsonify({"mensagem": "API simples no Render"})

@app.route("/ping")
def ping():
    return jsonify({"pong": True})
