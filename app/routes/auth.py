from flask import Blueprint, jsonify, request

from app.extensions import db
from app.models.user import User
from app.schemas.user_schema import user_schema

auth_bp = Blueprint("auth", __name__)


@auth_bp.get("/")
def auth_home():
    return jsonify({
        "message": "Authentication routes are working!"
    })


@auth_bp.post("/register")
def register():
    """
    Register a new user.
    """

    data = request.get_json()

    # Validate incoming data
    errors = user_schema.validate(data)

    if errors:
        return jsonify(errors), 400

    # Check if email already exists
    existing_user = User.query.filter_by(
        email=data["email"]
    ).first()

    if existing_user:
        return jsonify({
            "error": "Email already registered."
        }), 409

    # Create a new user
    user = User(
        first_name=data["first_name"],
        last_name=data["last_name"],
        email=data["email"]
    )

    # Hash the password
    user.set_password(data["password"])

    # Save to database
    db.session.add(user)
    db.session.commit()

    return user_schema.dump(user), 201