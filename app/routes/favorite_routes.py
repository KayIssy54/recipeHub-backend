from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from app.extensions import db
from app.models.favorite import Favorite
from app.models.recipe import Recipe


favorite_bp = Blueprint(
    "favorites",
    __name__
)


# Add favorite
@favorite_bp.post("/<int:recipe_id>")
@jwt_required()
def add_favorite(recipe_id):

    user_id = int(get_jwt_identity())

    existing = Favorite.query.filter_by(
        user_id=user_id,
        recipe_id=recipe_id
    ).first()

    if existing:
        return jsonify({
            "message": "Already saved"
        }), 200


    favorite = Favorite(
        user_id=user_id,
        recipe_id=recipe_id
    )

    db.session.add(favorite)
    db.session.commit()


    return jsonify({
        "message": "Recipe added to favorites"
    }), 201



# Remove favorite
@favorite_bp.delete("/<int:recipe_id>")
@jwt_required()
def remove_favorite(recipe_id):

    user_id = int(get_jwt_identity())


    favorite = Favorite.query.filter_by(
        user_id=user_id,
        recipe_id=recipe_id
    ).first()


    if favorite:
        db.session.delete(favorite)
        db.session.commit()


    return jsonify({
        "message": "Removed from favorites"
    }), 200



# Get my favorites
@favorite_bp.get("/")
@jwt_required()
def get_favorites():

    user_id = int(get_jwt_identity())


    favorites = Favorite.query.filter_by(
        user_id=user_id
    ).all()


    recipes = [
        favorite.recipe
        for favorite in favorites
    ]


    return jsonify([
        {
            "recipe_id": recipe.recipe_id,
            "title": recipe.title,
            "image_url": recipe.image_url,
            "category": {
                "category_name": recipe.category.category_name
            }
        }
        for recipe in recipes
    ]), 200