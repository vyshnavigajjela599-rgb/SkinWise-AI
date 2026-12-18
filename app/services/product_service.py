
PRODUCTS = [
    {
        "name": "10% Niacinamide Face Serum",
        "brand": "The Derma Co.",
        "ingredient": "niacinamide",
        "skin_types": ["oily", "combination", "normal"],
        "concerns": ["acne", "dark spots"],
        "price": 599,
        "image_url":"https://thedermaco.com/cdn/shop/files/10__Niacinamide_Serum_30ml.jpg?v=1796897962&width=1080",
        "product_url": "https://thedermaco.com/products/10-percent-niacinamide-serum"
    },
    {
        "name": "Sali-Cinamide Serum",
        "brand": "The Derma Co.",
        "ingredient": "salicylic acid",
        "skin_types": ["oily", "combination"],
        "concerns": ["acne"],
        "price": 599,
        "image_url": "https://thedermaco.com/cdn/shop/files/Sali-Cinamide_Anti-Acne_Serum_30ml.jpg?v=1796898651&width=1080",
        "product_url": "https://thedermaco.com/products/sali-cinamide-anti-acne-serum-with-2-salicylic-acid-5-niacinamide-30ml"
    },
    {
        "name": "10% Vitamin C Face Serum",
        "brand": "Minimalist",
        "ingredient": "vitamin c",
        "skin_types": ["normal", "combination", "dry"],
        "concerns": ["dark spots", "pigmentation"],
        "price": 664,
        "image_url": "https://scdn.speedsize.com/56385b25-4e17-4a9a-9bec-c421c18686fb/https%3A/beminimalist.co/cdn/shop/products/VitaminC10_1200-1-min.png?v=1646543848&width=480",
        "product_url": "https://beminimalist.co/"
    },
    {
        "name": "7% Ceramides-NMF Moisturizer",
        "brand": "Hyphen",
        "ingredient": "ceramides",
        "skin_types": ["dry", "combination", "normal"],
        "concerns": ["dryness"],
        "price": 449,
        "image_url": "https://letshyphen.com/cdn/shop/files/primary.jpg?v=1732688227&width=533",
        "product_url": "https://letshyphen.com/"
    },
    {
        "name": "Nia-Zelaic Oil Control Face Serum",
        "brand": "The Derma Co.",
        "ingredient": "azelaic acid",
        "skin_types": ["oily", "combination"],
        "concerns": ["acne", "dark spots"],
        "price": 649,
        "image_url": "https://thedermaco.com/cdn/shop/files/pdp_nia-zelaic_new.jpg?v=1758287202&width=1080",
        "product_url": "https://thedermaco.com/products/nia-zelaic-oil-control-face-serum-30-ml"
    }
]


def recommend_products(skin_type, concerns, budget):

    skin_type = skin_type.lower()

    concern_list = [
        item.strip().lower()
        for item in concerns.split(",")
    ]

    recommended = []

    for product in PRODUCTS:

        skin_match = skin_type in product["skin_types"]

        concern_match = any(
            concern in product["concerns"]
            for concern in concern_list
        )

        budget_match = product["price"] <= budget

        if skin_match and concern_match and budget_match:
            recommended.append(product)

    return {
        "skin_type": skin_type,
        "budget": budget,
        "recommended_products": recommended,
        "total_products": len(recommended)
    }
