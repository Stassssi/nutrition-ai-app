from fastapi import APIRouter, HTTPException, status
from typing import List

from src.utils.db_manager import get_all_products


router = APIRouter(prefix="/api", tags=["products"])

product_router = router


@router.get("", response_model=List[dict])
def get_all_products_api():
    return get_all_products()

