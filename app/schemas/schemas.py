from __future__ import annotations

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class UserCreate(BaseModel):
    """Schema used to create a new user."""

    email: str = Field(min_length=5, max_length=255)
    password: str = Field(min_length=8, max_length=128)


class UserRead(BaseModel):
    """Schema returned when reading a user."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str


class WorkoutCreate(BaseModel):
    """Schema used to create a workout log."""

    user_id: int = Field(gt=0)
    exercise_name: str = Field(min_length=1, max_length=120)
    sets: int = Field(gt=0)
    reps: int = Field(gt=0)
    weight: float = Field(ge=0)
    rpe: float = Field(ge=0, le=10)
    date: date


class WorkoutRead(BaseModel):
    """Schema returned when reading a workout log."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    exercise_name: str
    sets: int
    reps: int
    weight: float
    rpe: float
    date: date
    created_at: datetime
