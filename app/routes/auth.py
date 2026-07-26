from flask import Blueprint

# Create the authentication blueprint
auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/", methods=["GET"])
def auth_home():
    return {
        "message": "Authentication routes are working!"
    }