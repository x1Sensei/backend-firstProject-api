from flask import Flask
from flask_jwt_extended import JWTManager
from flasgger import Swagger # <--- IMPORTAR
from config import Config
from .db import db
from flask_cors import CORS

from werkzeug.middleware.proxy_fix import ProxyFix

def create_app():
    app = Flask(__name__)
    app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1) # <--- PARA RENDER

    CORS(app) # <--- PARA PERMITIR PETICIONES DESDE EL FRONTEND

    app.config.from_object(Config)

    # Configuración de Swagger para que se vea bonito
    swagger_config = {
        "headers": [],
        "specs": [
            {
                "endpoint": 'apispec_1',
                "route": '/apispec_1.json',
                "rule_filter": lambda rule: True,  # all in
                "model_filter": lambda tag: True,  # all in
            }
        ],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/apidocs/" # <--- AQUÍ ENTRARÁS
    }

    db.init_app(app)
    jwt = JWTManager(app)
    swagger = Swagger(app, config=swagger_config) # <--- INICIAR

    from .routes import main
    app.register_blueprint(main)
    
    from .auth import auth_bp
    app.register_blueprint(auth_bp)

    with app.app_context():
        from . import models
        db.create_all()

    return app