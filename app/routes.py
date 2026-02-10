from flask import Blueprint, jsonify

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return jsonify({
        "mensaje": "Bienvenido al Chulquero Digital API",
        "estado": "Conectado",
        "version": "1.0.0"
    })

@main.route('/api/info')
def info():
    return jsonify({
        "autor": "Jimmy Izurieta",
        "tech": "Flask Factory Pattern"
    })