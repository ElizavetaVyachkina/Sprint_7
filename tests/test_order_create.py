from api_methods.order_methods import OrderMethods
from helpers import create_order_body
import pytest
import allure


class TestOrders:

    @allure.title('Создание заказа с разными цветами')
    @allure.description('Тест проверяет возможность создания заказа с разными вариантами цветов самоката')
    @pytest.mark.parametrize(
        'color',
        [
            ["BLACK"],
            ["GREY"],
            ["BLACK", "GREY"],
            None
        ]
    )
    def test_create_order_with_different_colors(self, color):
        with allure.step('Сформировать тело запроса для создания заказа'):
            body = create_order_body(color)
        with allure.step('Отправить POST запрос на создание заказа'):
            response = OrderMethods.create_order(body)
        with allure.step('Проверить статус код 201'):
            assert response.status_code == 201
        with allure.step('Проверить наличие track в ответе'):
            assert 'track' in response.json()
        with allure.step('Проверить, что track является числом'):
            assert isinstance(response.json()['track'], int)


    @allure.title('Получение списка заказов')
    @allure.description('Тест проверяет, что ручка возвращает список заказов')
    def test_get_orders_list_returns_orders_list(self):

        with allure.step('Отправить GET запрос на получение списка заказов'):
            response = OrderMethods.get_orders_list()

        with allure.step('Проверить статус код 200'):
            assert response.status_code == 200

        with allure.step('Сохранить тело ответа'):
            response_body = response.json()

        with allure.step('Проверить наличие ключа orders'):
            assert 'orders' in response_body

        with allure.step('Проверить, что orders является списком'):
            assert isinstance(response_body['orders'], list)