from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class UserCreate(BaseModel):
    email: str
    password: str
    full_name: Optional[str]


class User(BaseModel):
    id: int
    email: str
    full_name: Optional[str]
    role: str = "user"


class HealthData(BaseModel):
    user_id: int
    timestamp: datetime
    heart_rate: Optional[int]
    steps: Optional[int]
    sleep_hours: Optional[float]
    calories: Optional[int]
    stress_level: Optional[int]
    notes: Optional[str]


class AuthToken(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ChatQuery(BaseModel):
    user_id: int
    question: str
