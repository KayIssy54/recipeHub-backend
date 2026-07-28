from flask import Blueprint, jsonify, request

from app.extensions import db
from app.models.recipe import Recipe
from app.models.user import User
from app.models.category import Category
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

@recipe_bp.post("/")
def create_recipe():
    """
    Create a new recipe.
    """

    data = request.get_json()

    # Ensure request contains JSON
    if not data:
        return jsonify({
            "error": "Request body must be JSON."
        }), 400

    # Validate incoming data
    errors = recipe_schema.validate(data)

    if errors:
        return jsonify(errors), 400

    # Check if the user exists
    user = User.query.get(data["user_id"])

    if user is None:
        return jsonify({
            "error": "User not found."
        }), 404

    # Check if the category exists
    category = Category.query.get(data["category_id"])

    if category is None:
        return jsonify({
            "error": "Category not found."
        }), 404

    # Create the recipe
    recipe = Recipe(
        title=data["title"],
        description=data["description"],
        prep_time=data["prep_time"],
        cook_time=data["cook_time"],
        servings=data["servings"],
        image_url=data.get("image_url"),
        user_id=data["user_id"],
        category_id=data["category_id"]
    )

    db.session.add(recipe)
    db.session.commit()

    return jsonify({
        "message": "Recipe created successfully.",
        "recipe": recipe_schema.dump(recipe)
    }), 201

@recipe_bp.put("/<int:recipe_id>")
def update_recipe(recipe_id):
    

    recipe = Recipe.query.get(recipe_id)

    if recipe is None:
        return jsonify({
            "error": "Recipe not found."
        }), 404

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body must be JSON."
        }), 400

    errors = recipe_schema.validate(data, partial=True)

    if errors:
        return jsonify(errors), 400

    # Update only the fields that were sent
    if "title" in data:
        recipe.title = data["title"]

    if "description" in data:
        recipe.description = data["description"]

    if "prep_time" in data:
        recipe.prep_time = data["prep_time"]

    if "cook_time" in data:
        recipe.cook_time = data["cook_time"]

    if "servings" in data:
        recipe.servings = data["servings"]

    if "image_url" in data:
        recipe.image_url = data["image_url"]

    if "category_id" in data:
        category = Category.query.get(data["category_id"])

        if category is None:
            return jsonify({
                "error": "Category not found."
            }), 404

        recipe.category_id = data["category_id"]

    db.session.commit()

    return jsonify({
        "message": "Recipe updated successfully.",
        "recipe": recipe_schema.dump(recipe)
    }), 200

@recipe_bp.delete("/<int:recipe_id>")
def delete_recipe(recipe_id):
    

    recipe = Recipe.query.get(recipe_id)

    if recipe is None:
        return jsonify({
            "error": "Recipe not found."
        }), 404

    db.session.delete(recipe)
    db.session.commit()

    return jsonify({
        "message": "Recipe deleted successfully."
    }), 200   