from flask import Blueprint, jsonify, request

from app.extensions import db
from app.models.recipe import Recipe
from app.schemas.recipe_schema import (
    recipe_schema,
    recipes_schema
)

recipe_bp = Blueprint(
    "recipes",
    __name__
)

@recipe_bp.get("/")
def get_recipes():
    """
    Return all recipes.
    """

    recipes = Recipe.query.order_by(
        Recipe.created_at.desc()
    ).all()

    return jsonify(
        recipes_schema.dump(recipes)
    ), 200

@recipe_bp.get("/<int:recipe_id>")
def get_recipe(recipe_id):
    """
    Return a single recipe.
    """

    recipe = Recipe.query.get(recipe_id)

    if recipe is None:
        return jsonify({
            "error": "Recipe not found."
        }), 404

    return jsonify(
        recipe_schema.dump(recipe)
    ), 200