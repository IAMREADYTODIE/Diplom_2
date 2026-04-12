import requests
import allure
from data import Urls, ErrorMsgs
from helpers import UserGenerator

class TestLoginUser:

    @allure.title("Успешный логин существующего пользователя")
    @allure.description("Проверяем, что зарегистрированный пользователь может войти в систему и получить токен")
    def test_login_existing_user_success(self, create_and_delete_user):
        with allure.step("Получаем email и пароль зарегистрированного пользователя из фикстуры"):
            payload = create_and_delete_user["payload"]
            login_data = {
                "email": payload["email"],
                "password": payload["password"]
            }

        with allure.step("Отправляем POST-запрос на авторизацию"):
            response = requests.post(Urls.LOGIN, json=login_data)

        with allure.step("Проверяем код ответа 200 и наличие токена авторизации"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert "accessToken" in response.json()

    @allure.title("Ошибка логина с неверными учетными данными")
    @allure.description("Проверяем, что при вводе несуществующего email/пароля возвращается 401 Unauthorized")
    def test_login_wrong_credentials_fails(self):
        with allure.step("Генерируем случайные (незарегистрированные) данные пользователя"):
            # Генерируем данные, но НЕ отправляем запрос на регистрацию
            payload = UserGenerator.generate_random_user()
            login_data = {
                "email": payload["email"],
                "password": payload["password"]
            }

        with allure.step("Отправляем POST-запрос на авторизацию с неверными данными"):
            response = requests.post(Urls.LOGIN, json=login_data)

        with allure.step("Проверяем код ответа 401 и сообщение об ошибке"):
            assert response.status_code == 401
            assert response.json()["success"] is False
            assert response.json()["message"] == ErrorMsgs.INCORRECT_CREDS