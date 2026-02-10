from flask import Blueprint, jsonify, request
from .services import CalculadoraPrestamo # Importamos la CLASE

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return jsonify({"estado": "API Chulquero v2 - POO Edition 🧐"})

@main.route('/api/simular-prestamo', methods=['POST'])
def simular():
    try:
        datos = request.get_json()
        
        # Validación básica de entrada
        if not datos:
            return jsonify({"error": "No se recibieron datos JSON"}), 400

        # Instanciamos la clase (Creamos el objeto)
        # Ojo: Convertimos tipos aquí por si mandan strings "100"
        calculadora = CalculadoraPrestamo(
            monto=float(datos.get('monto', 0)),
            tasa_anual=float(datos.get('tasa', 15)),
            plazo=int(datos.get('plazo', 0))
        )

        # Ejecutamos la lógica
        resultado = calculadora.calcular_tabla()
        
        return jsonify(resultado), 200

    except ValueError as e:
        # Aquí atrapamos los errores de validación de negocio (monto negativo, etc)
        return jsonify({"error": str(e)}), 400
        
    except Exception as e:
        # Aquí atrapamos cualquier otra cosa que explote (bug del servidor)
        return jsonify({"error_interno": "Algo salió mal en el servidor"}), 500