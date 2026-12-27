import json
import sqlite3
from typing import List, Optional


DATABASE_PATH = "database/database.sqlite"


def init_database():
    """Инициализирует базу данных"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Создаём/переопределяем таблицы для чистого начального состояния
    # (используется только один раз при запуске FastAPI)
    cursor.execute("""CREATE TABLE IF NOT EXISTS users (user_id TEXT PRIMARY KEY, email TEXT UNIQUE NOT NULL, username TEXT UNIQUE NOT NULL, gender TEXT NOT NULL, age INTEGER CHECK(age >= 0), weight REAL CHECK(weight > 0), height REAL CHECK(height > 0), activity_level TEXT NOT NULL DEFAULT 'sedentary', goal TEXT NOT NULL DEFAULT 'maintenance', dietary_restrictions TEXT DEFAULT "", created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    
    cursor.execute("""CREATE TABLE IF NOT EXISTS products (product_id TEXT PRIMARY KEY, name TEXT NOT NULL, category TEXT NOT NULL, calories_per_100g REAL CHECK(calories_per_100g > 0), protein_per_100g REAL DEFAULT 0, carbs_per_100g REAL DEFAULT 0, fats_per_100g REAL DEFAULT 0, serving_size_g INTEGER CHECK(serving_size_g > 0), is_vegan INTEGER DEFAULT 0, allergens TEXT DEFAULT "", created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    
    cursor.execute("""CREATE TABLE IF NOT EXISTS history (history_id TEXT PRIMARY KEY, user_id TEXT NOT NULL, product_id TEXT NOT NULL, quantity_g REAL CHECK(quantity_g > 0), meal_type TEXT NOT NULL, notes TEXT DEFAULT NULL, created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)""")
    
    conn.commit()
    conn.close()


def get_connection():
    """Получает соединение с БД"""
    return sqlite3.connect(DATABASE_PATH)


def create_user(user_data):
    """Создаёт нового пользователя"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    gender_map = {"male": 1, "female": 2, "other": 3}
    goal_map = {"weight_loss": 1, "weight_gain": 2, "maintenance": 3, "health_optimization": 4}
    
    # Генерируем или берём user_id из данных
    provided_user_id = user_data.get("user_id")
    if not provided_user_id:
        # Используем timestamp как user_id если не предоставлен
        provided_user_id = str(user_data["age"] * 100 + user_data["weight"])
    
    cursor.execute("""INSERT INTO users (user_id, email, username, gender, age, weight, height, activity_level, goal, dietary_restrictions) 
                      VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        (provided_user_id, user_data["email"], user_data["username"],
         gender_map.get(user_data["gender"], "male"), user_data["age"],
         user_data["weight"], user_data["height"],
         user_data.get("activity_level", "sedentary"),
         goal_map.get(user_data["goal"], "maintenance"),
         str(user_data.get("dietary_restrictions", []))))
    
    conn.commit()
    user_id = provided_user_id  # Возвращаем предоставленный ID или сгенерированный
    conn.close()
    return user_id


def get_user(user_id):
    """Получает пользователя по ID"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    
    if not row:
        return None
    
    conn.close()
    return {
        "user_id": row[0],
        "email": row[1],
        "username": row[2],
        "gender": row[3],
        "age": row[4],
        "weight": row[5],
        "height": row[6],
        "activity_level": row[7],
        "goal": row[8],
        "dietary_restrictions": json.loads(row[9]) if row[9] else []
    }


def get_all_products():
    """Получает все продукты"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("""SELECT product_id, name, category, calories_per_100g, protein_per_100g, carbs_per_100g, fats_per_100g, serving_size_g, is_vegan FROM products""")
    
    products = []
    for row in cursor.fetchall():
        product = {
            "product_id": row[0],
            "name": row[1],
            "category": row[2],
            "calories_per_100g": row[3],
            "protein_per_100g": row[4],
            "carbs_per_100g": row[5],
            "fats_per_100g": row[6],
            "serving_size_g": row[7],
            "is_vegan": row[8] == 1
        }
        products.append(product)
    
    conn.close()
    return products


def get_users():
    """Получает всех пользователей"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT user_id, email, username FROM users")
    
    users = []
    for row in cursor.fetchall():
        users.append({"user_id": row[0], "email": row[1], "username": row[2]})
    
    conn.close()
    return users


def create_history_item(history_data):
    """Создаёт запись в истории"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("""INSERT INTO history (history_id, user_id, product_id, quantity_g, meal_type, notes) VALUES (?, ?, ?, ?, ?, ?)""",
        (history_data["history_id"], history_data["user_id"], history_data["product_id"],
         history_data["quantity_g"], history_data["meal_type"], history_data.get("notes")))
    
    conn.commit()
    conn.close()


def get_history(user_id):
    """Получает историю пользователя"""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    cursor.execute("""SELECT h.*, p.name, p.category, p.is_vegan FROM history h JOIN products p ON h.product_id = h.product_id WHERE h.user_id = ? ORDER BY h.created_at DESC""", (user_id,))
    
    history = []
    for row in cursor.fetchall():
        record = {
            "history_id": row[0],
            "user_id": row[1],
            "product_id": row[2],
            "quantity_g": row[3],
            "meal_type": row[4],
            "notes": row[5],
            "created_at": row[6],
            "product_name": row[7],
            "product_category": row[8],
            "is_vegan": row[9] == 1
        }
        history.append(record)
    
    conn.close()
    return history
