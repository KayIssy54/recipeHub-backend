from app.models import db


class RecipeIngredient(db.Model):
    """
    Links recipes with their ingredients.
    """

    __tablename__ = "recipe_ingredients"

    recipe_ingredient_id = db.Column(
        db.Integer,
        primary_key=True
    )

    recipe_id = db.Column(
        db.Integer,
        db.ForeignKey("recipes.recipe_id"),
        nullable=False
    )

    ingredient_id = db.Column(
        db.Integer,
        db.ForeignKey("ingredients.ingredient_id"),
        nullable=False
    )

    quantity = db.Column(
        db.String(50),
        nullable=False
    )

    unit = db.Column(
        db.String(50),
        nullable=False
    )

    # Relationships
    recipe = db.relationship(
        "Recipe",
        back_populates="recipe_ingredients"
    )

    ingredient = db.relationship(
        "Ingredient",
        back_populates="recipe_ingredients"
    )

    def __repr__(self):
        return (
            f"<RecipeIngredient "
            f"{self.quantity} {self.unit}>"
        )