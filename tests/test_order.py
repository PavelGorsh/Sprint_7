import allure
import pytest
import data


class TestOrder:

    @allure.title('Проверка создания заказа с правильными данными')
    @pytest.mark.parametrize('color', data.colors)
    def test_create_order_true(self, order, color):
        response_order_data, response_status_code = order.create_order(color)

        assert (not isinstance(response_order_data, str) and 201 == response_status_code and response_order_data.get('track')), (
                f'status_code: {response_status_code}, message: {response_order_data}')
        
    @allure.title('Проверка получения списка заказов целиком')
    def test_get_orders_true(self, order):
        _, _ = order.create_order()
        response_orders_data, response_status_code = order.get_orders()

        assert (not isinstance(response_orders_data, str) and 200 == response_status_code  and 1 < len(response_orders_data.get('orders'))), (
                f'status_code: {response_status_code}, message: {response_orders_data}')
        
    @allure.title('Проверка получения списка заказов конкретного курьера')
    def test_get_orders_by_courier_true(self, order, courier):
        _, _ = courier[0].create_courier(courier[1][0], courier[1][1], courier[1][2])
        id, _ = courier[0].login_courier(courier[1][0], courier[1][1])

        response_order_data, _ = order.create_order()

        order.accept_created_order_to_courier_by_id(response_order_data.get('track'), id.get('id'))

        response_courier_orders_data, response_status_code = order.get_orders_by_courier_id(id.get('id'))

        assert (not isinstance(response_courier_orders_data, str) and 200 == response_status_code  and 1 <= len(response_courier_orders_data.get('orders'))), (
                f'status_code: {response_status_code}, message: {response_courier_orders_data}')