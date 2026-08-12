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
            []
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

