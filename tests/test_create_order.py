import requests
import allure
from data import Urls, ErrorMsgs

class TestCreateOrder:

    @allure.step("Вспомогательный шаг: Получение валидного хеша ингредиента из API")
    def get_valid_ingredient(self):
        response = requests.get(Urls.INGREDIENTS)
        # Берем _id первого ингредиента из списка
        return response.json()["data"][0]["_id"]

    @allure.title("Создание заказа с авторизацией и валидными ингредиентами")
    @allure.description("Проверяем, что авторизованный пользователь может создать заказ (200 OK)")
    def test_create_order_with_auth_and_ingredients_success(self, create_and_delete_user):
        with allure.step("Получаем токен авторизации и валидный ингредиент"):
            token = create_and_delete_user["access_token"]
            ingredient = self.get_valid_ingredient()
            
        with allure.step("Отправляем POST-запрос на создание заказа с токеном"):
            response = requests.post(
                Urls.ORDERS, 
                headers={"Authorization": token},
                json={"ingredients": [ingredient]}
            )
            
        with allure.step("Проверяем успешный код ответа и наличие номера заказа"):
            assert response.status_code == 200
            assert response.json()["success"] is True
            assert "order" in response.json()

    @allure.title("Создание заказа без авторизации с валидными ингредиентами")
    @allure.description("Проверяем, что неавторизованный пользователь тоже может создать заказ (200 OK)")
    def test_create_order_without_auth_with_ingredients_success(self):
        with allure.step("Получаем валидный ингредиент"):
            ingredient = self.get_valid_ingredient()
            
        with allure.step("Отправляем POST-запрос на создание заказа БЕЗ токена"):
            response = requests.post(
                Urls.ORDERS, 
                json={"ingredients": [ingredient]}
            )
            
        with allure.step("Проверяем успешный код ответа"):
            assert response.status_code == 200
            assert response.json()["success"] is True

    @allure.title("Ошибка при создании заказа без ингредиентов")
    @allure.description("Проверяем, что при пустом списке ингредиентов возвращается 400 Bad Request")
    def test_create_order_without_ingredients_fails(self, create_and_delete_user):
        with allure.step("Получаем токен авторизации"):
            token = create_and_delete_user["access_token"]
            
        with allure.step("Отправляем POST-запрос с пустым списком ингредиентов"):
            response = requests.post(
                Urls.ORDERS, 
                headers={"Authorization": token},
                json={"ingredients":[]}
            )
            
        with allure.step("Проверяем код 400 и сообщение об ошибке"):
            assert response.status_code == 400
            assert response.json()["message"] == ErrorMsgs.MISSING_INGREDIENTS

    @allure.title("Ошибка при создании заказа с неверным хешем ингредиента")
    @allure.description("Проверяем, что при передаче невалидного хеша возвращается 500 Internal Server Error")
    def test_create_order_with_invalid_hash_fails(self, create_and_delete_user):
        with allure.step("Получаем токен авторизации"):
            token = create_and_delete_user["access_token"]
            
        with allure.step("Отправляем POST-запрос с выдуманным хешем"):
            response = requests.post(
                Urls.ORDERS, 
                headers={"Authorization": token},
                json={"ingredients": ["invalid_hash_12345_qwerty"]}
            )
            
        with allure.step("Проверяем код 500"):
            assert response.status_code == 500