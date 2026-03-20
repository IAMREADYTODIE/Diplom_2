class Urls:
    # Базовый URL
    BASE_URL = "https://stellarburgers.education-services.ru"
    
    # Эндпоинты
    REGISTER = f"{BASE_URL}/api/auth/register"
    LOGIN = f"{BASE_URL}/api/auth/login"
    USER = f"{BASE_URL}/api/auth/user"
    ORDERS = f"{BASE_URL}/api/orders"
    INGREDIENTS = f"{BASE_URL}/api/ingredients"

class ErrorMsgs:
    # Тексты ошибок из документации API
    USER_EXISTS = "User already exists"
    MISSING_FIELDS = "Email, password and name are required fields"
    INCORRECT_CREDS = "email or password are incorrect"
    MISSING_INGREDIENTS = "Ingredient ids must be provided"
    UNAUTHORIZED = "You should be authorised"