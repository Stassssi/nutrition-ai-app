# Тесты для Nutrition AI App API - Local testing (не требует server)
import sys
sys.path.insert(0, "/Users/olgastasevich/Downloads/nutrition-ai-app/nutrition-ai-app")

import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.utils.db_manager import init_database


@pytest.fixture(scope="function")
def clear_database():
    """Сбрасывает БД перед каждым тестом"""
    import sqlite3
    DATABASE_PATH = "database/database.sqlite"
    
    yield
    
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    # Удаляем все записи
    cursor.execute("DELETE FROM users")
    cursor.execute("DELETE FROM products")
    cursor.execute("DELETE FROM history")
    conn.commit()
    conn.close()


@pytest.mark.asyncio
async def test_root_endpoint():
    """Test 1: root endpoint"""
    with TestClient(app) as client:
        response = client.get("/")
        assert response.status_code == 200
        print("✓ test_root_endpoint PASSED")


@pytest.mark.asyncio
async def test_health_check(clear_database):
    """Test 2: health check"""
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "ok"
        print("✓ test_health_check PASSED")


@pytest.mark.asyncio
async def test_create_user_via_api(clear_database):
    """Test 3: create user"""
    with TestClient(app) as client:
        user_data = {
            "user_id": "usr_001",
            "email": "test@example.com",
            "username": "testuser_001",
            "gender": "male",
            "age": 30,
            "weight": 75.0,
            "height": 180.0,
            "activity_level": "moderately_active"
        }
        response = client.post("/api/users", json=user_data)
        assert response.status_code in [200, 201]
        print("✓ test_create_user_via_api PASSED")


@pytest.mark.asyncio
async def test_get_all_users(clear_database):
    """Test 4: get all users"""
    with TestClient(app) as client:
        response = client.get("/api/users/")
        assert response.status_code == 200
        print("✓ test_get_all_users PASSED")


@pytest.mark.asyncio
async def test_products_endpoint(clear_database):
    """Test 5: products endpoint"""
    with TestClient(app) as client:
        response = client.get("/api/products")
        assert response.status_code == 200
        print("✓ test_products_endpoint PASSED")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
