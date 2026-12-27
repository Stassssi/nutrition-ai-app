import json

def get_bmr_calculator(user_gender, user_age, user_weight, user_height):
    """Формула расчета базового обмена веществ"""
    if user_gender == "female":
        return (655.1 + (9.6 * user_weight) + (1.8 * user_height) - (4.7 * user_age))
    else:
        return (66.5 + (13.75 * user_weight) + (5.003 * user_height) - (6.755 * user_age))

def get_meal_calorie_distribution(total_calories, meal_count):
    """Распределение калорий по приемам пищи"""
    return [round(total_calories / meal_count * 0.3), round(total_calories / meal_count * 0.45), round(total_calories / meal_count * 0.25)]

def generate_user_analysis(user_data):
    """Генерация промпта для анализа пользователя"""
    gender = user_data.get("gender", "male")
    age = user_data.get("age", 30)
    weight = user_data.get("weight", 70)
    height = user_data.get("height", 175)
    goal_map = {
        "weight_loss": "Похудение",
        "weight_gain": "Набор веса", 
        "maintenance": "Поддержание веса",
        "health_optimization": "Оптимизация здоровья"
    }
    
    bmr = get_bmr_calculator(gender, age, weight, height)
    activity_multipliers = {"sedentary": 1.2, "lightly_active": 1.375, "moderately_active": 1.55, "very_active": 1.725}
    tdee = round(bmr * activity_multipliers.get(user_data.get("activity_level", "sedentary"), 1.2), 0)
    
    prompt = f"""
Ты нутрициолог-аналитик.

Задача: {goal_map.get(user_data["goal"], 'Не указана')}.
Пользовательские данные: {gender}, {age} лет, вес {weight} кг, рост {height} см.
Активность: {user_data.get("activity_level", "sedentary").replace("_", " ")}.

Целевая калорийность: {tdee} ккал.

Создай анализ и распределение калорий:
{json.dumps({"goal": user_data["goal"], "analysis_complete": True})}
"""
    return prompt

def generate_meal_plan(user_id, products_list, target_calories):
    """Генерация промпта для создания плана питания"""
    from datetime import date
    
    prompt = f"""
Ты нутрициолог-планировщик.

Создай план питания на {date.today()}, пользователь ID: {user_id}.
Целевая калорийность: {target_calories} ккал.

Доступные продукты ({len(products_list)}):
{json.dumps(products_list)}

Выведи JSON с планом:
{
  "meal_plan": {
    "date": "YYYY-MM-DD",
    "meals": [
      {"meal_number": 1, "products": [...]},
      {"meal_number": 2, "products": [...]},
      {"meal_number": 3, "products": [...]}
    ],
    "total_calories": {target_calories}
  }
}
"""
    return prompt

def retrieve_knowledge_base_info(knowledge_base):
    """Получение информации из базы знаний (RAG)"""
    return f"База знаний содержит информацию по {len(knowledge_base)} записям. " + \
           "Для каждого запроса выполни поиск похожих записей."
