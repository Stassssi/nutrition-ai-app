"""Tests for LLM API Integration with Nutrition AI App"""


class TestMockLLMClient:
    """Тесты Mock LLM клиента - самые простые, не требуют асинхронности"""
    
    def test_mock_llm_client_chat(self):
        """Проверка работы MockLLMClient.chat()"""
        from src.api.llm_api import get_mock_llm_client
        
        llm_client = get_mock_llm_client()
        
        prompt = "Тестовый промпт"
        user_input = "Тестовый ввод пользователя"
        
        # MockLLMClient.chat - это асинхронный метод, но мы вызываем как синхронно
        response = llm_client.chat(prompt, user_input)
        
        # В mock-клиенте chat возвращает coroutine, нам нужно await его
        import asyncio
        
        result = asyncio.run(response)
        
        assert "role" in result
        assert "content" in result
        assert result["role"] == "assistant"
        print(f"\n✅ MockLLMClient Response received")


class TestLLMService:
    """Тесты LLM Service - вызываем через async"""
    
    def test_llm_service_chat_async(self):
        """Проверка работы LLM Service через асинхронный вызов"""
        import asyncio
        
        from src.api.llm_api import get_mock_llm_client, LLMService
        
        # Инициализация базы данных перед тестами
        from src.utils.db_manager import init_database
        init_database()
        
        llm_client = get_mock_llm_client()
        llm_service = LLMService(llm_client)
        
        async def test():
            user_data = {
                "gender": "female",
                "age": 28,
                "weight": 65,
                "height": 170,
                "activity_level": "moderately_active",
                "goal": "weight_loss"
            }
            
            result = await llm_service.generate_user_analysis(user_data)
            
            assert "bmr" in result
            assert isinstance(result["bmr"], (int, float))
            assert result["tdee"] > result["bmr"]  # TDEE должен быть больше BMR
            assert "analysis" in result
            
            print(f"\n✅ LLM Service User Analysis - BMR: {result['bmr']}, TDEE: {result['tdee']}")
        
        asyncio.run(test())


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
