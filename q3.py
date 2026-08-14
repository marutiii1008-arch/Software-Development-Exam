# q3.py

def scale_recipe(name, servings, *ingredients, unit="g", **options):
    """
    Scales a recipe's ingredients to the specified number of servings, 
    prints a shopping list and options, and returns a dict of scaled amounts.
    """
    if servings < 1:
        print(f"Error: Servings must be at least 1. Provided: {servings}")
        return 0

    print(f"=== Shopping List for {name} ({servings} servings) ===")
    
    scaled_dict = {}
    for ingredient, amount_per_serving in ingredients:
        scaled_amount = amount_per_serving * servings
        scaled_dict[ingredient] = scaled_amount
        print(f"  - {ingredient}: {scaled_amount}{unit}")

    if options:
        print("Cooking Notes:")
        for key, value in options.items():
            print(f"  * {key}: {value}")
            
    print()  # Blank line for clean formatting
    return scaled_dict


# --- Demo Block ---
if __name__ == "__main__":
    print("--- Call 1: Simple Recipe ---")
    scale_recipe("Pancakes", 2, ("Flour", 100), ("Milk", 150), ("Sugar", 10))

    print("--- Call 2: Custom Unit ---")
    scale_recipe("Smoothie", 3, ("Strawberries", 50), ("Yogurt", 100), unit="ml")

    print("--- Call 3: Recipe with Options ---")
    scale_recipe(
        "Roast Chicken", 4, 
        ("Chicken", 250), ("Potatoes", 150), 
        oven="180C", time="45min", rest="10min"
    )

    print("--- Call 4: Invalid Servings (0) ---")
    result = scale_recipe("Cake", 0, ("Flour", 200))
    print("Return value for servings=0:", result)