import allure
import pytest

from api_methods.courier_methods import CourierMethods
from data import CourierMessages
from helpers import generate_random_courier_body


class TestDeleteCourier:
    @allure.title('Успешное удаление курьера')
    @allure.description('Тест проверяет, что можно удалить курьера')
    def test_delete_courier_success(self):
        body = generate_random_courier_body() 
        create_response = CourierMethods.create_courier(body) 
        assert create_response.status_code == 201 
        login_response = CourierMethods.login_courier(body) 
        courier_id = login_response.json()['id'] 
        delete_response = CourierMethods.delete_courier(courier_id) 
        assert delete_response.status_code == 200 
        assert delete_response.json() == {"ok": True}

    @allure.title('Удаление курьера с несуществующим id') 
    def test_delete_courier_with_nonexistent_id_returns_error(self): 
        nonexistent_id = 999999 
        delete_response = CourierMethods.delete_courier(nonexistent_id) 
        assert delete_response.status_code == 404 
        assert delete_response.json()["message"] == (CourierMessages.DELETE_NOT_FOUND_ERROR)

    