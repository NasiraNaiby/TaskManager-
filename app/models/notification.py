from sqlalchemy import (
    Column, Integer, String,
    DateTime, ForeignKey, func
)
from sqlalchemy.orm import relationship
from app.database import Base


class Notification(Base):
    __tablename__ = "notifications"

    notification_id = Column(Integer, primary_key=True)

    reminder_id = Column(
        Integer,
        ForeignKey("reminders.reminder_id", ondelete="CASCADE"),
        nullable=False,
        unique=True
    )

    message = Column(String(255), nullable=False)

    created_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    read_at = Column(DateTime, nullable=True)

    reminder = relationship(
        "Reminder",
        back_populates="notification"
    )