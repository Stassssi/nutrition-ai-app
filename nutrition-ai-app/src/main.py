from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import json

from src.api.users import router as user_router
from src.api.products import router as product_router
from src.api.meal_plans import router as meal_plan_router


# Глобальный префикс для всех роутеров (вместо /api/)
app.router_prefix = "/api"

app = FastAPI(
    title="Nutrition AI App API",
    description="API для нутрициологического приложения с поддержкой агентов",
    version="1.0.0"
)

# CORS настройки для мобильных приложений
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Для production укажите домены мобильного приложения
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def on_startup():
    from src.utils.db_manager import init_database
    init_database()


# API роутеры
app.include_router(user_router)
app.include_router(product_router)
app.include_router(meal_plan_router)


@app.get("/", tags=["root"])
def root():
    return {
        "service": "Nutrition AI App API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True
    )
