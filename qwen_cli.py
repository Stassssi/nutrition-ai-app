import requests
import os
import sys

# Убедитесь, что имя модели совпадает с тем, что вы скачали (qwen3-coder:latest или qwen2.5-coder:7b)
MODEL = "qwen3-coder:latest"
URL = "http://localhost:11434/api/generate"

print("🤖 Локальный AI-ассистент запущен! (Для выхода напишите 'выход' или 'exit')")
print("💡 СОВЕТ: Начните фразу с 'ФАЙЛ: имя_файла', чтобы я его прочитал и проанализировал.")

while True:
    try:
        user_input = input("\n👤 Вы: ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\n👋 До встречи!")
        sys.exit(0)
        
    if user_input.lower() in ['выход', 'exit', 'quit']:
        print("👋 До встречи!")
        sys.exit(0)
    if not user_input:
        continue
    
    prompt = user_input
    # Магия чтения файла по запросу
    if user_input.upper().startswith("ФАЙЛ:"):
        parts = user_input.split(":", 1)
        if len(parts) > 1:
            filename = parts[1].strip().split()[0] # Берем первое слово после "ФАЙЛ:"
            task = parts[1].strip()[len(filename):].strip()
            
            if os.path.exists(filename):
                try:
                    with open(filename, 'r', encoding='utf-8') as f:
                        file_content = f.read()
                    prompt = f"Вот содержимое файла '{filename}':\n\n```\n{file_content}\n```\n\nЗадача: {task if task else 'Проанализируй этот код, найди ошибки и предложи улучшения'}"
                except Exception as e:
                    print(f"⚠️ Не удалось прочитать файл: {e}")
                    continue
            else:
                print(f"⚠️ Файл '{filename}' не найден в текущей папке. Проверьте имя.")
                continue

    print("🤖 Qwen думает...", end="", flush=True)
    
    try:
        response = requests.post(URL, json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }, timeout=120) # 2 минуты на размышление
        
        response.raise_for_status()
        result = response.json()
        print("\n" + "="*60)
        print(result.get("response", "Нет ответа от модели"))
        print("="*60)
    except requests.exceptions.ConnectionError:
        print("\n❌ ОШИБКА: Не удалось подключиться к Ollama.")
        print("   Убедитесь, что Ollama запущен (выполните 'ollama serve' в другом окне терминала).")
    except Exception as e:
        print(f"\n❌ ОШИБКА: {e}")


