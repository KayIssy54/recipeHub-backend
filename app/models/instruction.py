from app.models import db


class Instruction(db.Model):
    """
    Represents a single cooking step for a recipe.
    """

    __tablename__ = "instructions"

    instruction_id = db.Column(
        db.Integer,
        primary_key=True
    )

    recipe_id = db.Column(
        db.Integer,
        db.ForeignKey("recipes.recipe_id"),
        nullable=False
    )

    step_number = db.Column(
        db.Integer,
        nullable=False
    )

    step_description = db.Column(
        db.Text,
        nullable=False
    )

    # Relationship
    recipe = db.relationship(
        "Recipe",
        back_populates="instructions"
    )

    def __repr__(self):
        return f"<Instruction Step {self.step_number}>"