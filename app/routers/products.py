
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database_config import get_db
from app.models.skin_profile import SkinProfile
from app.routers.dependencies import get_current_user
from app.services.product_service import recommend_products

router = APIRouter(
    prefix="/products",
    tags=["Product Recommendations"]
)


@router.get("/my-recommendations")
def get_my_product_recommendations(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    # Get user's skin profile
    profile = db.query(SkinProfile).filter(
        SkinProfile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Please create your skin profile first"
        )

    # Get user's budget
    budget = profile.budget or 1000

    # Generate product recommendations
    result = recommend_products(
        skin_type=profile.skin_type,
        concerns=profile.concerns or "",
        budget=budget
    )

    return {
        "user_id": current_user.id,
        "message": "Product recommendations generated successfully",
        "recommendations": result
    }
