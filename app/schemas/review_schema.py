from marshmallow import fields

from app.schemas import ma
from app.models.review import Review

from app.schemas.user_schema import UserSchema


class ReviewSchema(ma.SQLAlchemySchema):
    """
    Schema for Review objects.
    """

    class Meta:
        model = Review
        load_instance = True

    review_id = ma.auto_field(dump_only=True)

    rating = ma.auto_field(required=True)

    comment = ma.auto_field(required=True)

    created_at = ma.auto_field(dump_only=True)

    user = fields.Nested(
        UserSchema,
        dump_only=True
    )


review_schema = ReviewSchema()
reviews_schema = ReviewSchema(many=True)