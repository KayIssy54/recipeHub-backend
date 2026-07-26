from datetime import datetime

from app.models import db


class Review(db.Model):
    """
    Represents a user's review for a recipe.
    """

    __tablename__ = "reviews"

    review_id = db.Column(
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

    rating = db.Column(
        db.Integer,
        nullable=False
    )

    comment = db.Column(
        db.Text,
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Relationships
    user = db.relationship(
        "User",
        back_populates="reviews"
    )

    recipe = db.relationship(
        "Recipe",
        back_populates="reviews"
    )

    def __repr__(self):
        return f"<Review {self.review_id}>"