from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field


TaskStatus = Literal["pending", "in_progress", "completed"]


# creat
class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=255)
    description: str | None = None
    due_at: datetime | None = None


# update 
class TaskUpdate(BaseModel):
    title: str | None = Field(
        default=None, min_length=1, max_length=255
    )
    description: str | None = None
    status: TaskStatus | None = None
    due_at: datetime | None = None


# the api reponse 
class TaskResponse(BaseModel):
    task_id: int
    user_id: int
    title: str
    description: str | None
    status: TaskStatus
    due_at: datetime | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)