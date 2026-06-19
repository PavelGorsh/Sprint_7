import allure


class TestLoginCourier:

    @allure.title('Проверка логина курьера с правильными данными')
    def test_login_courier_true(self, courier):
        _, _ = courier[0].create_courier(courier[1][0], courier[1][1], courier[1][2])
        response_courier_data, response_status_code = courier[0].login_courier(courier[1][0], courier[1][1])

        assert (not isinstance(response_courier_data, str) and 200 == response_status_code and response_courier_data.get('id')), (
                f'status_code: {response_status_code}, message: {response_courier_data}')

    @allure.title('Проверка логина курьера без заполнения обязательного поля «логин»')
    def test_login_courier_without_login_false(self, courier):
        _, _ = courier[0].create_courier(courier[1][0], courier[1][1], courier[1][2])
        response_courier_data, response_status_code = courier[0].login_courier(None, courier[1][1])

        assert (not isinstance(response_courier_data, str) and 400 == response_status_code and "Недостаточно данных для входа" == response_courier_data.get('message')), (
                f'status_code: {response_status_code}, message: {response_courier_data}')

    @allure.title('Проверка логина курьера без заполнения обязательного поля «пароль»')
    def test_login_courier_without_password_false(self, courier):
        _, _ = courier[0].create_courier(courier[1][0], courier[1][1], courier[1][2])
        _, response_status_code = courier[0].login_courier(courier[1][0], None)

        assert (504 == response_status_code), (
                f'status_code: {response_status_code}')

    @allure.title('Проверка логина курьера с несуществующей парой логин-пароль')
    def test_login_courier_with_unexisting_user_false(self, courier):
        response_courier_data, response_status_code = courier[0].login_courier(courier[1][0], courier[1][1])

        assert (not isinstance(response_courier_data, str) and 404 == response_status_code and "Учетная запись не найдена" == response_courier_data.get('message')), (
                f'status_code: {response_status_code}, message: {response_courier_data}')

    @allure.title('Проверка логина курьера с ошибкой в поле «логин»')
    def test_login_courier_with_uncorrect_login_false(self, courier):
        _, _ = courier[0].create_courier(courier[1][0], courier[1][1], courier[1][2])
        response_courier_data, response_status_code = courier[0].login_courier(f'{courier[1][0]}mistake', courier[1][1])

        assert (not isinstance(response_courier_data, str) and 404 == response_status_code and "Учетная запись не найдена" == response_courier_data.get('message')), (
                f'status_code: {response_status_code}, message: {response_courier_data}')

    @allure.title('Проверка логина курьера с ошибкой в поле «пароль»')
    def test_login_courier_with_uncorrect_password_false(self, courier):
        _, _ = courier[0].create_courier(courier[1][0], courier[1][1], courier[1][2])
        response_courier_data, response_status_code = courier[0].login_courier(courier[1][0], f'{courier[1][1]}mistake')

        assert (not isinstance(response_courier_data, str) and 404 == response_status_code and "Учетная запись не найдена" == response_courier_data.get('message')), (
                f'status_code: {response_status_code}, message: {response_courier_data}')
