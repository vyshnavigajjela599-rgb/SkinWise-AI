
def generate_routine(skin_type: str, concerns: str):

    skin_type = skin_type.lower()
    concerns = concerns.lower()

    # Morning routine
    morning_routine = [
        "Gentle cleanser",
        "Moisturizer",
        "Broad-spectrum SPF 30 or higher sunscreen"
    ]

    # Evening routine
    evening_routine = [
        "Gentle cleanser",
        "Moisturizer"
    ]

    # Add optional ingredients based on concerns
    if "acne" in concerns:
        evening_routine.insert(
            1,
            "Salicylic acid product (introduce gradually if suitable)"
        )

    if "dark spots" in concerns or "pigmentation" in concerns:
        morning_routine.insert(
            1,
            "Optional vitamin C product (if suitable)"
        )

    if skin_type == "dry":
        morning_routine.append("Hydrating moisturizer")
        evening_routine.append("Barrier-supporting moisturizer")

    elif skin_type == "oily":
        morning_routine.append("Lightweight, non-comedogenic moisturizer")

    elif skin_type == "combination":
        morning_routine.append("Lightweight moisturizer")

    return {
        "skin_type": skin_type,
        "concerns": concerns,
        "morning_routine": morning_routine,
        "evening_routine": evening_routine,
        "note": "Introduce new active ingredients gradually. Patch test and stop if irritation occurs."
    }
