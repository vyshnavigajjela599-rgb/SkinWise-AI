
def recommend_ingredients(skin_type: str, concerns: str, sensitivity: str):

    recommendations = []

    skin_type = skin_type.lower()
    concerns = concerns.lower()
    sensitivity = sensitivity.lower()

    # Skin type matching
    if skin_type == "oily":
        recommendations.extend([
            "Niacinamide",
            "Hyaluronic Acid"
        ])

    elif skin_type == "dry":
        recommendations.extend([
            "Hyaluronic Acid",
            "Ceramides",
            "Glycerin"
        ])

    elif skin_type == "combination":
        recommendations.extend([
            "Niacinamide",
            "Hyaluronic Acid",
            "Ceramides"
        ])

    elif skin_type == "normal":
        recommendations.extend([
            "Glycerin",
            "Niacinamide"
        ])

    # Concern matching
    if "acne" in concerns:
        recommendations.extend([
            "Salicylic Acid",
            "Niacinamide"
        ])

    if "dark spot" in concerns or "pigmentation" in concerns:
        recommendations.extend([
            "Azelaic Acid",
            "Vitamin C"
        ])

    if "dryness" in concerns:
        recommendations.extend([
            "Ceramides",
            "Glycerin"
        ])

    # Remove duplicate ingredients
    recommendations = list(dict.fromkeys(recommendations))

    # Sensitive-skin caution
    caution = []

    if sensitivity == "sensitive":
        caution.append(
            "Introduce new products slowly and patch test first."
        )
        caution.append(
            "Avoid introducing multiple active ingredients together."
        )

    return {
        "skin_type": skin_type,
        "concerns": concerns,
        "recommended_ingredients": recommendations,
        "cautions": caution
    }
