# Nutrition AI App API
from .users import user_router
from .products import product_router
from .meal_plans import meal_plan_router

__all__ = ["user_router", "product_router", "meal_plan_router"]
