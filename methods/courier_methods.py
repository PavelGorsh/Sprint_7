import allure
import requests
import urls
import json
import random
import string


class CourierMethods:

    # Запрос - Создание курьера
    def send_request_create(self, payload):
        return requests.post(f'{urls.BASE_URL}{urls.CREATE_COURIER_URL}', data=payload)
    
    # Запрос - Логин курьера в системе
    def send_request_login(self, payload):
        return requests.post(f'{urls.BASE_URL}{urls.LOGIN_COURIER_URL}', data=payload)

    @allure.step("Создать курьера")
    def create_courier(self, login = None, password = None, firstName = None):
        # собираем тело запроса
        payload = {
            "login": login,
            "password": password,
            "firstName": firstName
        }

        # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
        response = self.send_request_create(payload)

        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code

    @allure.step("Залогинить курьера")
    def login_courier(self, login = None, password = None):

        # собираем тело запроса
        payload_login = {
            "login": login,
            "password": password
        }

        # отправляем запрос на логин курьера и сохраняем ответ в переменную response
        response = self.send_request_login(payload_login)

        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code
        
    def delete_courier(self, id = None):

        # собираем тело запроса
        payload_delete = {
            "id": id
        }

        # отправляем запрос на удаление курьера
        requests.post(f'{urls.BASE_URL}{urls.DELETE_COURIER_URL}{id}', data=payload_delete)


    # метод для создания данных регистрации нового курьера возвращает список из логина, пароля и имени
    @staticmethod
    def generate_new_courier_data():
        # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

        # создаём список, чтобы метод мог его вернуть
        login_pass = []

        # генерируем логин, пароль и имя курьера
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)

        # добавляем в список логин, пароль и имя курьера
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

        # возвращаем список
        return login_pass
