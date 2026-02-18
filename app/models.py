from datetime import date
from pydantic import BaseModel, Field


class GoalCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    objective: str = Field(min_length=1, max_length=500)
    deadline: date
    current_state: str = Field(min_length=1, max_length=500)
    daily_minutes: int = Field(ge=15, le=300)


class Goal(BaseModel):
    id: int
    title: str
    objective: str
    deadline: date
    current_state: str
    daily_minutes: int


class SuggestedTask(BaseModel):
    title: str
    reason: str
    estimated_minutes: int
    success_criteria: str
    priority: int = Field(ge=1, le=3)


class TodayPlan(BaseModel):
    goal_id: int
    tasks: list[SuggestedTask]


class TaskLogCreate(BaseModel):
    task_title: str = Field(min_length=1, max_length=200)
    completed: bool
    actual_minutes: int = Field(ge=0, le=600)
    note: str | None = Field(default=None, max_length=500)


class TaskLog(BaseModel):
    id: int
    goal_id: int
    task_title: str
    completed: bool
    actual_minutes: int
    note: str | None
