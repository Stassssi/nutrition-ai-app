from pydantic import BaseModel, Field
from datetime import datetime, date
from typing import Optional, List


class HistoryItem(BaseModel):
    """История записи продукта"""
    history_id: Optional[str] = None
    user_id: str
    product_id: str
    quantity_g: float
    meal_type: str
    notes: Optional[str] = None
    created_at: datetime = None


class HistoryItemCreate(BaseModel):
    """Создание записи в истории"""
    user_id: str
    product_id: str
    quantity_g: float
    meal_type: str
    notes: Optional[str] = None


class MealPlan(BaseModel):
    """План питания на день"""
    plan_id: Optional[str] = None
    user_id: str
    date: Optional[date] = None
    meals: List = []
    total_calories: int = 0


class MealEntry(BaseModel):
    """Продукт в плане питания"""
    meal_number: int
    product_id: str
    quantity_g: float

