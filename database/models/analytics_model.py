from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Float,
)
from sqlalchemy.orm import relationship
from datetime import datetime

from database.base import Base


class Analytics(Base):
    __tablename__ = "analytics"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
    )

    event_name = Column(String(255), nullable=False)

    page = Column(String(255), nullable=True)

    device = Column(String(255), nullable=True)

    browser = Column(String(255), nullable=True)

    os = Column(String(255), nullable=True)

    ip_address = Column(String(100), nullable=True)

    country = Column(String(100), nullable=True)

    city = Column(String(100), nullable=True)

    session_duration = Column(Float, default=0)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    user = relationship(
        "User",
        back_populates="analytics",
    )