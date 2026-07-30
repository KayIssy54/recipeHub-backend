from datetime import datetime

from app.models import db


class Recipe(db.Model):
    """
    Represents a recipe created by a user.
    """

    __tablename__ = "recipes"

    recipe_id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    category_id = db.Column(
        db.Integer,
        db.ForeignKey("categories.category_id"),
        nullable=False
    )

    title = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=False
    )

    prep_time = db.Column(
        db.Integer,
        nullable=False
    )

    cook_time = db.Column(
        db.Integer,
        nullable=False
    )
    
    prep_time_unit = db.Column(
        db.String(20),
        nullable=False,
        default="minutes"
    )
    
    cook_time_unit = db.Column(
        db.String(20),
        nullable=False,
        default="minutes"
    )

    servings = db.Column(
        db.Integer,
        nullable=False
    )

    image_url = db.Column(
        db.String(255),
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Relationships

    user = db.relationship(
        "User",
        back_populates="recipes"
    )

    category = db.relationship(
        "Category",
        back_populates="recipes"
    )

    instructions = db.relationship(
        "Instruction",
        back_populates="recipe",
        cascade="all, delete-orphan"
    )

    recipe_ingredients = db.relationship(
        "RecipeIngredient",
        back_populates="recipe",
        cascade="all, delete-orphan"
    )

    reviews = db.relationship(
        "Review",
        back_populates="recipe",
        cascade="all, delete-orphan"
    )

    favorites = db.relationship(
        "Favorite",
        back_populates="recipe",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Recipe {self.title}>"