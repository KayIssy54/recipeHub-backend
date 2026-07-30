from marshmallow import fields, validate

from app.schemas import ma
from app.models.recipe import Recipe

from app.schemas.user_schema import UserSchema
from app.schemas.category_schema import CategorySchema
from app.schemas.recipe_ingredient_schema import RecipeIngredientSchema
from app.schemas.instruction_schema import InstructionSchema
from app.schemas.review_schema import ReviewSchema


class RecipeSchema(ma.SQLAlchemySchema):
    """
    Schema for serializing and deserializing Recipe objects.
    """

    class Meta:
        model = Recipe
        load_instance = True

    # Primary key
    recipe_id = ma.auto_field(dump_only=True)

    # Recipe fields
    title = ma.auto_field(
        required=True,
        validate=validate.Length(min=3, max=150)
    )

    description = ma.auto_field(required=True)

    prep_time = ma.auto_field(required=True)
    
    prep_time_unit = ma.auto_field(required=True)

    cook_time = ma.auto_field(required=True)

    cook_time_unit = ma.auto_field(required=True)
    
    servings = ma.auto_field(required=True)

    image_url = ma.auto_field()

    created_at = ma.auto_field(dump_only=True)

    # Foreign keys (accepted on input only)
    user_id = ma.auto_field(dump_only=True)

    category_id = ma.auto_field(load_only=True)

    ingredients = fields.List(
        fields.Dict(),
        load_only=True
    )

    instructions = fields.List(
        fields.String(),
        load_only=True
    )
     

    # Nested relationships
    author = fields.Nested(
        UserSchema,
        attribute="user",
        dump_only=True
    )

    category = fields.Nested(
        CategorySchema,
        dump_only=True
    )

    recipe_ingredients = fields.Nested(
        RecipeIngredientSchema,
        many=True,
        dump_only=True
    )

    instructions_list= fields.Nested(
        InstructionSchema,
        many=True,
        attribute="instructions",
        dump_only=True
    )

    reviews = fields.Nested(
        ReviewSchema,
        many=True,
        dump_only=True
    )


recipe_schema = RecipeSchema()
recipes_schema = RecipeSchema(many=True)