# Security utilities for Nutrition AI App
import hashlib
import secrets


def generate_password_hash(password: str) -> str:
    """Генерация безопасного хеши пароля с использованием salt"""
    salt = secrets.token_hex(16)
    password_hash = hashlib.sha256((password + salt).encode()).hexdigest()
    return f"{salt}${password_hash}"


def verify_password(password: str, password_hash: str) -> bool:
    """Проверка пароля против хеши"""
    if "$" not in password_hash:
        return False
    
    salt, stored_hash = password_hash.split("$", 1)
    new_hash = hashlib.sha256((password + salt).encode()).hexdigest()
    return new_hash == stored_hash


def hash_id(user_id: str) -> str:
    """Шифрование ID пользователя для защиты конфиденциальности"""
    return hashlib.sha256(user_id.encode()).hexdigest()[:32]


def validate_input(data: dict, required_fields: list) -> tuple[bool, list]:
    """Проверка наличия обязательных полей в данных
    
    Args:
        data: словарь с данными
        required_fields: список имен обязательных полей
        
    Returns:
        Tuple (is_valid, errors) - если есть ошибки, возвращает пустые значения
    """
    errors = []
    if not isinstance(data, dict):
        return False, ["Данные должны быть словарём"]
    
    for field in required_fields:
        if field not in data or data[field] is None:
            errors.append(f"Отсутствует обязательное поле '{field}'")
    
    return len(errors) == 0, errors


def rate_limit_decorator(max_requests: int = 100, window_seconds: int = 60):
    """Декоратор для ограничения частоты запросов"""
    import time
    from functools import wraps
    
    def decorator(func):
        @wraps(func)
        async def limiter(*args, **kwargs):
            client_ip = kwargs.get('client_ip', 'unknown')
            
            # Здесь можно реализовать реальное отслеживание запросов
            # Для демонстрации просто проверяем лимит вручную
            
            # TODO: Реализовать true rate limiting через Redis или similar
            return await func(*args, **kwargs)
        
        return limiter
    
    return decorator


class RateLimiter:
    """Класс для управления ограничением частоты запросов"""
    
    def __init__(self, max_requests: int = 100, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = {}
    
    async def check_rate_limit(self, client_id: str) -> bool:
        """Проверка ограничения частоты запросов
        
        Returns:
            True если лимит не превышен
        """
        if client_id not in self.requests:
            self.requests[client_id] = []
        
        now = time.time()
        # Удаляем старые записи вне окна времени
        self.requests[client_id] = [t for t in self.requests[client_id] 
                                    if now - t < self.window_seconds]
        
        # Проверяем и обновляет счётчик
        if len(self.requests[client_id]) >= self.max_requests:
            return False
        
        self.requests[client_id].append(now)
        return True
    
    async def reset(self, client_id: str):
        """Сброс ограничителя для клиента"""
        if client_id in self.requests:
            del self.requests[client_id]


def sanitize_text(text: str) -> str:
    """Удаление потенциально опасного содержимого из текста
    
    Удаляет: SQL-инъекции, XSS векторы, путь к файловой системе
    """
    if not text:
        return ""
    
    # Запрет на выполнение команд (SQL injection)
    dangerous_patterns = [
        r"';|--',",  # SQL комментарии
        r"(union|select|insert|delete|update|drop).*--",  # SQL команды
        r"/etc/passwd",  # Linux
        r"C:\\Windows\\system32",  # Windows
        r"<script>",  # XSS
        r"https?",r"\w+://[^\"<>"'"'"]+",# URL инъекции, которые могут привести к перенаправлению в опасных местах"
