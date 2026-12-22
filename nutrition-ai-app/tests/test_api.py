# Тесты для Nutrition AI App API - Local testing (не требует server)
import sys
sys.path.insert(0, "/Users/olgastasevich/Downloads/nutrition-ai-app/nutrition-ai-app")

from httpx2 import AsyncClient
from uvicorn.main import Server
from src.main import app


async def run_tests():
    """Запуск тестов через local FastAPI server"""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        # Test 1: root endpoint
        response = await ac.get("/")
        assert response.status_code == 200
        print("✓ test_root_endpoint PASSED")
        
        # Test 2: health check
        response = await ac.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"
        print("✓ test_health_check PASSED")
        
        # Test 3: create user
        user_data = {
            "user_id": "usr_001",
            "email": "test@example.com",
            "username": "testuser",
            "gender": "male",
            "age": 30,
            "weight": 75.0,
            "height": 180.0,
            "activity_level": "moderately_active"
        }
        response = await ac.post("/api/users", json=user_data)
        assert response.status_code in [200, 201]
        print("✓ test_create_user_via_api PASSED")
        
        # Test 4: get all users (should be empty if first time) or populated
        response = await ac.get("/api/users/")
        assert response.status_code == 200
        print("✓ test_get_all_users PASSED")
        
        # Test 5: products endpoint
        response = await ac.get("/api/products")
        assert response.status_code == 200
        print("✓ test_get_products_via_api PASSED")
        
        print("\nAll tests PASSED!")


if __name__ == "__main__":
    import asyncio
    asyncio.run(run_tests())
