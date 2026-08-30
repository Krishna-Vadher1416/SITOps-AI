from datetime import datetime

from sqlalchemy import Column, DateTime, Integer, Text

from app.database.db import Base


class AuditLog(Base):
    """
    Stores an audit trail of SITOps AI interactions.
    """

    __tablename__ = "audit_logs"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    timestamp = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    question = Column(
        Text,
        nullable=False,
    )

    answer = Column(
        Text,
        nullable=False,
    )

    tools_used = Column(
        Text,
        nullable=True,
    )

    sources = Column(
        Text,
        nullable=True,
    )