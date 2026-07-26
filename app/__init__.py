from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

from app.config import Config
from app.extensions import db, migrate, jwt, ma

load_dotenv()


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    # Enable CORS for the React frontend
    CORS(app)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    ma.init_app(app)

    @app.route("/")
    def home():
        return {
            "message": "Welcome to Recipe Hub API!"
        }

    return app