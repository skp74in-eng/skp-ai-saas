from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    Text,
    JSON,
)
from datetime import datetime

from database.base import Base


class Plugin(Base):
    __tablename__ = "plugins"

    id = Column(Integer, primary_key=True, index=True)

    plugin_name = Column(String(255), nullable=False)

    version = Column(String(100), nullable=False)

    description = Column(Text, nullable=True)

    author = Column(String(255), nullable=True)

    plugin_type = Column(String(100), nullable=True)

    config = Column(JSON, nullable=True)

    is_enabled = Column(Boolean, default=True)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )