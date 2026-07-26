from app.models import db


class Ingredient(db.Model):
    """
    Represents an ingredient that can be used in one or more recipes.
    """

    __tablename__ = "ingredients"

    ingredient_id = db.Column(
        db.Integer,
        primary_key=True
    )

    ingredient_name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    # Relationship
    recipe_ingredients = db.relationship(
        "RecipeIngredient",
        back_populates="ingredient",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Ingredient {self.ingredient_name}>"