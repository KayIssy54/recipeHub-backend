import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "recipehub-secret-key")
    
    SQLALCHEMY_DATABASE_URI = os.getenv(
       "DATABASE_URL",
       "sqlite:///recipehub.db"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "recipehub-jwt-secret")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=1)