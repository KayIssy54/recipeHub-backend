from marshmallow import fields, validate

from app.schemas import ma
from app.models.user import User


class UserSchema(ma.SQLAlchemySchema):
    """
    Schema for serializing and deserializing User objects.
    """

    class Meta:
        model = User
        load_instance = True

    # Read-only fields (returned by the API)
    user_id = ma.auto_field(dump_only=True)

    created_at = ma.auto_field(dump_only=True)

    # Required user information
    first_name = ma.auto_field(
        required=True,
        validate=validate.Length(min=2, max=50)
    )

    last_name = ma.auto_field(
        required=True,
        validate=validate.Length(min=2, max=50)
    )

    email = fields.Email(
        required=True
    )


    password = fields.String(
        required=True,
        load_only=True,
        validate=validate.Length(min=8)
    )


# Schema for a single user
user_schema = UserSchema()

# Schema for multiple users
users_schema = UserSchema(many=True)