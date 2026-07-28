from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

from app.config import Config
from app.extensions import db, migrate, jwt, ma
from app.routes.auth import auth_bp
from app.routes.category_routes import category_bp
from app.routes.recipe_routes import recipe_bp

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

    # Import all models so SQLAlchemy registers them
    from app import models

    # Register Blueprints
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(category_bp, url_prefix="/api/categories")
    app.register_blueprint(recipe_bp, url_prefix="/api/recipes")

    
    @app.route("/")
    def home():
        return {
            "message": "Welcome to Recipe Hub API!"
        }

    return app