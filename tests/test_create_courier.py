import allure
import pytest
from data import CourierMessages
from api_methods.courier_methods import CourierMethods
from helpers import generate_random_courier_body


@allure.feature('Курьер')
@allure.story('Создание курьера')
class TestCreateCourier:

    @allure.title('Успешное создание курьера')
    @allure.description('Проверяем, что можно создать курьера со всеми обязательными полями')
    def test_create_courier_success(self):
        body = generate_random_courier_body()
        response = CourierMethods.create_courier(body)
        courier_id = None
        try:

            with allure.step('Проверить статус код 201 Created'):
                assert response.status_code == 201, f"Ожидался 201, получен {response.status_code}"
        
            with allure.step('Проверить тело ответа содержит ok: true'):
                assert response.json() == CourierMessages.CREATE_SUCCESS, f"Ожидалось {{'ok': True}}, получено {response.json()}"

            with allure.step('Получить id созданного курьера'):
                courier_id = CourierMethods.login_courier(body).json()['id']
                assert courier_id is not None
        finally:

            if courier_id is not None:
                with allure.step('Удалить созданного курьера'):
                    CourierMethods.delete_courier(courier_id)

    
    @allure.title('Проверка ошибки при создании курьера с существующим логином') 
    @allure.description('Тест проверяет, что при создании курьера с существующим логином и другим паролем, система выдает ошибку') 
    def test_cannot_create_courier_with_duplicate_login(self, courier): 
        body = courier[0]
        with allure.step('Поменять пароль в body'):
            body["password"] = "a7x2p"
        response_second = CourierMethods.create_courier(body)
        with allure.step( 'Проверить статус код 409 при создании курьера с существующим логином'):
            assert response_second.status_code == 409
        with allure.step('Проверить тело ответа "message": "Этот логин уже используется"'):
            assert response_second.json()['message'] == CourierMessages.DUPLICATE_LOGIN_ERROR

    @allure.title("Ошибка при создании двух одинаковых курьеров")
    @allure.description("Тест проверяет, что при попытке создать двух курьеров с одинаковыми данными, сервер возвращает ошибку 409")
    def test_duplicate_courier_creating_error(self, courier):
        body = courier[0]
        response_second = CourierMethods.create_courier(body)
        with allure.step( 'Проверить статус код 409 при создании двух одинаковых курьеров'):
            assert response_second.status_code == 409
        with allure.step('Проверить тело ответа "message": "Этот логин уже используется"'):
            assert response_second.json()['message'] == CourierMessages.DUPLICATE_LOGIN_ERROR

    @allure.title('Ошибка при создании курьера без логина или пароля')
    @allure.description("Тест проверяет, что при попытке создать курьеров без логина или пароля, сервер возвращает ошибку 400")
    @pytest.mark.parametrize('missing_field', [ 'login', 'password' ])
    def test_create_courier_without_required_fields_returns_error(self, missing_field):
        body = generate_random_courier_body()
        body.pop(missing_field)
        response = CourierMethods.create_courier(body)
        with allure.step('Проверить статус код 400 Bad Request'):
            assert response.status_code == 400, (f'Ожидался статус код 400, ' f'получен {response.status_code}')
        with allure.step('Проверить текст ошибки'):
            assert response.json()['message'] == CourierMessages.MISSING_FIELDS_ERROR, (f'Получено неверное сообщение: ' f'{response.json()}')

    
    

