from fastapi import APIRouter
from typing import List


# Products router with /products prefix (will be prefixed with /api in main.py)  
product_router = APIRouter(prefix="/products", tags=["products"])


@product_router.get("", response_model=List[dict])
def get_all_products_api():
    from src.utils.db_manager import get_all_products
    return get_all_products()
