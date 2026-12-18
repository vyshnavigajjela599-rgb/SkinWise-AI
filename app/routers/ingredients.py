
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database_config import get_db
from app.models.skin_profile import SkinProfile
from app.routers.dependencies import get_current_user
from app.services.ingredient_service import recommend_ingredients

router = APIRouter(
    prefix="/ingredients",
    tags=["Ingredient Recommendations"]
)


class IngredientRequest(BaseModel):
    skin_type: str
    concerns: str
    sensitivity: str


# Existing API: Manual ingredient recommendations
@router.post("/recommend")
def get_ingredient_recommendations(data: IngredientRequest):

    return recommend_ingredients(
        skin_type=data.skin_type,
        concerns=data.concerns,
        sensitivity=data.sensitivity
    )


# New API: Automatic recommendations using MySQL profile
@router.get("/my-recommendations")
def get_my_recommendations(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    profile = db.query(SkinProfile).filter(
        SkinProfile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Please create your skin profile first"
        )

    result = recommend_ingredients(
        skin_type=profile.skin_type,
        concerns=profile.concerns or "",
        sensitivity=profile.sensitivity or "normal"
    )

    return {
        "user_id": current_user.id,
        "message": "Personalized recommendations generated successfully",
        "recommendations": result
    }
