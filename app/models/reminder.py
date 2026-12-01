from sqlalchemy import (
    Column, Integer, String, DateTime,
    ForeignKey, CheckConstraint, Index, func
)
from sqlalchemy.orm import relationship
from app.database import Base


class Reminder(Base):
    __tablename__ = "reminders"

    reminder_id = Column(Integer, primary_key=True)

    task_id = Column(
        Integer,
        ForeignKey("tasks.task_id", ondelete="CASCADE"),
        nullable=False,
        index=True
    )

    remind_at = Column(DateTime, nullable=False)

    status = Column(
        String(50),
        nullable=False,
        server_default="pending"
    )

    created_at = Column(
        DateTime,
        nullable=False,
        server_default=func.now()
    )

    task = relationship(
        "Task",
        back_populates="reminders"
    )

    notification = relationship(
        "Notification",
        back_populates="reminder",
        uselist=False,
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'sent', 'cancelled')",
            name="ck_reminder_status"
        ),
        Index("idx_reminders_due", "status", "remind_at"),
    )