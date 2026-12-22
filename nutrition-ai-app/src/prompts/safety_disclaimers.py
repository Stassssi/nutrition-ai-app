def get_safety_recommendations(user_data):
    """Генерация промпта для рекомендаций безопасности"""
    age = user_data.get("age", 30)
    weight = user_data.get("weight", 70)
    diet_restrictions = user_data.get("dietary_restrictions", [])
    
    recommendations = []
    
    if age > 65:
        recommendations.append("Важно контролировать количество соли и белка")
    
    conditions = ["diabetes", "hypertension", "kidney_disease"]
    user_conditions = [c.lower() for c in user_data.get("medical_conditions", [])]
    
    for condition in conditions:
        if any(c in cond for cond in user_conditions):
            recommendations.append(f"При {condition} ограничивай соответствующие нутриенты")
    
    safe_products = [
        "Фрукты и овощи (низкокалорийные)",
        "Бобовые",
        "Морская рыба"
    ]
    
    if diet_restrictions and any("vegetarian" in r.lower() for r in diet_restrictions):
        safe_products.append("Овощи и фрукты (веганские опции)")
    
    disclaimer = f"""Ты медицинский консультант.

Пользователь: {age} лет, вес {weight} кг.
Ограничения по питанию: {', '.join(diet_restrictions)}

Рекомендации безопасности:
{chr(10).join(recommendations)}

Дополнительные советы:
{chr(10).join(safe_products)}"""
    return disclaimer


def validate_allergen_safety(product_data, user_restrictions):
    """Проверка безопасности продукта с точки зрения аллергенов"""
    allergens = product_data.get("allergens", [])
    
    unsafe = []
    for restriction in user_restrictions:
        lower_all = [a.lower() for a in allergens]
        lower_restriction = r.lower() if isinstance(r, str) else r
        if any(all.lower() in lower_restriction for all in lower_all):
            unsafe.append(restriction)
    
    if unsafe:
        return f"Внимание! Продукт содержит аллергены: {', '.join(unsafe)}"
    return "Продукт безопасен для пользователя"

