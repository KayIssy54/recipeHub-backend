from app import create_app
from app.models import db

from app.models.user import User
from app.models.category import Category
from app.models.ingredient import Ingredient
from app.models.recipe import Recipe
from app.models.recipe_ingredient import RecipeIngredient
from app.models.instruction import Instruction
from app.models.review import Review
from app.models.favorite import Favorite

app = create_app()

with app.app_context():

    Favorite.query.delete()
    Review.query.delete()
    Instruction.query.delete()
    RecipeIngredient.query.delete()
    Recipe.query.delete()
    Ingredient.query.delete()
    Category.query.delete()
    User.query.delete()

    db.session.commit()

    joy = User(
        first_name="Joy",
        last_name="Mwongera",
        email="joy@example.com"
    )
    joy.set_password("password123")

    john = User(
        first_name="John",
        last_name="Kamau",
        email="john@example.com"
    )
    john.set_password("password123")

    mary = User(
        first_name="Mary",
        last_name="Wanjiku",
        email="mary@example.com"
    )
    mary.set_password("password123")

    db.session.add_all([joy, john, mary])
    db.session.commit()


    breakfast = Category(
        category_name="Breakfast",
        description="Morning meals"
    )

    lunch = Category(
        category_name="Lunch",
        description="Midday meals"
    )

    dinner = Category(
        category_name="Dinner",
        description="Evening meals"
    )

    dessert = Category(
        category_name="Dessert",
        description="Sweet treats"
    )

    healthy = Category(
        category_name="Healthy",
        description="Nutritious meals"
    )

    db.session.add_all([
        breakfast,
        lunch,
        dinner,
        dessert,
        healthy
    ])

    db.session.commit()

    flour = Ingredient(ingredient_name="Flour")
    sugar = Ingredient(ingredient_name="Sugar")
    salt = Ingredient(ingredient_name="Salt")
    butter = Ingredient(ingredient_name="Butter")
    milk = Ingredient(ingredient_name="Milk")
    eggs = Ingredient(ingredient_name="Eggs")
    cocoa = Ingredient(ingredient_name="Cocoa Powder")
    baking_powder = Ingredient(ingredient_name="Baking Powder")
    vanilla = Ingredient(ingredient_name="Vanilla Extract")
    chicken = Ingredient(ingredient_name="Chicken Breast")
    rice = Ingredient(ingredient_name="Rice")
    onion = Ingredient(ingredient_name="Onion")
    garlic = Ingredient(ingredient_name="Garlic")
    tomatoes = Ingredient(ingredient_name="Tomatoes")
    pasta = Ingredient(ingredient_name="Pasta")
    cream = Ingredient(ingredient_name="Cooking Cream")
    cheese = Ingredient(ingredient_name="Cheddar Cheese")
    lettuce = Ingredient(ingredient_name="Lettuce")
    cucumber = Ingredient(ingredient_name="Cucumber")
    avocado = Ingredient(ingredient_name="Avocado")
    olive_oil = Ingredient(ingredient_name="Olive Oil")
    banana = Ingredient(ingredient_name="Banana")
    strawberries = Ingredient(ingredient_name="Strawberries")
    yogurt = Ingredient(ingredient_name="Yogurt")
    fish = Ingredient(ingredient_name="Fish Fillet")

    db.session.add_all([
        flour, sugar, salt, butter, milk, eggs, cocoa,
        baking_powder, vanilla, chicken, rice, onion,
        garlic, tomatoes, pasta, cream, cheese,
        lettuce, cucumber, avocado, olive_oil,
        banana, strawberries, yogurt, fish
    ])

    db.session.commit()

    chocolate_cake = Recipe(
        user=joy,
        category=dessert,
        title="Chocolate Cake",
        description="Rich homemade chocolate cake.",
        prep_time=20,
        cook_time=40,
        prep_time_unit="minutes",
        cook_time_unit="minutes",
        servings=8,
        image_url="https://images.unsplash.com/photo-1578985545062-69928b1d9587"
    )

    creamy_pasta = Recipe(
        user=john,
        category=lunch,
        title="Creamy Pasta",
        description="Creamy pasta with cheese sauce.",
        prep_time=15,
        cook_time=20,
        prep_time_unit="minutes",
        cook_time_unit="minutes",
        servings=4,
        image_url="https://images.unsplash.com/photo-1621996346565-e3dbc646d9a9"
    )

    chicken_curry = Recipe(
        user=mary,
        category=dinner,
        title="Chicken Curry",
        description="Spicy chicken curry served with rice.",
        prep_time=25,
        cook_time=45,
        prep_time_unit="minutes",
        cook_time_unit="minutes",
        servings=6,
        image_url="https://images.unsplash.com/photo-1604908176997-431ff0d8d0b2"
    )

    pancakes = Recipe(
        user=joy,
        category=breakfast,
        title="Pancakes",
        description="Soft fluffy pancakes.",
        prep_time=10,
        cook_time=15,
        prep_time_unit="minutes",
        cook_time_unit="minutes",
        servings=4,
        image_url="https://images.unsplash.com/photo-1528207776546-365bb710ee93"
    )

    greek_salad = Recipe(
        user=john,
        category=healthy,
        title="Greek Salad",
        description="Healthy fresh vegetable salad.",
        prep_time=15,
        cook_time=0,
        prep_time_unit="minutes",
        cook_time_unit="minutes",
        servings=2,
        image_url="https://images.unsplash.com/photo-1546069901-ba9599a7e63c"
    )

    db.session.add_all([
        chocolate_cake,
        creamy_pasta,
        chicken_curry,
        pancakes,
        greek_salad,
    ])

    db.session.commit()

    cake_ingredients = [
        RecipeIngredient(recipe=chocolate_cake, ingredient=flour, quantity="2", unit="cups"),
        RecipeIngredient(recipe=chocolate_cake, ingredient=sugar, quantity="1½", unit="cups"),
        RecipeIngredient(recipe=chocolate_cake, ingredient=cocoa, quantity="½", unit="cup"),
        RecipeIngredient(recipe=chocolate_cake, ingredient=eggs, quantity="2", unit="pcs"),
        RecipeIngredient(recipe=chocolate_cake, ingredient=butter, quantity="100", unit="g"),
        RecipeIngredient(recipe=chocolate_cake, ingredient=baking_powder, quantity="1", unit="tsp"),
        RecipeIngredient(recipe=chocolate_cake, ingredient=vanilla, quantity="1", unit="tsp"),
    ]

    pasta_ingredients = [
        RecipeIngredient(recipe=creamy_pasta, ingredient=pasta, quantity="250", unit="g"),
        RecipeIngredient(recipe=creamy_pasta, ingredient=cream, quantity="200", unit="ml"),
        RecipeIngredient(recipe=creamy_pasta, ingredient=cheese, quantity="100", unit="g"),
        RecipeIngredient(recipe=creamy_pasta, ingredient=garlic, quantity="2", unit="cloves"),
        RecipeIngredient(recipe=creamy_pasta, ingredient=butter, quantity="2", unit="tbsp"),
    ]

    curry_ingredients = [
        RecipeIngredient(recipe=chicken_curry, ingredient=chicken, quantity="500", unit="g"),
        RecipeIngredient(recipe=chicken_curry, ingredient=rice, quantity="2", unit="cups"),
        RecipeIngredient(recipe=chicken_curry, ingredient=onion, quantity="1", unit="pc"),
        RecipeIngredient(recipe=chicken_curry, ingredient=garlic, quantity="3", unit="cloves"),
        RecipeIngredient(recipe=chicken_curry, ingredient=tomatoes, quantity="2", unit="pcs"),
    ]

    pancake_ingredients = [
        RecipeIngredient(recipe=pancakes, ingredient=flour, quantity="2", unit="cups"),
        RecipeIngredient(recipe=pancakes, ingredient=milk, quantity="1½", unit="cups"),
        RecipeIngredient(recipe=pancakes, ingredient=eggs, quantity="2", unit="pcs"),
        RecipeIngredient(recipe=pancakes, ingredient=butter, quantity="2", unit="tbsp"),
    ]

    salad_ingredients = [
        RecipeIngredient(recipe=greek_salad, ingredient=lettuce, quantity="1", unit="head"),
        RecipeIngredient(recipe=greek_salad, ingredient=cucumber, quantity="1", unit="pc"),
        RecipeIngredient(recipe=greek_salad, ingredient=tomatoes, quantity="2", unit="pcs"),
        RecipeIngredient(recipe=greek_salad, ingredient=olive_oil, quantity="2", unit="tbsp"),
    ]

    db.session.add_all(
        cake_ingredients +
        pasta_ingredients +
        curry_ingredients +
        pancake_ingredients +
        salad_ingredients 
    )

    db.session.commit()

# -----------------------------
# Recipe Instructions
# -----------------------------

    instructions = [

        # Chocolate Cake
        Instruction(recipe=chocolate_cake, step_number=1,
                    step_description="Preheat the oven to 180°C."),
        Instruction(recipe=chocolate_cake, step_number=2,
                    step_description="Mix the flour, cocoa powder, sugar and baking powder."),
        Instruction(recipe=chocolate_cake, step_number=3,
                    step_description="Add eggs, butter and vanilla then mix until smooth."),
        Instruction(recipe=chocolate_cake, step_number=4,
                    step_description="Pour the batter into a greased baking tin."),
        Instruction(recipe=chocolate_cake, step_number=5,
                    step_description="Bake for 40 minutes and allow to cool before serving."),

        # Creamy Pasta
        Instruction(recipe=creamy_pasta, step_number=1,
                    step_description="Boil the pasta until al dente."),
        Instruction(recipe=creamy_pasta, step_number=2,
                    step_description="Melt butter and sauté the garlic."),
        Instruction(recipe=creamy_pasta, step_number=3,
                    step_description="Add the cooking cream and cheese."),
        Instruction(recipe=creamy_pasta, step_number=4,
                    step_description="Mix in the cooked pasta."),
        Instruction(recipe=creamy_pasta, step_number=5,
                    step_description="Serve while hot."),

        # Chicken Curry
        Instruction(recipe=chicken_curry, step_number=1,
                    step_description="Cook onions and garlic until soft."),
        Instruction(recipe=chicken_curry, step_number=2,
                    step_description="Add chicken pieces and brown them."),
        Instruction(recipe=chicken_curry, step_number=3,
                    step_description="Add tomatoes and curry seasoning."),
        Instruction(recipe=chicken_curry, step_number=4,
                    step_description="Simmer for 40 minutes."),
        Instruction(recipe=chicken_curry, step_number=5,
                    step_description="Serve with cooked rice."),

        # Pancakes
        Instruction(recipe=pancakes, step_number=1,
                    step_description="Mix all ingredients into a smooth batter."),
        Instruction(recipe=pancakes, step_number=2,
                    step_description="Heat a lightly greased pan."),
        Instruction(recipe=pancakes, step_number=3,
                    step_description="Pour batter onto the pan."),
        Instruction(recipe=pancakes, step_number=4,
                    step_description="Flip once bubbles appear."),
        Instruction(recipe=pancakes, step_number=5,
                    step_description="Serve with syrup or fruit."),

        # Greek Salad
        Instruction(recipe=greek_salad, step_number=1,
                    step_description="Wash all vegetables."),
        Instruction(recipe=greek_salad, step_number=2,
                    step_description="Chop lettuce, cucumber and tomatoes."),
        Instruction(recipe=greek_salad, step_number=3,
                    step_description="Place vegetables into a bowl."),
        Instruction(recipe=greek_salad, step_number=4,
                    step_description="Drizzle olive oil over the salad."),
        Instruction(recipe=greek_salad, step_number=5,
                    step_description="Toss gently and serve.")
    ]

    db.session.add_all(instructions)
    db.session.commit()

    print("✅ Instructions seeded successfully!")

    reviews = [
        Review(
            user=joy,
            recipe=creamy_pasta,
            rating=5,
            comment="Absolutely delicious!"
        ),
        Review(
            user=john,
            recipe=chocolate_cake,
            rating=4,
            comment="Very moist and tasty."
        ),
        Review(
            user=mary,
            recipe=pancakes,
            rating=5,
            comment="Perfect breakfast recipe."
        ),
        Review(
            user=joy,
            recipe=greek_salad,
            rating=4,
            comment="Healthy and refreshing."
        ),
        Review(
            user=john,
            recipe=chicken_curry,
            rating=5,
            comment="Great flavor and easy to cook."
        ),
    ]

    db.session.add_all(reviews)
    db.session.commit()

    print("✅ Reviews seeded successfully!")

    favorites = [
        Favorite(user=joy, recipe=creamy_pasta),
        Favorite(user=joy, recipe=chicken_curry),

        Favorite(user=john, recipe=chocolate_cake),
        Favorite(user=john, recipe=pancakes),

        Favorite(user=mary, recipe=greek_salad),
        Favorite(user=mary, recipe=chocolate_cake),
    ]

    db.session.add_all(favorites)
    db.session.commit()

    print("✅ Favorites seeded successfully!")