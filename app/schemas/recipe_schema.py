from marshmallow import validate

from app.schemas import ma
from app.models.recipe import Recipe


class RecipeSchema(ma.SQLAlchemySchema):
    """
    Schema for serializing and deserializing Recipe objects.
    """

    class Meta:
        model = Recipe
        load_instance = True

    recipe_id = ma.auto_field(dump_only=True)

    title = ma.auto_field(
        required=True,
        validate=validate.Length(min=3, max=150)
    )

    description = ma.auto_field(required=True)

    prep_time = ma.auto_field(required=True)

    cook_time = ma.auto_field(required=True)

    servings = ma.auto_field(required=True)

    image_url = ma.auto_field()

    user_id = ma.auto_field(required=True)

    category_id = ma.auto_field(required=True)

    created_at = ma.auto_field(dump_only=True)


# Single recipe
recipe_schema = RecipeSchema()

# Multiple recipes
recipes_schema = RecipeSchema(many=True)