import json

# Sample recipe dataset for the RAG system
RECIPES_DATA = [
    {
        "id": 1,
        "name": "Classic Spaghetti Carbonara",
        "ingredients": ["spaghetti", "eggs", "parmesan cheese", "bacon", "garlic", "black pepper", "salt"],
        "instructions": "Cook spaghetti according to package directions. Fry bacon until crispy. Beat eggs with parmesan and black pepper. Mix hot pasta with bacon, then quickly stir in egg mixture off heat. Serve immediately.",
        "cooking_time": "20 minutes",
        "difficulty": "Medium",
        "cuisine": "Italian"
    },
    {
        "id": 2,
        "name": "Chicken Stir Fry",
        "ingredients": ["chicken breast", "bell peppers", "onion", "garlic", "soy sauce", "vegetable oil", "ginger", "broccoli"],
        "instructions": "Cut chicken into strips. Heat oil in wok, cook chicken until golden. Add vegetables and stir-fry until crisp-tender. Add sauce mixture and cook until heated through.",
        "cooking_time": "15 minutes",
        "difficulty": "Easy",
        "cuisine": "Asian"
    },
    {
        "id": 3,
        "name": "Chocolate Chip Cookies",
        "ingredients": ["flour", "butter", "sugar", "eggs", "vanilla extract", "chocolate chips", "baking soda", "salt"],
        "instructions": "Cream butter and sugars. Beat in eggs and vanilla. Mix dry ingredients separately, then combine. Fold in chocolate chips. Bake at 375°F for 9-11 minutes.",
        "cooking_time": "25 minutes",
        "difficulty": "Easy",
        "cuisine": "American"
    },
    {
        "id": 4,
        "name": "Vegetarian Buddha Bowl",
        "ingredients": ["quinoa", "sweet potato", "chickpeas", "avocado", "kale", "tahini", "lemon", "olive oil", "cumin"],
        "instructions": "Cook quinoa. Roast sweet potato and chickpeas with cumin. Massage kale with lemon and oil. Arrange all ingredients in bowl. Drizzle with tahini dressing.",
        "cooking_time": "30 minutes",
        "difficulty": "Easy",
        "cuisine": "Healthy"
    },
    {
        "id": 5,
        "name": "Beef Tacos",
        "ingredients": ["ground beef", "taco shells", "lettuce", "tomato", "cheese", "onion", "taco seasoning", "sour cream"],
        "instructions": "Brown ground beef with taco seasoning. Warm taco shells. Fill shells with beef, lettuce, tomato, cheese, and onion. Top with sour cream.",
        "cooking_time": "20 minutes",
        "difficulty": "Easy",
        "cuisine": "Mexican"
    },
    {
        "id": 6,
        "name": "Salmon Teriyaki",
        "ingredients": ["salmon fillet", "soy sauce", "mirin", "sugar", "ginger", "garlic", "sesame oil", "green onions"],
        "instructions": "Make teriyaki sauce with soy sauce, mirin, sugar, ginger, and garlic. Pan-sear salmon until golden. Add sauce and simmer until glazed. Garnish with green onions.",
        "cooking_time": "15 minutes",
        "difficulty": "Medium",
        "cuisine": "Japanese"
    },
    {
        "id": 7,
        "name": "Caprese Salad",
        "ingredients": ["tomatoes", "fresh mozzarella", "basil", "olive oil", "balsamic vinegar", "salt", "black pepper"],
        "instructions": "Slice tomatoes and mozzarella. Arrange alternating slices on plate. Top with fresh basil leaves. Drizzle with olive oil and balsamic vinegar. Season with salt and pepper.",
        "cooking_time": "10 minutes",
        "difficulty": "Easy",
        "cuisine": "Italian"
    },
    {
        "id": 8,
        "name": "Chicken Curry",
        "ingredients": ["chicken thighs", "coconut milk", "curry powder", "onion", "garlic", "ginger", "tomato", "cilantro", "rice"],
        "instructions": "Sauté onions, garlic, and ginger. Add curry powder and cook until fragrant. Add chicken and brown. Pour in coconut milk and tomatoes. Simmer until chicken is cooked through. Serve over rice.",
        "cooking_time": "35 minutes",
        "difficulty": "Medium",
        "cuisine": "Indian"
    },
    {
        "id": 9,
        "name": "Avocado Toast",
        "ingredients": ["bread", "avocado", "lemon", "salt", "black pepper", "red pepper flakes", "olive oil"],
        "instructions": "Toast bread until golden. Mash avocado with lemon juice, salt, and pepper. Spread on toast. Drizzle with olive oil and sprinkle with red pepper flakes.",
        "cooking_time": "5 minutes",
        "difficulty": "Easy",
        "cuisine": "Healthy"
    },
    {
        "id": 10,
        "name": "Pasta Primavera",
        "ingredients": ["pasta", "broccoli", "carrots", "zucchini", "bell peppers", "garlic", "olive oil", "parmesan cheese", "lemon"],
        "instructions": "Cook pasta. Sauté vegetables in olive oil until tender-crisp. Add garlic and cook until fragrant. Toss with pasta, lemon juice, and parmesan cheese.",
        "cooking_time": "25 minutes",
        "difficulty": "Easy",
        "cuisine": "Italian"
    }
]

def get_recipes():
    """Return the recipes data"""
    return RECIPES_DATA

def save_recipes_to_json():
    """Save recipes to a JSON file for easy access"""
    with open("recipes.json", "w") as f:
        json.dump(RECIPES_DATA, f, indent=2)

if __name__ == "__main__":
    save_recipes_to_json()
    print(f"Saved {len(RECIPES_DATA)} recipes to recipes.json")
