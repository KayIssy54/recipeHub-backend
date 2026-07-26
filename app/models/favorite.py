from datetime import datetime

from app.models import db


class Favorite(db.Model):
    """
    Represents a recipe saved by a user.
    """

    __tablename__ = "favorites"

    favorite_id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    recipe_id = db.Column(
        db.Integer,
        db.ForeignKey("recipes.recipe_id"),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Relationships
    user = db.relationship(
        "User",
        back_populates="favorites"
    )

    recipe = db.relationship(
        "Recipe",
        back_populates="favorites"
    )

    def __repr__(self):
        return (
            f"<Favorite User:{self.user_id} "
            f"Recipe:{self.recipe_id}>"
        )