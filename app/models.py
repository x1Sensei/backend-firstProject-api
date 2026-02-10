from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from .db import db

class Prestamo(db.Model):
    __tablename__ = 'prestamos'

    id = db.Column(db.Integer, primary_key=True)
    monto = db.Column(db.Float, nullable=False)
    plazo = db.Column(db.Integer, nullable=False)
    tasa = db.Column(db.Float, nullable=False)
    cuota_mensual = db.Column(db.Float, nullable=False)
    total_a_pagar = db.Column(db.Float, nullable=False)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        """Convierte el objeto a un diccionario para devolverlo en JSON"""
        return {
            "id": self.id,
            "monto": self.monto,
            "plazo": self.plazo,
            "tasa": self.tasa,
            "cuota": self.cuota_mensual,
            "total": self.total_a_pagar,
            "fecha": self.fecha_creacion.isoformat()
        }
        
class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False) # ¡Encriptada!

    def set_password(self, password):
        """Encripta la contraseña antes de guardarla"""
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        """Verifica si la contraseña es correcta"""
        return check_password_hash(self.password_hash, password)