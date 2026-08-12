import allure
from api_methods.order_methods import OrderMethods



class TestOrderList:
    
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