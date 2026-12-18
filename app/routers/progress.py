from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date

from app.database_config import get_db
from app.models.progress import SkinProgress
from app.schemas.progress import ProgressCreate, ProgressResponse
from app.routers.dependencies import get_current_user

router = APIRouter(
    prefix="/progress",
    tags=["Skin Progress Tracking"]
)


@router.post("/", response_model=ProgressResponse)
def add_progress(
    data: ProgressCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    progress = SkinProgress(
        user_id=current_user.id,
        record_date=data.record_date or date.today(),
        skin_condition=data.skin_condition,
        notes=data.notes
    )

    db.add(progress)
    db.commit()
    db.refresh(progress)

    return progress


@router.get("/", response_model=list[ProgressResponse])
def get_progress(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    records = (
        db.query(SkinProgress)
        .filter(SkinProgress.user_id == current_user.id)
        .order_by(SkinProgress.record_date.desc())
        .all()
    )

    return records