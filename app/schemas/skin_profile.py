
from pydantic import BaseModel, Field


class SkinProfileCreate(BaseModel):
    skin_type: str
    concerns: str | None = None
    sensitivity: str | None = None
    budget: int | None = Field(default=None, ge=0)


class SkinProfileResponse(BaseModel):
    id: int
    user_id: int
    skin_type: str
    concerns: str | None
    sensitivity: str | None
    budget: int | None

    class Config:
        from_attributes = True
