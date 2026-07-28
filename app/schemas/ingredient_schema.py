from marshmallow import validate

from app.schemas import ma
from app.models.ingredient import Ingredient


class IngredientSchema(ma.SQLAlchemySchema):
    """
    Schema for Ingredient objects.
    """

    class Meta:
        model = Ingredient
        load_instance = True

    ingredient_id = ma.auto_field(dump_only=True)

    ingredient_name = ma.auto_field(
        required=True,
        validate=validate.Length(min=2, max=100)
    )


ingredient_schema = IngredientSchema()
ingredients_schema = IngredientSchema(many=True)