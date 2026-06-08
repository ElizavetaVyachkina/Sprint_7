import pytest 
import allure 
from api_methods.courier_methods import CourierMethods 
from data import CourierMessages


@allure.suite('Логин курьера') 
class TestLoginCourier:
    @allure.title('Курьер может авторизоваться') 
    @allure.description('Тест проверяет успешную авторизацию существующего курьера' ) 
    def test_courier_can_login(self, courier):
        body, _, _ = courier
        response = CourierMethods.login_courier(body)
        with allure.step('Проверить статус код 200'):
            assert response.status_code == 200, ( f'Ожидался статус код 200, ' f'получен {response.status_code}' )
        with allure.step('Проверить наличие id в ответе'): 
            assert 'id' in response.json(), ( f'В ответе отсутствует id: ' f'{response.json()}')


    @allure.title('Успешный логин возвращает id') 
    @allure.description('Тест проверяет, что успешная авторизация возвращает id курьера')
    def test_success_login_returns_id(self, courier):
        body, _, _ = courier
        response = CourierMethods.login_courier(body)
        with allure.step('Проверить наличие id'): 
            assert response.json()['id'] is not None


    @allure.title('Ошибка авторизации с неверным логином или паролем') 
    @allure.description('Тест проверяет появление ошибки при вводе неверных учетных данных пароля или логина') 
    @pytest.mark.parametrize('field,new_value', [('login', 'wronglogin'), ('password', 'wrongpassword')]) 
    def test_login_with_invalid_credentials_returns_error(self, courier, field, new_value): 
        original_body, _, _ = courier
        test_body = original_body.copy()
        test_body[field] = new_value
        response = (CourierMethods.login_courier(test_body)) 
        with allure.step('Проверить статус код 404'): 
            assert response.status_code == 404 
        with allure.step('Проверить сообщение ошибки'): 
            assert response.json()['message'] == CourierMessages.LOGIN_NOT_FOUND_ERROR


    @allure.title('Ошибка авторизации с пустыми значениями логина или пароля') 
    @allure.description('Тест проверяет появление ошибки при вводе пустой строки в учетных данных пароля или логина') 
    @pytest.mark.parametrize('field,new_value', [('login', ''), ('password', '')])
    def test_login_with_empty_credentials_returns_error( self, courier, field, new_value ): 
        original_body, _, _ = courier
        test_body = original_body.copy()
        test_body[field] = new_value
        response = (CourierMethods.login_courier(test_body)) 
        with allure.step('Проверить статус код 400'): 
            assert response.status_code == 400 
        with allure.step('Проверить сообщение ошибки'): 
            assert response.json()['message'] == CourierMessages.LOGIN_MISSING_FIELDS_ERROR

    @allure.title('Ошибка авторизации под несуществующим пользователем') 
    @allure.description('Тест проверяет ошибку авторизации несуществующего курьера') 
    def test_login_nonexistent_courier_returns_error(self): 
        body = {"login": "nonexistent", "password": "nonexistent"} 
        response = (CourierMethods.login_courier(body)) 
        with allure.step('Проверить статус код 404'): 
            assert response.status_code == 404 
        with allure.step('Проверить сообщение ошибки'): 
            assert response.json()['message'] == CourierMessages.LOGIN_NOT_FOUND_ERROR

            
    
    