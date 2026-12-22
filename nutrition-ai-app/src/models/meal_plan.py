from pydantic import BaseModel, Field
from datetime import datetime, date
from typing import Optional, List


class MealEntry(BaseModel):
    """Продукт в плане питания"""
    meal_number: int
    product_id: str
    quantity_g: float


class MealPlan(BaseModel):
    """План питания на день"""
    plan_id: Optional[str] = None
    user_id: str
    date: Optional[date] = None
    meals: List = []
    total_calories: int = 0


class MealPlanCreate(BaseModel):
    """Создание плана питания"""
    user_id: str
    date: Optional[date] = None
    meals: List = []

