import allure


class TestCreateCourier:

    @allure.title('Проверка создания курьера с правильными данными')
    def test_create_courier_true(self, courier):
        response_courier_data, response_status_code = courier[0].create_courier(courier[1][0], courier[1][1], courier[1][2])

        assert (not isinstance(response_courier_data, str) and 201 == response_status_code and response_courier_data.get('ok')), (
                f'status_code: {response_status_code}, message: {response_courier_data}')

    @allure.title('Проверка создания курьера с правильными данными, но без имени')
    def test_create_courier_without_first_name_true(self, courier):
        response_courier_data, response_status_code = courier[0].create_courier(courier[1][0], courier[1][1], None)

        assert (not isinstance(response_courier_data, str) and 201 == response_status_code and response_courier_data.get('ok')), (
                f'status_code: {response_status_code}, message: {response_courier_data}')

    @allure.title('Проверка создания двух одинаковых курьеров')
    def test_create_two_equal_couriers_false(self, courier):
        _, _ = courier[0].create_courier(courier[1][0], courier[1][1], courier[1][2])
        response_courier_data, response_status_code = courier[0].create_courier(courier[1][0], courier[1][1], courier[1][2])   

        assert (not isinstance(response_courier_data, str) and 409 == response_status_code and "Этот логин уже используется. Попробуйте другой." == response_courier_data.get('message')), (
                f'status_code: {response_status_code}, message: {response_courier_data}')

    @allure.title('Проверка создания курьера без заполнения обязательного поля «логин»')
    def test_create_courier_without_login_false(self, courier):
        response_courier_data, response_status_code = courier[0].create_courier(None, courier[1][1], courier[1][2])

        assert (not isinstance(response_courier_data, str) and 400 == response_status_code and "Недостаточно данных для создания учетной записи" == response_courier_data.get('message')), (
                f'status_code: {response_status_code}, message: {response_courier_data}')
        

    @allure.title('Проверка создания курьера без заполнения обязательного поля «пароль»')
    def test_create_courier_without_password_false(self, courier):
        response_courier_data, response_status_code = courier[0].create_courier(courier[1][0], None, courier[1][2])

        assert (not isinstance(response_courier_data, str) and 400 == response_status_code and "Недостаточно данных для создания учетной записи" == response_courier_data.get('message')), (
                f'status_code: {response_status_code}, message: {response_courier_data}')
