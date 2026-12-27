from fastapi import APIRouter, HTTPException, status
from typing import List

from src.utils.db_manager import get_all_products


# Эндпоинты для продуктов (будут добавлены в main.py с /api/products префиксом)
product_router = APIRouter(prefix="/products", tags=["products"])

router = product_router


@router.get("", response_model=List[dict])
def get_all_products_api():
    return get_all_products()

