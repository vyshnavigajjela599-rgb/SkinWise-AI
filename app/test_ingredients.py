from app.services.ingredient_service import recommend_ingredients

result = recommend_ingredients(
    skin_type="oily",
    concerns="acne, dark spots",
    sensitivity="sensitive"
)

print("Ingredient Recommendations:")
print(result)