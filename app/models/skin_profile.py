
from sqlalchemy import Column, Integer, String, ForeignKey
from app.database_config import Base


class SkinProfile(Base):
    __tablename__ = "skin_profiles"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    skin_type = Column(String(50), nullable=False)
    concerns = Column(String(255), nullable=True)
    sensitivity = Column(String(50), nullable=True)
    budget = Column(Integer, nullable=True)
