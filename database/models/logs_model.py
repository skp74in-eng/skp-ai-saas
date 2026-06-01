from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    ForeignKey,
    Text,
)
from sqlalchemy.orm import relationship
from datetime import datetime

from database.base import Base


class SystemLog(Base):
    __tablename__ = "system_logs"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True,
    )

    log_level = Column(
        String(50),
        default="INFO",
    )

    action = Column(String(255), nullable=False)

    message = Column(Text, nullable=False)

    module = Column(String(255), nullable=True)

    ip_address = Column(String(100), nullable=True)

    device = Column(String(255), nullable=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    user = relationship(
        "User",
        back_populates="logs",
    )