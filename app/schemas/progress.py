from pydantic import BaseModel
from datetime import date


class ProgressCreate(BaseModel):
    record_date: date | None = None
    skin_condition: str | None = None
    notes: str | None = None


class ProgressResponse(BaseModel):
    id: int
    user_id: int
    record_date: date
    skin_condition: str | None
    notes: str | None

    class Config:
        from_attributes = True