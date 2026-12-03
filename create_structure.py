import os

# Полная структура файлов (пути относительно корня nutrition-ai-app)
files = [
    "README.md",
    "database/database.sqlite",
    "database/database_backup.sqlite",
    "database/sqlcipher.key",
    "src/main.py",
    "src/utils/db_manager.py",
    "src/utils/prompt_builder.py",
    "src/utils/security.py",
    "src/models/user.py",
    "src/models/product.py",
    "src/models/history.py",
    "src/prompts/base_prompt.py",
    "src/prompts/safety_disclaimers.py",
    "src/prompts/rag_handler.py",
    "src/api/app.py",
    "src/api/llm_api.py",
    "tests/test_db_manager.py",
    "tests/test_prompt_builder.py",
    "tests/test_security.py",
    "requirements.txt",
    ".gitignore",
]

root = "nutrition-ai-app"

for file_path in files:
    full_path = os.path.join(root, file_path)
    # Создаём родительские папки
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    # Создаём пустой файл
    with open(full_path, "w", encoding="utf-8") as f:
        pass
    print(f"Создан: {full_path}")

print("\nГотово. Структура создана в папке:", os.path.abspath(root))