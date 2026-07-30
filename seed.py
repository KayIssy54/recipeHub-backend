from app import create_app
from app.extensions import db
from app.models.user import User
from app.models.category import Category
from app.models.recipe import Recipe
from app.models.ingredient import Ingredient
from app.models.recipe_ingredient import RecipeIngredient
from app.models.instruction import Instruction
from app.models.review import Review
from app.models.favorite import Favorite

app = create_app()

with app.app_context():
    print("Clearing existing data...")
    Favorite.query.delete()
    Review.query.delete()
    Instruction.query.delete()
    RecipeIngredient.query.delete()
    Recipe.query.delete()
    Ingredient.query.delete()
    Category.query.delete()
    User.query.delete()

    breakfast = Category(category_name="Breakfast")
    lunch = Category(category_name="Lunch")
    dinner = Category(category_name="Dinner")
    dessert = Category(category_name="Dessert")
    healthy = Category(category_name="Healthy")
    snacks = Category(category_name="Snacks")
    db.session.add_all([breakfast,lunch,dinner,dessert,healthy,snacks])

    user = User(
        first_name="Demo",
        last_name="User",
        email="demo@example.com"
    )
    user.set_password("password123")
    db.session.add(user)
    db.session.commit()

    flour = Ingredient(ingredient_name="Flour")
    sugar = Ingredient(ingredient_name="Sugar")
    eggs = Ingredient(ingredient_name="Eggs")
    cocoa = Ingredient(ingredient_name="Cocoa Powder")
    butter = Ingredient(ingredient_name="Butter")
    db.session.add_all([flour,sugar,eggs,cocoa,butter])
    db.session.commit()

    recipe = Recipe(
        user_id=user.user_id,
        category_id=dessert.category_id,
        title="Chocolate Cake",
        description="Rich homemade chocolate cake.",
        prep_time=20,
        cook_time=40,
        servings=8,
        image_url="https://images.unsplash.com/photo-1578985545062-69928b1d9587"
    )
    db.session.add(recipe)
    db.session.commit()

    db.session.add_all([
        RecipeIngredient(recipe_id=recipe.recipe_id, ingredient_id=flour.ingredient_id, quantity="2", unit="cups"),
        RecipeIngredient(recipe_id=recipe.recipe_id, ingredient_id=sugar.ingredient_id, quantity="1.5", unit="cups"),
        RecipeIngredient(recipe_id=recipe.recipe_id, ingredient_id=eggs.ingredient_id, quantity="2", unit="pcs"),
        RecipeIngredient(recipe_id=recipe.recipe_id, ingredient_id=cocoa.ingredient_id, quantity="0.5", unit="cup"),
        RecipeIngredient(recipe_id=recipe.recipe_id, ingredient_id=butter.ingredient_id, quantity="100", unit="g"),
    ])

    steps=[
        "Mix dry ingredients.",
        "Add wet ingredients.",
        "Pour into baking tin.",
        "Bake at 180°C for 40 minutes.",
        "Cool before serving."
    ]
    for i,s in enumerate(steps,1):
        db.session.add(Instruction(recipe_id=recipe.recipe_id, step_number=i, step_description=s))

    db.session.add(Review(
        user_id=user.user_id,
        recipe_id=recipe.recipe_id,
        rating=5,
        comment="Amazing recipe!"
    ))

    db.session.add(Favorite(
        user_id=user.user_id,
        recipe_id=recipe.recipe_id
    ))

    db.session.commit()
    print("Seed completed successfully.")