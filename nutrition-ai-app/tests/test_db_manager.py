import sys
sys.path.insert(0, "/Users/olgastasevich/Downloads/nutrition-ai-app/nutrition-ai-app")

from src.utils.db_manager import init_database, get_user, create_user, get_users
DATABASE_PATH = "database/database.sqlite"
class TestDBManager:
    def setup_method(self):
        """Сбрасываем БД перед каждым тестом"""
        import sqlite3
        
        # Инициализируем БД (создаёт/переопределяет все таблицы)
        init_database()
        
        # Очищаем таблицу users (если есть предыдущие данные)
        conn = sqlite3.connect(DATABASE_PATH)
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users")
        conn.commit()
        conn.close()
    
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
        # Создаём тестовых данных для теста
        user_data_1 = {
            "user_id": "test_001",
            "email": "test1@example.com",
            "username": "testuser1_test",
            "gender": "male",
            "age": 30,
            "weight": 75,
            "height": 175,
            "activity_level": "moderately_active",
            "goal": "muscle_gain"
        }
        
        user_data_2 = {
            "user_id": "test_002",
            "email": "test2@example.com",
            "username": "testuser2_test",
            "gender": "female",
            "age": 25,
            "weight": 60,
            "height": 165,
            "activity_level": "lightly_active",
            "goal": "weight_loss"
        }
        
        create_user(user_data_1)
        create_user(user_data_2)
        
        users = get_users()
        assert isinstance(users, list), "Должно вернуть список пользователей"
        assert len(users) == 2, f"Должно быть 2 пользователя, но найдено {len(users)}"


if __name__ == "__main__":
    test = TestDBManager()
    print("Running tests...")
    test.test_create_user()
