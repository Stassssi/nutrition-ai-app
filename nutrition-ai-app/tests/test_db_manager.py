import sys
sys.path.insert(0, "/Users/olgastasevich/Downloads/nutrition-ai-app/nutrition-ai-app")

from src.utils.db_manager import init_database, get_user, create_user, get_users


class TestDBManager:
    def test_create_user(self):
        """Тест создания пользователя"""
        user_data = {
            "user_id": "test_001",
            "email": "test@example.com",
            "username": "testuser",
            "gender": "male",
            "age": 30,
            "weight": 75,
            "height": 180,
            "activity_level": "moderately_active",
            "goal": "maintenance"
        }
        
        new_id = create_user(user_data)
        assert new_id == "test_001", "ID пользователя должен соответствовать"
        
        # Проверка пользователя в БД
        retrieved_user = get_user("test_001")
        assert retrieved_user is not None, "Пользователь должен быть создан"
        assert retrieved_user["age"] == 30
        
    def test_get_all_users(self):
        """Тест получения всех пользователей"""
        users = get_users()
        assert isinstance(users, list), "Должно вернуть список пользователей"
        assert len(users) > 0, "Не должно быть пустой список"


if __name__ == "__main__":
    test = TestDBManager()
    print("Running tests...")
    test.test_create_user()
    print("✓ test_create_user passed")
    
    test.test_get_all_users()
    print("✓ test_get_all_users passed")
    print("\nAll tests passed!")
