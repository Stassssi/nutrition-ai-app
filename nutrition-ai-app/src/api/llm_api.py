# LLM API Client for Nutrition AI App


class MockLLMClient:
    """Mock LLM клиент для тестирования без реального провайдера"""
    
    def __init__(self):
        self.response_count = 0
    
    async def chat(self, system_prompt: str, user_input: str, temperature: float = 0.7) -> dict:
        """Имитация запроса к LLM
        
        Args:
            system_prompt: промпт для системы
            user_input: ввод пользователя
            temperature: температура генерации (опционально)
            
        Returns:
            Словарь с ответом в формате {"role": "assistant", "content": "..."}
        """
        self.response_count += 1
        
        # Простая имитация ответа на основе ввода
        response = f"Mock-ответ от {self.__class__.__name__}:\n\n{system_prompt}\n\nВвод: {user_input}"
        
        return {
            "role": "assistant",
            "content": response,
            "model": "mock-llm-v1",
            "usage": {
                "prompt_tokens": len(user_input) // 4,
                "completion_tokens": len(response) // 4,
                "total_tokens": (len(user_input) + len(response)) // 4
            }
        }


class MockLlamClient:
    """Mock LLM клиент для тестирования (альтернативная версия с опечаткой для демонстрации)"""
    
    def __init__(self):
        self.error_count = 0
    
    async def chat(self, system_prompt: str, user_input: str, temperature: float = 0.7) -> dict:
        """Имитация запроса к LLM с возвратом ошибки для тестирования"""
        if self.error_count > 0 and len(user_input) < 20:
            raise Exception("Mock API Error: Connection failed")
        
        return {
            "role": "assistant",
            "content": f"Llam-ответ на промпт\n{user_input}"
        }


class LLMClient:
    """База клиентов для работы с LLM"""
    
    @staticmethod
    def create_mock() -> MockLLMClient:
        """Создать mock клиент"""
        return MockLLMClient()
    
    @staticmethod
    def create_illam_client() -> MockLlamClient:
        """Создать client с 'илламп' логикой для тестирования"""
        return MockLlamClient()


class LLMService:
    """Сервисная обёртка для работы с ИИ в приложении Nutrition AI"""
    
    def __init__(self, llm_client):
        self.llm_client = llm_client
    
    async def generate_user_analysis(self, user_data: dict) -> dict:
        """Генерация анализа пользователя через LLM
        
        Args:
            user_data: данные пользователя
            
        Returns:
            Анализ пользователя
        """
        from src.utils.db_manager import get_connection
        conn = get_connection()
        
        # Получаем список продуктов
        cursor = conn.cursor()
        cursor.execute("""
            SELECT product_id, name, category, calories_per_100g, 
                   protein_per_100g, carbs_per_100g, fats_per_100g, 
                   serving_size_g, is_vegan FROM products
        """)
        products = []
        for row in cursor.fetchall():
            product_data = {
                "product_id": row[0],
                "name": row[1],
                "category": row[2],
                "calories_per_100g": float(row[3]),
                "protein_per_100g": float(row[4]),
                "carbs_per_100g": float(row[5]),
                "fats_per_100g": float(row[6]),
                "serving_size_g": int(row[7]),
                "is_vegan": bool(row[8])
            }
            products.append(product_data)
        conn.close()
        
        # Получаем базовую информацию из db_manager
        from src.utils.db_manager import get_user, create_user
        
        # Создаём промпт для анализа пользователя
        gender = user_data.get("gender", "male")
        age = user_data.get("age", 30)
        weight = user_data.get("weight", 70)
        height = user_data.get("height", 175)
        
        # Расчёт BMR по формуле Mifflin-St Jeor
        if gender == "female":
            bmr = (655.1 + (9.6 * weight) + (1.8 * height) - (4.7 * age))
        else:
            bmr = (66.5 + (13.75 * weight) + (5.003 * height) - (6.755 * age))
        
        # Множители активности
        activity_multipliers = {
            "sedentary": 1.2,
            "lightly_active": 1.375,
            "moderately_active": 1.55,
            "very_active": 1.725
        }
        tdee = round(bmr * activity_multipliers.get(user_data.get("activity_level", "sedentary"), 1.2), 0)
        
        # Создаём промпт для LLM (упрощённая версия через base_prompt)
        from src.prompts.base_prompt import generate_user_analysis
        
        prompt = generate_user_analysis(user_data)
        response = await self.llm_client.chat(prompt, f"Анализ пользователя: {user_data}")
        
        return {
            "bmr": bmr,
            "tdee": tdee,
            "analysis": response["content"],
            "products_available": len(products)
        }
    
    async def generate_meal_plan(self, user_id: str, products_list: list, target_calories: float) -> dict:
        """Генерация плана питания через LLM
        
        Args:
            user_id: ID пользователя
            products_list: список продуктов
            target_calories: целевая калорийность
            
        Returns:
            План питания
        """
        from src.prompts.base_prompt import generate_meal_plan
        
        prompt = generate_meal_plan(user_id, products_list, target_calories)
        
        # Создаём промпт для LLM
        response = await self.llm_client.chat(prompt, f"Планирование питания для пользователя {user_id}")
        
        # Парсинг JSON ответа (упрощённая версия)
        import json
        try:
            content = response["content"]
            # Простая вставка кавычек для имитации
            meal_plan_json = json.dumps({
                "meal_plan": {
                    "date": "2024-12-22",  # Вставить текущую дату
                    "meals": [],  # Заполнить реальными данными
                    "total_calories": int(target_calories)
                }
            })
        except:
            meal_plan_json = content
        
        return {
            "user_id": user_id,
            "target_calories": target_calories,
            "meal_plan": json.loads(meal_plan_json),
            "llm_response": response["content"][:100] + "..."
        }


# Для запуска тестов без реального API
def get_mock_llm_client() -> MockLLMClient:
    return MockLLMClient()
