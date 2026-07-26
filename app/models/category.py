from app.models import db


class Category(db.Model):
    """
    Represents a recipe category.
    """

    __tablename__ = "categories"

    category_id = db.Column(
        db.Integer,
        primary_key=True
    )

    category_name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    # Relationship
    recipes = db.relationship(
        "Recipe",
        back_populates="category",
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Category {self.category_name}>"