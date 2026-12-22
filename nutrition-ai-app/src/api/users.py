from fastapi import APIRouter, HTTPException, status
from typing import List, Optional

from src.utils.db_manager import init_database, get_user, create_user, get_users


router = APIRouter(prefix="/api", tags=["users"])

user_router = router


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

