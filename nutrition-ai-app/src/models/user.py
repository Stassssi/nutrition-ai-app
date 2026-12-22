from pydantic import BaseModel, Field, ConfigDict, validator
from datetime import datetime
from typing import Optional, List
from enum import Enum


class Gender(str, Enum):
    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class GoalType(str, Enum):
    WEIGHT_LOSS = "weight_loss"
    WEIGHT_GAIN = "weight_gain"
    MAINTENANCE = "maintenance"
    HEALTH_OPTIMIZATION = "health_optimization"


class ActivityLevel(str, Enum):
    SEDENTARY = "sedentary"
    LIGHTLY_ACTIVE = "lightly_active"
    MODERATELY_ACTIVE = "moderately_active"
    VERY_ACTIVE = "very_active"


class User(BaseModel):
    """Модель пользователя"""
    model_config = ConfigDict(populate_by_name=True)
    
    user_id: Optional[str] = None
    email: str
    username: str
    gender: Gender = Gender.MALE
    age: int
    weight: float
    height: float
    activity_level: ActivityLevel = ActivityLevel.SEDENTARY
    goal: GoalType = GoalType.MAINTENANCE
    dietary_restrictions: List[str] = []
    
    @validator('user_id')
    def generate_user_id(cls, v):
        if not v:
            return str(datetime.now().timestamp())
        return v


class UserCreate(BaseModel):
    email: str
    username: str
    gender: Gender
    age: int
    weight: float
    height: float
    activity_level: ActivityLevel
    goal: GoalType
    dietary_restrictions: List[str] = []


class UserUpdate(BaseModel):
    email: Optional[str] = None
    username: Optional[str] = None
    gender: Optional[Gender] = None
    age: Optional[int] = None
    weight: Optional[float] = None
    height: Optional[float] = None
    activity_level: Optional[ActivityLevel] = None
    goal: Optional[GoalType] = None
    dietary_restrictions: Optional[List[str]] = None
