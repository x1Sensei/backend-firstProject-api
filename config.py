import os

class Config:
    # TRUCAZO PARA RENDER:
    # Render te da la URL como 'postgres://', pero SQLAlchemy necesita 'postgresql://'
    # Así que hacemos un reemplazo rápido si es necesario.
    uri = os.environ.get('DATABASE_URL')
    if uri and uri.startswith("postgres://"):
        uri = uri.replace("postgres://", "postgresql://", 1)

    # Formato: postgresql://usuario:password@servidor:puerto/nombre_db
    SQLALCHEMY_DATABASE_URI = uri or 'postgresql://usuario_chulquero:password_secreto@db:5432/chulquero_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # NUEVO: La clave secreta para firmar los tokens (en prod esto va en .env)
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'super-secreto-cambiar-en-produccion'
