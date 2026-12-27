from fastapi import APIRouter, HTTPException, status
from typing import List, Optional

from src.utils.db_manager import init_database, get_user, create_user, get_users


# Эндпоинты для пользователей (будут добавлены в main.py с /api префиксом)
user_router = APIRouter(prefix="/users", tags=["users"])

router = user_router


@router.post("", response_model=dict)
def create_user_api(user):
    new_id = create_user({
        "user_id": user.user_id,
        "email": user.email,
        "username": user.username,
        "gender": user.gender.value,
        "age": user.age,
        "weight": user.weight,
        "height": user.height,
        "activity_level": user.activity_level.value,
        "goal": user.goal.value,
        "dietary_restrictions": str(user.dietary_restrictions)
    })
    return {"status": "created", "user_id": new_id}


@router.get("/{user_id}", response_model=dict)
def get_user_by_id(user_id):
    user_data = get_user(user_id)
    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")
    return user_data


@router.get("", response_model=List[dict])
def get_all_users():
    return get_users()


# Эндпоинт для генерации анализа пользователя через Mock LLM (требуется авторизация)
@router.post("/{user_id}/analysis", response_model=dict)
async def generate_user_analysis(user_id: str):
    """Создание анализа пользователя с использованием Mock LLM API"""
    from src.api.llm_api import LLMService, get_mock_llm_client
    from src.utils.db_manager import get_user
    
    # Получаем данные пользователя из БД
    user_data = get_user(user_id)
    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Создаём Mock LLM Service
    llm_client = get_mock_llm_client()
    llm_service = LLMService(llm_client)
    
    # Генерируем анализ
    result = await llm_service.generate_user_analysis(user_data)
    
    return {
        "user_id": user_id,
        "bmr": round(result["bmr"], 0),
        "tdee": result["tdee"],
        "analysis": result["analysis"][:500] + "...",
        "products_available": result["products_available"]
    }


# Эндпоинт для генерации плана питания через Mock LLM (требуется авторизация)
@router.post("/meal-plan-generate", response_model=dict)
async def generate_meal_plan_api(user_id: str, target_calories: float):
    """Создание плана питания с использованием Mock LLM API"""
    from src.api.llm_api import LLMService, get_mock_llm_client
    from src.utils.db_manager import get_user
    
    # Получаем данные пользователя из БД
    user_data = get_user(user_id)
    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Создаём Mock LLM Service
    llm_client = get_mock_llm_client()
    llm_service = LLMService(llm_client)
    
    # Генерируем план питания (порождает пустой план так как нет продуктов)
    result = await llm_service.generate_meal_plan(
        user_id=user_id,
        products_list=[],  # Пустой список - имитация
        target_calories=target_calories
    )
    
    return {
        "user_id": user_id,
        "target_calories": target_calories,
        "meal_plan": result["meal_plan"],
        "llm_response": result["llm_response"][:200] + "..."
    }


