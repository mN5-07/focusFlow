# Database Model (models.py): How the data is stored in SQLite.

from sqlalchemy import Column, Integer, String, DateTime, Boolean
from datetime import datetime, timezone
from .database import Base

class Task(Base):
    """
    SQLAlchemy model for a Task. This defines the structure of the tasks table in the SQLite database.

    Primary Key: id (Integer)
    Core Task Details: title (String), deadline (DateTime, nullable)
    Feature Set: importance (Integer), estimated_effort (Integer)
    Status Tracking: is_completed (Boolean), created_at (DateTime)
    """
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    deadline = Column(DateTime, nullable=True)
    importance = Column(Integer, default=3)  # 1 (low) to 5 (high)
    estimated_effort = Column(Integer, default=1.0)  # in hours
    is_completed = Column(Boolean, default=False)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    completed_at = Column(DateTime, nullable=True)