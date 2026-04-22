from flask import Flask
from config import Config
from routes.inventory import inventory_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    app.register_blueprint(inventory_bp, url_prefix="/items")

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)