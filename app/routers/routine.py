
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database_config import get_db
from app.models.skin_profile import SkinProfile
from app.routers.dependencies import get_current_user
from app.services.routine_service import generate_routine

router = APIRouter(
    prefix="/routine",
    tags=["Skincare Routine"]
)


@router.get("/my-routine")
def get_my_routine(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):

    # Step 1: Fetch user's skin profile
    profile = db.query(SkinProfile).filter(
        SkinProfile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Please create your skin profile first"
        )

    # Step 2: Generate AM/PM routine
    result = generate_routine(
        skin_type=profile.skin_type,
        concerns=profile.concerns or ""
    )

    return {
        "user_id": current_user.id,
        "message": "Personalized skincare routine generated successfully",
        "routine": result
    }

