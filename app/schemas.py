from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional

class TaskBase(BaseModel):
    """
    Base Pydantic schema to share common attributes across Create and Response models.
    """
    title: str = Field(..., json_schema_extra={"example": "Finish Portfolio Project"})
    deadline: datetime
    importance: int = Field(3, ge=1, le=5, description="Importance scale from 1 to 5")
    estimated_effort: int = Field(1, ge=1, le=5, description="Difficulty scale from 1 to 5")

class TaskCreate(TaskBase):
    """
    Schema for validating incoming data when creating a new task.
    """
    pass

class TaskResponse(TaskBase):
    """
    Schema for data leaving the API. Includes DB-generated fields.
    """
    id: int
    created_at: datetime
    is_completed: bool

    # Pydantic V2 configuration to allow compatibility with SQLAlchemy objects
    model_config = ConfigDict(from_attributes=True)