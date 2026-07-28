from marshmallow import fields

from app.schemas import ma
from app.models.user import User


class UserSchema(ma.SQLAlchemySchema):
    """
    Schema for serializing and deserializing User objects.
    """

    class Meta:
        model = User
        load_instance = True

    user_id = ma.auto_field(dump_only=True)
    first_name = ma.auto_field(required=True)
    last_name = ma.auto_field(required=True)
    email = ma.auto_field(required=True)
    created_at = ma.auto_field(dump_only=True)

    # Only used when registering or logging in
    password = fields.String(
        load_only=True,
        required=False
    )


user_schema = UserSchema()
users_schema = UserSchema(many=True)