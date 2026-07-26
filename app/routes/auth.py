from flask import Blueprint, jsonify, request

from flask_jwt_extended import (
    create_access_token,
    get_jwt_identity,
    jwt_required
)

from app.extensions import db
from app.models.user import User
from app.schemas.user_schema import user_schema

# Create the authentication blueprint
auth_bp = Blueprint("auth", __name__)


@auth_bp.get("/")
def auth_home():
    """
    Temporary route to confirm that the authentication
    blueprint is working.
    """
    return jsonify({
        "message": "Authentication routes are working!"
    })


@auth_bp.post("/register")
def register():
    """
    Register a new user.
    """

    data = request.get_json()

    # Ensure request contains JSON
    if not data:
        return jsonify({
            "error": "Request body must be JSON."
        }), 400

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

    # Create new user
    user = User(
        first_name=data["first_name"],
        last_name=data["last_name"],
        email=data["email"]
    )

    # Hash the password
    user.set_password(data["password"])

    # Save to the database
    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "User registered successfully.",
        "user": user_schema.dump(user)
    }), 201


@auth_bp.post("/login")
def login():
    """
    Authenticate a user and return a JWT token.
    """

    data = request.get_json()

    # Ensure request contains JSON
    if not data:
        return jsonify({
            "error": "Request body must be JSON."
        }), 400

    # Check required fields
    if "email" not in data or "password" not in data:
        return jsonify({
            "error": "Email and password are required."
        }), 400

    # Find user
    user = User.query.filter_by(
        email=data["email"]
    ).first()

    # Verify credentials
    if user is None or not user.check_password(data["password"]):
        return jsonify({
            "error": "Invalid email or password."
        }), 401

    # Generate JWT token
    access_token = create_access_token(
        identity=str(user.user_id)
    )

    return jsonify({
        "message": "Login successful.",
        "access_token": access_token,
        "user": user_schema.dump(user)
    }), 200


@auth_bp.get("/me")
@jwt_required()
def get_current_user():
    """
    Return the currently authenticated user.
    """

    user_id = get_jwt_identity()

    user = User.query.get(user_id)

    if user is None:
        return jsonify({
            "error": "User not found."
        }), 404

    return jsonify(
        user_schema.dump(user)
    ), 200