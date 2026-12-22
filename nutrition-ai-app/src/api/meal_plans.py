from fastapi import APIRouter, HTTPException, status
from typing import List, Optional

from src.utils.db_manager import get_users, create_history_item
from src.models.meal_plan import MealPlanCreate, MealEntry


router = APIRouter(prefix="/api", tags=["meal_plans"])

meal_plan_router = router


@router.post("", response_model=dict)
def create_meal_plan_api(plan: MealPlanCreate):
    """Создать план питания"""
    history_id = "plan_" + str(len([*get_users()]) + 100)
    
    # Создаем записи истории для каждого приема пищи
    for meal in plan.meals:
        create_history_item({
            "history_id": f"{history_id}_{meal.quantity_g}",
            "user_id": plan.user_id,
            "product_id": meal.product_id,
            "quantity_g": float(meal.quantity_g),
            "meal_type": f"meal_{meal.meal_number}"
        })
    
    return {"status": "created", "plan_id": history_id}


@router.get("", response_model=List[dict])
def get_all_meal_plans():
    """Получить все планы питания"""
    return []  # Заполняется при необходимости


@router.get("/user/{user_id}", response_model=List[dict])
def get_meal_plans_by_user(user_id: str):
    """Получить планы питания пользователя"""
    return []  # Заполняется при необходимости

