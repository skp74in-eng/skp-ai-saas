from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Boolean,
    ForeignKey,
    JSON,
    Text,
)
from sqlalchemy.orm import relationship
from datetime import datetime

from database.base import Base


class Automation(Base):
    __tablename__ = "automations"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
    )

    automation_name = Column(
        String(255),
        nullable=False,
    )

    trigger_type = Column(String(100))

    action_type = Column(String(100))

    workflow = Column(JSON, nullable=True)

    schedule = Column(String(255), nullable=True)

    description = Column(Text, nullable=True)

    is_active = Column(Boolean, default=True)

    last_run = Column(DateTime, nullable=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    user = relationship(
        "User",
        back_populates="automations",
    )