import requests

def ask_agent(model, prompt):
    r = requests.post("http://localhost:11434/api/generate", json={
        "model": model,
        "prompt": prompt,
        "stream": False
    })
    r.raise_for_status()
    return r.json()["response"]

def pipeline(user_request):
    print("=== 1. Аналитик формализует требования ===")
    requirements = ask_agent("analyst", f"Формализуй требования для следующей задачи:\n{user_request}")
    print(requirements)

    print("\n=== 2. Разработчик пишет код ===")
    code = ask_agent("coder", f"Напиши код по этим требованиям:\n{requirements}")
    print(code)

    print("\n=== 3. Тестировщик пишет тесты ===")
    tests = ask_agent("tester", f"Напиши тесты для этого кода:\n{code}")
    print(tests)

    return {"requirements": requirements, "code": code, "tests": tests}

if __name__ == "__main__":
    pipeline("Нужна функция для чтения CSV-файла и возврата списка словарей")