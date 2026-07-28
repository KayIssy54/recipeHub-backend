from marshmallow import fields

from app.schemas import ma
from app.models.recipe_ingredient import RecipeIngredient

from app.schemas.ingredient_schema import IngredientSchema


class RecipeIngredientSchema(ma.SQLAlchemySchema):
    """
    Schema for RecipeIngredient objects.
    """

    class Meta:
        model = RecipeIngredient
        load_instance = True

    recipe_ingredient_id = ma.auto_field(dump_only=True)

    quantity = ma.auto_field()

    unit = ma.auto_field()

    ingredient = fields.Nested(
        IngredientSchema,
        dump_only=True
    )


recipe_ingredient_schema = RecipeIngredientSchema()
recipe_ingredients_schema = RecipeIngredientSchema(many=True)