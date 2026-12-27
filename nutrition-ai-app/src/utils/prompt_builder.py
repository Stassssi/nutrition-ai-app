# Prompt builder utilities for Nutrition AI App


def build_user_analysis_prompt(user_data: dict, products_list: list) -> str:
    """Создание промпта для анализа пользователя
    
    Args:
        user_data: данные пользователя
        products_list: список доступных продуктов
        
    Returns:
        Строка с подготовленным промптом для LLM
    """
    prompt = f"""
    Вы — искусственный интеллект нутрициолог. Выполните анализ пользователя на основе предоставленных данных.
    
    ## Данные пользователя
    - Gender (пол): {user_data.get('gender', 'male')}
    - Age (возраст): {user_data.get('age', 0)}
    - Weight (вес): {user_data.get('weight', 0)} kg
    - Height (рост): {user_data.get('height', 0)} cm
    - Activity Level (уровень активности): {user_data.get('activity_level', 'sedentary')}
    - Goal (цель): {user_data.get('goal', 'maintenance')}
    - Dietary Restrictions (диетические ограничения): {user_data.get('dietary_restrictions', [])}
    
    ## Доступные продукты ({len(products_list)})
    {chr(10).join(f"  - {p['name']}: {p['category']} ({p['calories_per_100g']} ккал/100г)" for p in products_list)}
    
    ### Задачи:
    1. Рассчитайте BMR (базовый уровень метаболизма) по формуле Mifflin-St Jeor
    2. Определите суточную норму калорий с учётом цели и уровня активности
    3. Дайте рекомендации по питанию с учётом ограничений
    """
    
    return prompt


def build_meal_plan_prompt(user_id: str, target_calories: float, products_list: list) -> str:
    """Создание промпта для генерации плана питания
    
    Args:
        user_id: ID пользователя
        target_calories: целевое количество калорий
        products_list: список доступных продуктов
        
    Returns:
        Строка с подготовленным промптом для LLM
    """
    prompt = f"""
    Генерируйте детальный план питания для пользователя.
    
    ## Информация о пользователе
    - user_id: {user_id}
    - Целевое количество калорий: {target_calories:.0f} ккал/день
    
    ## Доступные продукты ({len(products_list)})
    1. {"; ".join(f"[{p['calories_per_100g']} ккал/100г] {p['name']}" for p in products_list)}
    
    ### Требования:
    - Убедитесь, что суммарное количество калорий не превышает {target_calories:.0f}
    - Предоставьте план сбалансированный по белкам, углеводам и жирам
    - Учтите возможные диетические ограничения пользователя
    - Форматируйте результат в JSON формате:
      {chr(10)}    {chr(10)}      "meal_plan": [
    }

    return prompt


def build_safety_check_prompt(user_data: dict, product_data: list) -> str:
    """Создание промпта для проверки безопасности продуктов
    
    Args:
        user_data: данные пользователя (включая аллергии и ограничения)
        product_data: данные о продуктах
        
    Returns:
        Строка с подготовленным промптом для LLM
    """
    prompt = f"""
    Проверьте соответствие продуктов требованиям пользователя с точки зрения безопасности.
    
    ## Пользователь
    - Gender: {user_data.get('gender', 'male')}
    - Dietary Restrictions (аллергии, ограничения): {user_data.get('dietary_restrictions', [])}
    
    ## Продукты для проверки ({len(product_data)})
    1. {"; ".join(f"[{p['allergens'] or 'none'}] {p['name']}" for p in product_data)}
    
    ### Проверьте:
    - Наличие аллергенов в продуктах относительно ограничений пользователя
    - Подтверждение vegan-статуса при необходимости
    - Соответствие диетическим принципам
    
    Форматируйте результат как список найденных потенциальных проблем.
    """
    
    return prompt


def build_calorie_distribution_prompt(total_calories: float, meal_count: int) -> str:
    """Создание промпта для расчёта распределения калорий по приёмам пищи
    
    Args:
        total_calories: общее количество калорий
        meal_count: количество приёмов пищи
        
    Returns:
        Строка с промптом
    """
    prompt = f"""
    Распределите {total_calories:.0f} калорий между {meal_count} приёмами пищи.
    
    ## Стандартное распределение:
    - Завтрак: 25% от суточного расчёта
    - Обед: 40% от суточного расчёта
    - Ужин: 35% от суточного расчёта
    
    Рассчитайте количество калорий для каждого приёма пищи и представьте результат.
    """
    
    return prompt


def format_meal_entry(product_name: str, quantity_g: float, calories: float) -> dict:
    """Форматирование записи о блюде в JSON-структуру
    
    Args:
        product_name: название продукта
        quantity_g: количество в граммах
        calories: калорийность порции
        
    Returns:
        Словарь с данными записи
    """
    return {
        "product": product_name,
        "quantity_grams": round(quantity_g, 2),
        "calories": round(calories, 1)
    }


def format_user_analysis_result(bmr: float, daily_calories: float, recommendations: list) -> dict:
    """Форматирование результата анализа пользователя
    
    Args:
        bmr: расчёт BMR
        daily_calories: суточные калории
        recommendations: список рекомендаций
        
    Returns:
        Словарь с результатами
    """
    return {
        "bmr": round(bmr, 1),
        "daily_calories_target": round(daily_calories, 0),
        "recommendations": recommendations
    }
