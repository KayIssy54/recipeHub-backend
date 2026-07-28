from flask import Blueprint, jsonify, request

from app.extensions import db
from app.models.category import Category
from app.schemas.category_schema import (
    category_schema,
    categories_schema
)

category_bp = Blueprint(
    "categories",
    __name__
)

@category_bp.get("/")
def get_categories():
    """
    Return all recipe categories.
    """

    categories = Category.query.order_by(
        Category.category_name
    ).all()

    return jsonify(
        categories_schema.dump(categories)
    ), 200

@category_bp.post("/")
def create_category():
    """
    Create a new recipe category.
    """

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body must be JSON."
        }), 400

    errors = category_schema.validate(data)

    if errors:
        return jsonify(errors), 400

    existing_category = Category.query.filter_by(
        category_name=data["category_name"]
    ).first()

    if existing_category:
        return jsonify({
            "error": "Category already exists."
        }), 409

    category = Category(
        category_name=data["category_name"],
        description=data.get("description")
    )

    db.session.add(category)
    db.session.commit()

    return jsonify({
        "message": "Category created successfully.",
        "category": category_schema.dump(category)
    }), 201   