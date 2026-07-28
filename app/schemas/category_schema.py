from marshmallow import validate

from app.schemas import ma
from app.models.category import Category


class CategorySchema(ma.SQLAlchemySchema):
    """
    Schema for Category objects.
    """

    class Meta:
        model = Category
        load_instance = True

    category_id = ma.auto_field(dump_only=True)

    category_name = ma.auto_field(
        required=True,
        validate=validate.Length(min=2, max=100)
    )

    description = ma.auto_field()


category_schema = CategorySchema()
categories_schema = CategorySchema(many=True)