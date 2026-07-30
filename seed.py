from app import create_app
from app.extensions import db
from app.models.category import Category


app = create_app()

with app.app_context():

    categories = [
        "Breakfast",
        "Lunch",
        "Dinner",
        "Dessert",
        "Healthy",
        "Snacks"
    ]

    for name in categories:

        existing_category = Category.query.filter_by(
            category_name=name
        ).first()

        if not existing_category:
            category = Category(
                category_name=name
            )

            db.session.add(category)

    db.session.commit()

    print("Categories added successfully!")