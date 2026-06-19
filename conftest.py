import pytest
from methods.courier_methods import CourierMethods
from methods.order_methods import OrderMethods


@pytest.fixture()
def courier():
    courier_methods = CourierMethods()
    courier_data = courier_methods.generate_new_courier_data()
    yield courier_methods, courier_data
    id, _ = courier_methods.login_courier(courier_data[0], courier_data[1])
    courier_methods.delete_courier(id.get('id'))

@pytest.fixture()
def order():
    order_methods = OrderMethods()
    return order_methods
