import pytest
import requests
import allure
from data import Urls, ErrorMsgs
from helpers import UserGenerator

class TestCreateUser:

    @allure.title("Успешное создание уникального пользователя")
    @allure.description("Проверяем, что API возвращает 200 OK и success: True при валидных данных")
    def test_create_unique_user_success(self, delete_created_user):
        with allure.step("Генерируем данные пользователя"):
            payload = UserGenerator.generate_random_user()
        
        with allure.step("Отправляем POST-запрос на регистрацию"):
            response = requests.post(Urls.REGISTER, json=payload)
            
            # Сразу прячем токен в фикстуру, чтобы она удалила юзера в конце
            if response.status_code == 200:
                delete_created_user.append(response.json().get("accessToken"))
        
        with allure.step("Проверяем код ответа и тело"):
            assert response.status_code == 200
            assert response.json()["success"] is True

    @allure.title("Ошибка при создании уже зарегистрированного пользователя")
    @allure.description("Проверяем, что API возвращает 403 Forbidden при дубликате")
    def test_create_existing_user_fails(self, create_and_delete_user):
        with allure.step("Берем данные уже созданного пользователя из фикстуры"):
            # Фикстура уже создала юзера в БД, берем его payload
            payload = create_and_delete_user["payload"]
        
        with allure.step("Отправляем повторный POST-запрос на регистрацию с теми же данными"):
            response = requests.post(Urls.REGISTER, json=payload)
        
        with allure.step("Проверяем код ответа и сообщение об ошибке"):
            assert response.status_code == 403
            assert response.json()["message"] == ErrorMsgs.USER_EXISTS

    @allure.title("Ошибка при создании пользователя без обязательного поля")
    @allure.description("Проверяем, что API возвращает 403 Forbidden, если не передать email, password или name")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field_fails(self, missing_field):
        with allure.step(f"Генерируем данные и удаляем обязательное поле: {missing_field}"):
            payload = UserGenerator.generate_random_user()
            payload.pop(missing_field)
        
        with allure.step("Отправляем POST-запрос на регистрацию"):
            response = requests.post(Urls.REGISTER, json=payload)
        
        with allure.step("Проверяем код ответа и сообщение об ошибке"):
            assert response.status_code == 403
            assert response.json()["message"] == ErrorMsgs.MISSING_FIELDS