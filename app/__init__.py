from flask import Flask
from flask_cors import CORS
from flask import send_from_directory 
from dotenv import load_dotenv
import os

from app.config import Config
from app.extensions import db, migrate, jwt, ma
from app.routes.auth import auth_bp
from app.routes.category_routes import category_bp
from app.routes.recipe_routes import recipe_bp
from app.routes.upload import upload_bp
from app.routes.favorite_routes import favorite_bp
from app.routes.review_routes import review_bp
load_dotenv()


def create_app():
    app = Flask(__name__)

    app.config["UPLOAD_FOLDER"] = os.path.join(
       os.getcwd(),
       "uploads"
    ) 
    app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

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

    app.register_blueprint(
        upload_bp,
        url_prefix="/api/upload"
    )

    app.register_blueprint(
        favorite_bp,
        url_prefix="/api/favorites"
    )

    app.register_blueprint(
    review_bp,
    url_prefix="/api/reviews"
    )

    @app.route("/")
    def home():
        return {
            "message": "Welcome to Recipe Hub API!"
        }

    @app.route("/uploads/<filename>")
    def uploaded_file(filename):
        return send_from_directory(
            app.config["UPLOAD_FOLDER"],
            filename
        )

    return app