from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from typing import Optional, List


class Product(BaseModel):
    """Модель продукта питания"""
    model_config = ConfigDict(populate_by_name=True)
    
    product_id: Optional[str] = None
    name: str
    category: str
    calories_per_100g: float
    protein_per_100g: float
    carbs_per_100g: float
    fats_per_100g: float
    serving_size_g: int
    is_vegan: bool = False
    allergens: List[str] = []
    
    @property
    def total_calories(self) -> float:
        """Всего калорий в порции"""
        return (self.calories_per_100g * self.serving_size_g) / 100


class ProductCreate(BaseModel):
    """Создание продукта"""
    name: str
    category: str
    calories_per_100g: float
    protein_per_100g: float
    carbs_per_100g: float
    fats_per_100g: float
    serving_size_g: int


class ProductUpdate(BaseModel):
    """Обновление продукта"""
    name: Optional[str] = None
    category: Optional[str] = None
    calories_per_100g: Optional[float] = None
    protein_per_100g: Optional[float] = None
    carbs_per_100g: Optional[float] = None
    fats_per_100g: Optional[float] = None
    serving_size_g: Optional[int] = None
