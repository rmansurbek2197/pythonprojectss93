import random

class Recipe:
    def __init__(self, name, ingredients, instructions):
        self.name = name
        self.ingredients = ingredients
        self.instructions = instructions

    def __str__(self):
        return f"Recipe: {self.name}\nIngredients: {', '.join(self.ingredients)}\nInstructions: {', '.join(self.instructions)}"

class RecipeGenerator:
    def __init__(self):
        self.recipes = [
            Recipe("Pasta", ["pasta", "sauce", "cheese"], ["boil water", "cook pasta", "add sauce and cheese"]),
            Recipe("Salad", ["lettuce", "tomato", "cucumber"], ["wash lettuce", "chop tomato and cucumber", "mix all together"]),
            Recipe("Burger", ["beef", "bun", "cheese"], ["grill beef", "toast bun", "assemble burger"]),
            Recipe("Pizza", ["dough", "sauce", "cheese"], ["roll out dough", "add sauce and cheese", "bake in oven"]),
            Recipe("Sushi", ["rice", "fish", "seaweed"], ["cook rice", "prepare fish", "assemble sushi"]),
        ]

    def generate_recipe(self):
        return random.choice(self.recipes)

def main():
    generator = RecipeGenerator()
    recipe = generator.generate_recipe()
    print(recipe)

    while True:
        print("\n1. Generate new recipe")
        print("2. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            recipe = generator.generate_recipe()
            print(recipe)
        elif choice == "2":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()