from sqlalchemy import Column, Integer, String, Date, ForeignKey, Text
from datetime import date
from app.database_config import Base


class SkinProgress(Base):
    __tablename__ = "skin_progress"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    record_date = Column(Date, default=date.today)

    skin_condition = Column(String(100), nullable=True)

    notes = Column(Text, nullable=True)