from app.services.product_service import recommend_products

result = recommend_products(
    skin_type="combination",
    concerns="acne, dark spots",
    budget=1000
)

print("Product Recommendations:")
print(result)