from flask import Blueprint, jsonify, request
from flask_jwt_extended import (
    jwt_required,
    get_jwt_identity
)

from app.extensions import db
from app.models.recipe import Recipe
from app.models.user import User
from app.models.category import Category
from app.models.ingredient import Ingredient
from app.models.recipe_ingredient import RecipeIngredient
from app.models.instruction import Instruction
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
@recipe_bp.get("/my-recipes")
@jwt_required()
def get_my_recipes():
    """
    Return only the logged-in user's recipes.
    """

    current_user_id = int(get_jwt_identity())

    recipes = Recipe.query.filter_by(
        user_id=current_user_id
    ).order_by(
        Recipe.created_at.desc()
    ).all()

    return jsonify(
        recipes_schema.dump(recipes)
    ), 200
    
@recipe_bp.post("/")
@jwt_required()
def create_recipe():

    """
    Create a new recipe.
    """

    data = request.get_json()
    current_user_id = int(get_jwt_identity())
    user = User.query.get(current_user_id)

    if user is None:
        return jsonify({
            "error": "User not found."
        }), 404

    if not data:
        return jsonify({
            "error": "Request body must be JSON."
        }), 400

    if not data.get("title"):
       return jsonify({
           "error": "Recipe title is required."
       }), 400

    if not data.get("ingredients"):
       return jsonify({
           "error": "At least one ingredient is required."
       }), 400

    if not data.get("description"):
       return jsonify({
           "error": "Recipe description is required."
       }), 400

    if "prep_time" not in data:
       return jsonify({
           "error": "Preparation time is required."
       }), 400

    if data["prep_time"] <= 0:
        return jsonify({
            "error": "Preparation time must be greater than 0."
        }), 400

    if "cook_time" not in data:
        return jsonify({
            "error": "Cooking time is required."
        }), 400

    if data["cook_time"] <=0:
       return jsonify({
           "error": "Cooking time must be greater than 0"
       }), 400

    if "servings" not in data:
        return jsonify({
            "error": "Number of servings is required."
        }), 400

    if data["servings"] <=0:
       return jsonify({
           "error": "Number of servings must be greater than 0"
       }), 400

    if not data.get("instructions"):
       return jsonify({
           "error": "At least one instruction is required."
       }), 400


    # Validate incoming data
    errors = recipe_schema.validate(data)

    if errors:
        return jsonify(errors), 400

  

    # Check if the category exists
    print("FULL REQUEST DATA:", data)
    print("CATEGORY ID RECEIVED:", data.get("category_id"))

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
        prep_time_unit=data["prep_time_unit"],
        cook_time=data["cook_time"],
        cook_time_unit=data["cook_time_unit"],
        servings=data["servings"],
        image_url=data.get("image_url"),
        user_id=current_user_id,
        category_id=data["category_id"]
    )

    db.session.add(recipe)
    db.session.flush()

    # Save ingredients
    for item in data.get("ingredients", []):

        ingredient = Ingredient.query.filter_by(
            ingredient_name=item["name"]
        ).first()

        if ingredient is None:
            ingredient = Ingredient(
                ingredient_name=item["name"]
            )

            db.session.add(ingredient)
            db.session.flush()

        recipe_ingredient = RecipeIngredient(
            recipe_id=recipe.recipe_id,
            ingredient_id=ingredient.ingredient_id,
            quantity=item["quantity"],
            unit=item["unit"]
        )

        db.session.add(recipe_ingredient)

    # Save instructions
    for index, step in enumerate(
        data.get("instructions", []),
        start=1
   ):

        instruction = Instruction(
            recipe_id=recipe.recipe_id,
            step_number=index,
            step_description=step
    )

        db.session.add(instruction) 

    db.session.commit() 


    return jsonify({
        "message": "Recipe created successfully.",
        "recipe": recipe_schema.dump(recipe)
    }), 201

@recipe_bp.put("/<int:recipe_id>")
@jwt_required()
def update_recipe(recipe_id):

    recipe = Recipe.query.get(recipe_id)

    if recipe is None:
        return jsonify({
            "error": "Recipe not found."
         }), 404   

    current_user_id = int(get_jwt_identity())

    if recipe.user_id != current_user_id:
        return jsonify({
            "error": "You can only edit your own recipes."
        }), 403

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

    if "prep_time_unit" in data:
        recipe.prep_time_unit = data["prep_time_unit"]

    if "cook_time" in data:
        recipe.cook_time = data["cook_time"]

    if "cook_time_unit" in data:
        recipe.cook_time_unit = data["cook_time_unit"]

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


    if "ingredients" in data:

        # Remove old ingredients
        RecipeIngredient.query.filter_by(
            recipe_id=recipe.recipe_id
        ).delete(
            synchronize_session=False
        )    


        # Add new ingredients
        for item in data["ingredients"]:

            ingredient = Ingredient.query.filter_by(
                ingredient_name=item["name"]
            ).first()

            if ingredient is None:
                   ingredient = Ingredient(
                       ingredient_name=item["name"]
                   )

                   db.session.add(ingredient)
                   db.session.flush()


            recipe_ingredient = RecipeIngredient(
                recipe_id=recipe.recipe_id,
                ingredient_id=ingredient.ingredient_id,
                quantity=item["quantity"],
                unit=item["unit"]
            )

            db.session.add(recipe_ingredient)


    if "instructions" in data:

        Instruction.query.filter_by(
            recipe_id=recipe.recipe_id
        ).delete()
             


        for index, step in enumerate(
            data["instructions"],
            start=1
        ):

            instruction = Instruction(
                recipe_id=recipe.recipe_id,
                step_number=index,
                step_description=step
            )

            db.session.add(instruction)

    db.session.commit()

    return jsonify({
        "message": "Recipe updated successfully.",
        "recipe": recipe_schema.dump(recipe)
    }), 200

@recipe_bp.delete("/<int:recipe_id>")
@jwt_required()
def delete_recipe(recipe_id):
    

    recipe = Recipe.query.get(recipe_id)

    if recipe is None:
        return jsonify({
            "error": "Recipe not found."
        }), 404

    current_user_id = int(get_jwt_identity())

    if recipe.user_id != current_user_id:
       return jsonify({
           "error": "You can only delete your own recipes."
        }), 403

    db.session.delete(recipe)
    db.session.commit()

    return jsonify({
        "message": "Recipe deleted successfully."
    }), 200   