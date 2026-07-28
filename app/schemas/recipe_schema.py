from marshmallow import fields, validate

from app.schemas import ma
from app.models.recipe import Recipe

from app.schemas.user_schema import UserSchema
from app.schemas.category_schema import CategorySchema


class RecipeSchema(ma.SQLAlchemySchema):
    """
    Schema for Recipe objects.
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

    created_at = ma.auto_field(dump_only=True)

    user_id = ma.auto_field(load_only=True)

    category_id = ma.auto_field(load_only=True)

    author = fields.Nested(
        UserSchema,
        attribute="user",
        dump_only=True
    )

    category = fields.Nested(
        CategorySchema,
        dump_only=True
    )


recipe_schema = RecipeSchema()
recipes_schema = RecipeSchema(many=True)