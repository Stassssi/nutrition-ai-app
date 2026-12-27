# Документация приложения Nutrition AI

## 📋 Содержание
1. [Юзакейсы (Use Cases)](#юзакейсы-use-cases)
   - [Авторизация](#юзакейс-авторизация)
   - [Просмотр и редактирование профиля пользователя](#юзакейс-просмотр-и-редактирование-профиля-пользователя)
   - [Создание плана питания](#юзакейс-создание-плана-питания)
   - [Видение анализа здоровья пользователя](#юзакейс-видение-анализа-здоровья-пользователя)
2. [Диаграммы последовательности](#диаграммы-последовательности)
3. [Структура проекта](#структура-проекта)

---

## Юзакейсы (Use Cases)

### 📌 Условные обозначения
| Символ | Описание |
|--------|----------|
| **Actor** | Пользователь (клиент) или системный компонент |
| **Boundary** | UI экраны мобильного приложения |
| **Control** | Сервис логической обработки данных |
| **Entity** | База данных с пользователями, продуктами, планами |

---

### 🎯юзакейс-1: Авторизация

#### Описание
Пользователь регистрируется или вводит свои данные в приложении.

#### Сценарии успеха (Happy Path)
1. Пользователь заходит на экран авторизации
2. Заполняет форму регистрации (email, username, gender, age, weight, height, activity_level, goal, dietary_restrictions)
3. Кликает кнопку "Зарегистрироваться"
4. Данные отправляются в API `/api/users/` методом POST
5. Сервер возвращает `{"status": "created", "user_id": ...}`
6. Пользователь видит уведомление "Успешная регистрация!"
7. Переход на главную страницу Dashboard

#### Альтернативные потоки (Alternative Flows)
| Шаг | Решение | Причина |
|-----|---------|---------|
| Поле email невалидно | Отобразить ошибку: "Пожалуйста, введите корректный email" | Валидация на клиенте |
| Пользователь уже существует | Переписать запрос с GET /api/users/{user_id} при повторном отправке | Обновление профиля вместо создания |
| Нет интернета/API недоступно | Показывать экран "Нет соединения с сервером" | Обработка ошибок сети |

#### Сценарий исключения (Exception Flow)
1. Пользователь пытается зарегистрироваться с дублирующим email
2. API возвращает HTTP 400 или ошибку сервера
3. Приложение показывает уведомление ошибки: "Ошибка при регистрации. Попробуйте снова."
4. Пользователь может отменить операцию

---

### 🎯юзакейс-2: Просмотр и редактирование профиля пользователя

#### Описание
Пользователь может просмотреть свои данные или отредактировать информацию о себе.

#### Сценарии успеха (Happy Path)
1. Пользователь заходит в приложение через авторизацию
2. Видит профиль пользователя на главном экране Dashboard
3. Кликает на иконку "Профиль" или "Редактировать"
4. Открывается форма редактирования с данными текущего пользователя
5. Пользователь изменяет поле (например, возраст или цель)
6. Жалобу "Сохранить изменения"
7. Данные обновляются в БД через GET /api/users/{user_id}
8. Уведомление: "Профиль успешно обновлён!"
9. Переход на главную страницу

#### Альтернативные потоки
| Шаг | Решение | Причина |
|-----|---------|---------|
| Пользователь не авторизован | Показывать экран авторизации | Защита доступа к профилю |
| API возвращает 404 "User not found" | Отобразить ошибку: "Пользователь не найден" | Проверка существования записи |

---

### 🎯юзакейс-3: Создание плана питания

#### Описание
Пользователь создаёт индивидуальное меню с продуктами на основе калорийности.

#### Сценарии успеха (Happy Path)
1. Пользователь заходит на DashboardScreen и видит свои данные
2. Клик по кнопке "Создать план питания"
3. Открывается MealPlanScreen с полем `target_calories` (числовое поле ввода)
4. Пользователь вводит количество ккал (например, 2000)
5. Добавляет продукты из списка (выбирает product_id и вводит quantity_g в граммах)
6. Кнопка "Добавить" добавляет продукт в список
7. Пользователь заполняет все поля: user_id, date, meals[] с продуктами
8. Жалобу "Создать план" (POST /api/meal-plans)
9. Сервер возвращает `{"status": "created", "plan_id": ...}`
10. План сохраняется в БД и отображается пользователю

#### Альтернативные потоки
| Шаг | Решение | Причина |
|-----|---------|---------|
| Пользователь не выбрал продукты для добавления | Показывать уведомление: "Пожалуйста, добавьте хотя бы один продукт" | Обязательное условие |
| API возвращает ошибку при создании | Показать уведомление: "Ошибка при создании плана. Проверьте данные." | Обработка ошибок сервера |
| Пользователь не указал target_calories | Валидация на клиенте: "Укажите целевое количество калорий" | Данные нужны для расчёта |

---

### 🎯юзакейс-4: Видение анализа здоровья пользователя

#### Описание
Используя Mock LLM API, система анализирует данные пользователя и генерирует персонализированный отчёт.

#### Сценарии успеха (Happy Path)
1. Пользователь заходит на экран с анализом или открывает кнопку "Мой анализ"
2. Система вызывает POST /api/users/{user_id}/analysis через LLMService
3. Mock API возвращает рассчитанный BMR, TDEE и текст анализа
4. Уведомление: "Анализ готов!"
5. Пользователь видит карточку с результатом
6. Клик по результату показывает полный анализ (до 500 символов)

#### Альтернативные потоки
| Шаг | Решение | Причина |
|-----|---------|---------|
| User ID не найден (404) | Показать ошибку: "Пользователь не найден" | Проверка существования записи |
| LLM API недоступен | Показывать заглушку/mock-ответ или уведомление об ошибке | fallback к тестовым данным |

#### Результат аналитики:
```json
{
    "bmr": 1600.5,         // Базовый метаболизм (ккал/день)
    "tdee": 2450.3,       // Обменные потребности с активностью (ккал/день)
    "analysis": "Ваш базовый метаболизм составляет 1600 ккал...",
    "products_available": ["Avocado", "Chicken Breast", "Oats"]
}
```

---

## 📊 Диаграммы последовательности

### 1. Авторизация пользователя (AuthSequence)

```mermaid
sequenceDiagram
    participant P as Пользователь<br/>(Mobile App)
    participant UI as AuthScreen<br/>(UI)
    participant C as API Server<br/>(FastAPI)
    participant B as БД<br/>(SQLite)
    
    P->>P: Открывает приложение
    activate P
    
    Note over P: Пользователь не авторизован
    P->>UI: Нажимает "Регистрация" или "Вход"
    UI->>P: Показывает форму входа/регистрации
    
    Note over P: Заполнение данных (email, username, gender...)
    
    P->>UI: Отправляет данные на регистрацию
    activate UI
    
    UI->>UI: Валидация данных (на клиенте)
    
    alt Данные невалидны
        UI->>P: Отобразить ошибку валидации
    else Данные валидны
        UI->>C: POST /api/users/
        Note over C: Проверка существования<br/>(если email уже существует)
        alt Пользователь уже существует
            C->>UI: HTTP 200 + user data
            P->>UI: Показать профиль вместо регистрации
            activate UI
            
            UI->>UI: Обновить существующую запись
            Note over UI: GET /api/users/{user_id} или<br/>PATCH запросы
            
            deactivate UI
        else Новый пользователь
            C->>B: INSERT user_table (email, username...)
            B-->>C: Запись сохранена
            Note over C: Вернуть user_id и status
    
            C-->>UI: POST /api/users/ + response
            UI->>P: Уведомление "Регистрация успешна!"
            UI->>UI: Переход к DashboardScreen
            
            deactivate UI
        end
    end
    
    Note over UI, UI: Авторизованный пользователь<br/>переходит на Dashboard
```

---

### 2. Просмотр профиля пользователя (ProfileSequence)

```mermaid
sequenceDiagram
    participant P as Пользователь<br/>(Mobile App)
    participant UI as DashboardScreen<br/>(UI)
    participant C as API Server<br/>(FastAPI)
    
    Note over P, UI: Пользователь уже авторизован
    
    UI->>P: Отобразить профиль (email, gender...)
    Note over UI: Данные из сессии + GET /api/users/{user_id}
    
    P->>UI: Клик по "Редактировать"
    activate UI
    
    UI->>C: GET /api/users/{user_id}
    Note over C: Получить данные пользователя<br/>из БД (SQLite)
    
    C-->>UI: Ответ с данными пользователя
    
    alt Пользователь не найден
        UI->>P: Отобразить ошибку 404
        deactivate UI
    else Пользователь найден
        UI->>UI: Отправить форму редактирования
        Note over UI: Заполнить поля<br/>(age, weight, goal...)
        
        P->>UI: Изменить данные (например, вес)
        P->>UI: Нажать "Сохранить"
        
        UI->>C: PATCH /api/users/{user_id}
        Note over C: Обновить запись в БД
        
        C-->>UI: HTTP 200 + ответ
        
        UI->>P: Уведомление "Профиль обновлён!"
        deactivate UI
    end
```

---

### 3. Создание плана питания (MealPlanSequence)

```mermaid
sequenceDiagram
    participant P as Пользователь<br/>(Mobile App)
    participant UI as MealPlanScreen<br/>(UI)
    participant C as API Server<br/>(FastAPI)
    participant B as БД<br/>(SQLite)
    
    Note over P, UI: Пользователь видит Dashboard
    
    P->>UI: Нажимает "Создать план"
    activate UI
    
    UI->>P: Показывает форму создания плана
    Note over UI: Поля:<br/>- Target Calories<br/>- Дата (опционально)<br/>- Список продуктов
    
    P->>UI: Вводит target_calories = 2000
    
    alt Пользователь не выбрал продукты
        UI->>P: Отобразить ошибку "Добавьте хотя бы один продукт"
        
        deactivate UI
        Note over UI: Переход к добавлению продуктов
        
    else Пользователь выбирает продукты
        P->>UI: Нажимает "+" (добавить продукт)
        activate UI
        
        UI->>C: GET /api/products/
        Note over C: Загрузить все продукты из БД
        C-->>UI: Список продуктов
        
        UI->>P: Отобразить карточки продуктов
        P->>UI: Выбрать продукт (например, Авокадо)
        
        P->>UI: Ввести quantity_g = 150
        
        P->>UI: Нажать "Добавить в план"
        UI->>UI: Добавить в список meals[]
        Note over UI: Построить массив:<br/>[{product_id, quantity_g}]
        
        P->>UI: Нажимает "Создать план"
        deactivate UI
        
        alt Данные не валидны
            UI->>P: Отобразить ошибку валидации
            
            deactivate UI
        else Данные валидны
            UI->>C: POST /api/meal-plans
            Note over C: Включить LLMService<br/>с user_id для анализа
            
            activate C
            
            C->>B: INSERT meal_plan_table (user_id, date...)<br/>CREATE HISTORY_ITEMS (history_id...)
            
            B-->>C: Запись сохранена
            
            Note over C: Логика расчёта калорий,<br/>возможный LLM-анализ
            
            C-->>UI: POST /api/meal-plans + response<br/>{plan_id, total_calories}
            
            UI->>P: Уведомление "План создан!"
            Note over UI: Показывать план с деталями
            
            deactivate UI
        end
        
    end
```

---

### 4. Видение анализа здоровья (HealthAnalysisSequence)

```mermaid
sequenceDiagram
    participant P as Пользователь<br/>(Mobile App)
    participant UI as DashboardScreen<br/>(UI)
    participant C as API Server<br/>(FastAPI)
    participant B as БД<br/>(SQLite)
    participant L as MockLLM<br/>(LLM Service)
    
    Note over P, UI: Пользователь авторизован
    
    P->>UI: Клик по "Мой анализ"
    activate UI
    
    UI->>C: POST /api/users/{user_id}/analysis
    Note over C: Получить данные из БД:<br/>- user data<br/>- dietary restrictions<br/>- goal (weight_loss/weight_gain)
    
    C->>B: SELECT * FROM users WHERE user_id = ?
    B-->>C: Данные пользователя
    
    C->>L: generate_user_analysis(user_data)
    Note over L: Рассчитать:<br/>- BMR (формула)<br/>- TDEE (с активностью)<br/>- Анализ по goal + продуктам
    Note over L: Mock API возвращает<br/>заглушку или предзагруженный ответ
    
    L-->>C: {bmr, tdee, analysis, products_available}
    
    C->>B: INSERT history_items (user_id, product_id, quantity...)
    B-->>C: История обновлена
    
    C-->>UI: POST /api/users/{user_id}/analysis + response
    
    UI->>P: Отобразить карточку анализа
    Note over UI: Показывать:<br/>- BMR<br/>- TDEE<br/>- Текст анализа<br/>- Рекомендуемые продукты
    
    P->>UI: Клик по "Добавить в план" или<br/>"Скачать результат"
    deactivate UI
```

---

## 📁 Структура проекта

### Расположение ключевых файлов в `/Users/olgastasevich/Downloads/nutrition-ai-app/nutrition-ai-app/src/`

```
nutrition-ai-app/
├── main.py                          # FastAPI app с роутерами
├── database/                        # Локальная БД SQLite (если есть)
│   └── nutrition.db                # Файл базы данных (опционально)
├── src/
│   ├── api/                         # API роутеры и эндпоинты
│   │   ├── __init__.py
│   │   ├── app.py                   # Главная FastAPI конфигурация
│   │   ├── llm_api.py               # Mock LLM сервис (LLMService)
│   │   ├── users.py                 # Роутер /api/users
│   │   ├── products.py               # Роутер /api/products
│   │   └── meal_plans.py             # Роутер /api/meal-plans
│   ├── models/                      # Pydantic модели данных
│   │   ├── __init__.py
│   │   ├── user.py                  # User, UserCreate, UserUpdate
│   │   ├── product.py               # Product, ProductCreate
│   │   └── meal_plan.py             # MealPlan, MealEntry
│   ├── prompts/                     # Промпты для LLM (если используется)
│   │   ├── base_prompt.py           # Базовые промпты
│   │   ├── rag_handler.py           # Обработка RAG запросов
│   │   └── safety_disclaimers.py    # Заключения безопасности
│   ├── utils/                       # Утилиты и сервисы
│   │   ├── __init__.py
│   │   ├── db_manager.py            # Управление SQLite (CRUD операции)
│   │   ├── prompt_builder.py        # Конструктор промпов
│   │   └── security.py               # Безопасность паролей/вход
│   └── main.py                      # Запуск uvicorn сервера
├── tests/                           # Тесты API (pytest)
│   └── test_routes.py              # Примеры тестов роутеров
├── requirements.txt                 # Зависимости (fastapi, uvicorn, pydantic)
└── README.md                       # Документация проекта
```

### Основные зависимости (`requirements.txt`)

```bash
fastapi>=0.104.0          # Web framework и API роутеры
uvicorn>=0.24.0           # ASGI server для FastAPI
pydantic>=2.5.0           # Pydantic модели (User, Product...)
pytest>=7.4.0             # Тестирование через pytest
requests>=2.31.0          # HTTP запросы к API
aiosqlite                 # SQLite синхронная БД
```

---

## 🔄 Взаимодействие между компонентами

### Данные, передаваемые по API (REST)

#### 1. POST /api/users/ — Регистрация пользователя

| Поле | Тип | Описание | Обязательное |
|------|-----|----------|--------------|
| `email` | str | Email пользователя | Да |
| `username` | str | Имя пользователя | Да |
| `gender` | Enum | male/female/other | Да |
| `age` | int | Возраст в годах | Да |
| `weight` | float | Вес в кг | Да |
| `height` | float | Рост в см | Да |
| `activity_level` | Enum | sedentary/... | Да |
| `goal` | Enum | weight_loss/maintenance/... | Да |
| `dietary_restrictions` | List[str] | Ограничения по диете | Нет |

```json
{
    "email": "user@example.com",
    "username": "john_doe",
    "gender": "male",
    "age": 30,
    "weight": 80.5,
    "height": 175.0,
    "activity_level": "moderately_active",
    "goal": "weight_loss",
    "dietary_restrictions": ["vegan"]
}
```

#### 2. GET /api/products/ — Список всех продуктов

| Поле | Тип | Описание |
|------|-----|----------|
| `product_id` | str | ID продукта (автогенерация) |
| `name` | str | Название продукта |
| `category` | str | Категория (veggies, proteins...) |
| `calories_per_100g` | float | Калории на 100г |
| `protein_per_100g` | float | Белки на 100г |
| `carbs_per_100g` | float | Углеводы на 100г |
| `fats_per_100g` | float | Жиры на 100г |
| `serving_size_g` | int | Размер порции в г |

#### 3. POST /api/meal-plans — Создание плана питания

| Поле | Тип | Описание |
|------|-----|----------|
| `user_id` | str | ID пользователя |
| `date` | Optional[Date] | Дата (опционально) |
| `meals` | List[Object] | Список приёмов пищи |

**Объект MealEntry:**
```json
{
    "meal_number": 1,          // Номер приёма пищи (1-3...)
    "product_id": "prod_abc123",
    "quantity_g": 150.0       // Количество в граммах
}
```

---

## 🎨 Визуальные компоненты UI

### Типы экранов

| Экран | Название | Роль |
|-------|---------|------|
| `AuthScreen` | Авторизация/Регистрация | Вход, регистрация нового пользователя |
| `DashboardScreen` | Главная страница | Просмотр профиля, продуктов, кнопок действий |
| `MealPlanScreen` | Планирование питания | Создание меню с продуктами и калорийностью |

### Типы компонентов UI (в соответствии с документацией)

1. **Формы** — инпуты, селекты, чекбоксы для валидации
2. **Карточки** — отображение продуктов/планов питания
3. **Кнопки** — гла́вные (фиолетовый), второстепенные (зелёный), опасности (красный)
4. **Списки** — скроллябильная область для списка продуктов
5. **Прогресс-бары** — визуализация уровней активности

---

## 🧪 Примеры тестовых данных

### Тестовый пользователь (из AuthScreen):

```python
{
    "email": "test@example.com",
    "username": "TestUser123",
    "gender": "female",
    "age": 30,
    "weight": 70.5,
    "height": 165.0,
    "activity_level": "moderately_active",
    "goal": "weight_loss",
    "dietary_restrictions": ["vegan"]
}
```

### Тестовый продукт (из /api/products):

```python
{
    "product_id": "prod_1",
    "name": "Авокадо",
    "category": "veggies",
    "calories_per_100g": 160,
    "protein_per_100g": 2.5,
    "carbs_per_100g": 9.0,
    "fats_per_100g": 15.0,
    "serving_size_g": 100,
    "is_vegan": True
}
```

### Результат анализа здоровья (Mock LLM):

```python
{
    "bmr": 1600.5,      # Базовый метаболизм (ккал/день)
    "tdee": 2450.3,     # ТДЭП с активностью (ккал/день)
    "analysis": "Ваш базовый метаболизм составляет 1600 ккал... <br/>Для похудения нужно дефицит в 500 ккал...",
    "products_available": ["Avocado", "Chicken Breast", "Oats"]
}
```

---

## 📊 Метрики и мониторинг

### Ключевые метрики для отслеживания:
- **Таргет калорий**: средний `target_calories` (2000 ± 500 ккал)
- **Активность**: уровень пользователя (% от sedentary до very_active)
- **Цель**: тип goal (weight_loss/maintenance/weight_gain)

### Статусы API ответов:

| HTTP код | Значение |
|----------|----------|
| 200 | Успешно — данные созданы или получены |
| 400 | Ошибка валидации данных (невалидный input) |
| 404 | Пользователь/продукт не найден |
| 500 | Внутренняя ошибка сервера |
