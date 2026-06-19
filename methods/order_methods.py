import allure
import requests
import urls
import json


class OrderMethods:

    # Запрос - Создание заказа
    def send_request_create_order(self, payload):
        return requests.post(f'{urls.BASE_URL}{urls.CREATE_ORDER_URL}', data=payload)
    
    # Запрос - Получение списка всех заказов
    def send_request_get_orders(self):
        return requests.get(f'{urls.BASE_URL}{urls.CREATE_ORDER_URL}')
    
    # Запрос - Получить заказ по его номеру
    def send_request_get_order_by_track(self, track):
        return requests.get(f'{urls.BASE_URL}{urls.GET_ORDER_BY_TRACK_URL}?t={track}')
    
    # Запрос - Принять заказ
    def send_request_accept_order(self, track_id, courier_id):
        requests.put(f'{urls.BASE_URL}{urls.ACCEPT_ORDER}{track_id}?courierId={courier_id}')
    
    # Запрос - Получение списка всех активных и завершенных заказов курьера
    def send_request_get_orders_by_courier_id(self, id):
        return requests.get(f'{urls.BASE_URL}{urls.CREATE_ORDER_URL}?courierId={id}')

    @allure.step("Создать заказ")
    def create_order(self, color = "GREY"):

        # собираем тело запроса
        payload = {
            "firstName": "Naruto",
            "lastName": "Uchiha",
            "address": "Konoha, 142 apt.",
            "metroStation": 4,
            "phone": "+7 800 355 35 35",
            "rentTime": 5,
            "deliveryDate": "2020-06-06",
            "comment": "Saske, come back to Konoha",
            "color": [color]
        }

        # отправляем запрос на создание заказа и сохраняем ответ в переменную response
        response = self.send_request_create_order(json.dumps(payload))

        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code
        
    @allure.step("Получить все заказы")
    def get_orders(self):

        # отправляем запрос на получение заказов и сохраняем ответ в переменную response
        response = self.send_request_get_orders()

        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code
        
    @allure.step("Принять заказ по id заказа имеющимся курьером по id курьера")
    def accept_created_order_to_courier_by_id(self, track, id):

        # отправляем запрос на получение заказов и сохраняем ответ в переменную response
        response = self.send_request_get_order_by_track(track)

        order_id = response.json().get('order').get('id')

        self.send_request_accept_order(order_id, id)
        
    @allure.step("Получить все заказы конкретного курьера по id")
    def get_orders_by_courier_id(self, id):

        # отправляем запрос на получение заказов курьера и сохраняем ответ в переменную response
        response = self.send_request_get_orders_by_courier_id(id)

        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code
