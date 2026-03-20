import pytest
import requests
import allure
from data import Urls
from helpers import UserGenerator

@pytest.fixture
def create_and_delete_user():
    with allure.step("Setup: Создание тестового пользователя"):
        # Генерируем данные
        payload = UserGenerator.generate_random_user()
        # Отправляем запрос на регистрацию
        response = requests.post(Urls.REGISTER, json=payload)
        
        access_token = None
        # Если юзер создался, вытаскиваем токен (он нужен для удаления)
        if response.status_code == 200:
            access_token = response.json().get("accessToken")
            
    # Передаем словарь с данными в сам тест
    yield {"payload": payload, "access_token": access_token, "response": response}
    
    # Teardown: Удаляем пользователя после завершения теста
    if access_token:
        with allure.step("Teardown: Удаление тестового пользователя"):
            requests.delete(Urls.USER, headers={"Authorization": access_token})

@pytest.fixture
def delete_created_user():
    # Создаем пустой список, куда тест положит токен, если юзер создастся
    token_container =[]
    yield token_container
    
    # Teardown: выполнится всегда, даже если тест упадет на ассертах
    if token_container and token_container[0]:
        with allure.step("Teardown: Гарантированное удаление пользователя"):
            requests.delete(Urls.USER, headers={"Authorization": token_container[0]})