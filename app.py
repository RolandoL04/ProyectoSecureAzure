from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Practica DevSecOps en Azure"

@app.route("/health")
def health():
    return jsonify(status="ok")
