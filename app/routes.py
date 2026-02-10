from flask import Blueprint, jsonify, request
from .services import CalculadoraPrestamo
from .models import Prestamo  # <-- Importamos el modelo
from .db import db            # <-- Importamos la conexión a la BD
from flask_jwt_extended import jwt_required, get_jwt_identity

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return jsonify({"estado": "API Chulquero v3 - Con Persistencia 💾"})

@main.route('/api/simular-prestamo', methods=['POST'])
def simular():
    """
    Simula un préstamo y genera la tabla de amortización.
    ---
    tags:
      - Préstamos
    parameters:
      - name: body
        in: body
        required: true
        schema:
          type: object
          properties:
            monto:
              type: number
              example: 1000
            plazo:
              type: integer
              example: 12
            tasa:
              type: number
              example: 15.5
    responses:
      200:
        description: Tabla de amortización generada exitosamente
      400:
        description: Error en los datos de entrada
    """
    try:
        datos = request.get_json()
        
        # 1. Validar y Calcular (Igual que antes)
        calculadora = CalculadoraPrestamo(
            monto=float(datos.get('monto', 0)),
            tasa_anual=float(datos.get('tasa', 15)),
            plazo=int(datos.get('plazo', 0))
        )
        resultado = calculadora.calcular_tabla()
        
        # 2. LA MAGIA: Guardar en Base de Datos 🪄
        nuevo_prestamo = Prestamo(
            monto=calculadora.monto,
            plazo=calculadora.plazo,
            tasa=calculadora.tasa_anual,
            cuota_mensual=resultado['resumen']['cuota_promedio'],
            total_a_pagar=resultado['resumen']['total_a_pagar']
        )

        db.session.add(nuevo_prestamo) # Lo ponemos en la fila
        db.session.commit()            # ¡Guardar cambios permanentemente!

        # 3. Agregamos el ID generado al resultado para que el usuario sepa
        resultado['id_prestamo'] = nuevo_prestamo.id
        
        return jsonify(resultado), 201  # 201 = Created

    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    except Exception as e:
        db.session.rollback() # Si algo falla, deshacemos cambios en BD
        return jsonify({"error_interno": str(e)}), 500

# --- NUEVA RUTA: VER EL HISTORIAL ---
@main.route('/api/historial', methods=['GET'])
@jwt_required()  # Solo usuarios autenticados pueden ver el historial
def historial():

    usuario_actual = get_jwt_identity() # Aquí podríamos filtrar por usuario si tuviéramos esa relación en la BD
    print(f"Usuario {usuario_actual} accedió al historial") # Para debug, ver en consola quién accede
    # Hacemos un SELECT * FROM prestamos
    todos_los_prestamos = Prestamo.query.all()
    
    # Convertimos la lista de objetos a JSON
    lista_json = [p.to_dict() for p in todos_los_prestamos]
    
    return jsonify(lista_json), 200