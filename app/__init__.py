from flask import Flask

def create_app():
    app = Flask(__name__)

    # Aquí vamos a registrar las rutas (Blueprints)
    from .routes import main
    app.register_blueprint(main)

    return app