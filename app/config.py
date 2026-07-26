import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "recipehub-secret-key")

    SQLALCHEMY_DATABASE_URI = "sqlite:///recipehub.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "recipehub-jwt-secret")