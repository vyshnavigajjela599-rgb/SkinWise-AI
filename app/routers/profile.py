
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database_config import get_db
from app.models.skin_profile import SkinProfile
from app.schemas.skin_profile import (
    SkinProfileCreate,
    SkinProfileResponse
)
from app.models.user import User
from app.routers.dependencies import get_current_user

router = APIRouter(
    prefix="/profile",
    tags=["Skin Profile"]
)


@router.post("/", response_model=SkinProfileResponse)
def create_skin_profile(
    profile_data: SkinProfileCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    existing_profile = db.query(SkinProfile).filter(
        SkinProfile.user_id == current_user.id
    ).first()

    if existing_profile:
        raise HTTPException(
            status_code=409,
            detail="Skin profile already exists"
        )

    new_profile = SkinProfile(
        user_id=current_user.id,
        skin_type=profile_data.skin_type,
        concerns=profile_data.concerns,
        sensitivity=profile_data.sensitivity,
        budget=profile_data.budget
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return new_profile

@router.get("/", response_model=SkinProfileResponse)
def get_skin_profile(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    profile = db.query(SkinProfile).filter(
        SkinProfile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Skin profile not found"
        )

    return profile

@router.put("/", response_model=SkinProfileResponse)
def update_skin_profile(
    profile_data: SkinProfileCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    profile = db.query(SkinProfile).filter(
        SkinProfile.user_id == current_user.id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Skin profile not found"
        )

    profile.skin_type = profile_data.skin_type
    profile.concerns = profile_data.concerns
    profile.sensitivity = profile_data.sensitivity
    profile.budget = profile_data.budget

    db.commit()
    db.refresh(profile)

    return profile

