from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    JSON,
    ForeignKey,
    Text,
)
from sqlalchemy.orm import relationship
from datetime import datetime

from database.base import Base


class AITask(Base):
    __tablename__ = "ai_tasks"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
    )

    task_name = Column(String(255), nullable=False)

    description = Column(Text, nullable=True)

    status = Column(
        String(100),
        default="pending",
    )

    priority = Column(
        String(50),
        default="medium",
    )

    input_data = Column(JSON, nullable=True)

    output_data = Column(JSON, nullable=True)

    error_message = Column(Text, nullable=True)

    started_at = Column(DateTime, nullable=True)

    completed_at = Column(DateTime, nullable=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    user = relationship(
        "User",
        back_populates="tasks",
    )