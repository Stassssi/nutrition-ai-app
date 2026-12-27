from fastapi import APIRouter, HTTPException, Request, status
from typing import List, Optional, Dict, Any

from src.utils.db_manager import init_database, get_user, create_user, get_users


# Users router with /users prefix (will be prefixed with /api in main.py)
user_router = APIRouter(prefix="/users", tags=["users"])


@user_router.post("", response_model=dict)
async def create_user_api(request: Request):
    # Accept raw JSON body (client can send partial data)
    raw_body = await request.json()
    
    new_id = create_user({
        "user_id": raw_body.get("user_id"),
        "email": raw_body["email"],
        "username": raw_body["username"],
        "gender": raw_body.get("gender", "male"),
        "age": raw_body.get("age", 30),
        "weight": raw_body.get("weight", 75.0),
        "height": raw_body.get("height", 180.0),
        "activity_level": raw_body.get("activity_level", "sedentary"),
        "goal": raw_body.get("goal", "maintenance"),
        "dietary_restrictions": raw_body.get("dietary_restrictions", [])
    })
    return {"status": "created", "user_id": new_id}


@user_router.get("/{user_id}", response_model=dict)
def get_user_by_id(user_id):
    user_data = get_user(user_id)
    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")
    return user_data


@user_router.get("", response_model=List[dict])
def get_all_users():
    from src.utils.db_manager import get_users
    all_users = get_users()
    # get_users returns list of dicts, so just return them
    return all_users


# Analysis endpoint via Mock LLM
@user_router.post("/{user_id}/analysis", response_model=dict)
async def generate_user_analysis(user_id: str):
    """Generate user analysis with Mock LLM API"""
    from src.api.llm_api import LLMService, get_mock_llm_client
    
    user_data = get_user(user_id)
    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")
    
    llm_client = get_mock_llm_client()
    llm_service = LLMService(llm_client)
    
    result = await llm_service.generate_user_analysis(user_data)
    
    return {
        "user_id": user_id,
        "bmr": round(result["bmr"], 0),
        "tdee": result["tdee"],
        "analysis": result["analysis"][:500] + "...",
        "products_available": result["products_available"]
    }


# Meal plan endpoint via Mock LLM
@user_router.post("/meal-plan-generate", response_model=dict)
async def generate_meal_plan_api(user_id: str, target_calories: float):
    """Generate meal plan with Mock LLM API"""
    from src.api.llm_api import LLMService, get_mock_llm_client
    
    user_data = get_user(user_id)
    if not user_data:
        raise HTTPException(status_code=404, detail="User not found")
    
    llm_client = get_mock_llm_client()
    llm_service = LLMService(llm_client)
    
    result = await llm_service.generate_meal_plan(
        user_id=user_id,
        products_list=[],
        target_calories=target_calories
    )
    
    return {
        "user_id": user_id,
        "target_calories": target_calories,
        "meal_plan": result["meal_plan"],
        "llm_response": result["llm_response"][:200] + "..."
    }
