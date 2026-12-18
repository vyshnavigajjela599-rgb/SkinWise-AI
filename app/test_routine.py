from app.services.routine_service import generate_routine

result = generate_routine(
    skin_type="combination",
    concerns="acne, dark spots"
)

print("Personalized Skincare Routine:")
print(result)