import requests 
import allure
import json
from url import URL

class OrderMethods:
    
    @staticmethod
    @allure.step('Создание заказа')
    def create_order(body):

        headers = {
            "Content-Type": "application/json"
        }

        return requests.post(
            URL.CREATING_ORDER,
            data=json.dumps(body),
            headers=headers
        )
    
    @staticmethod
    @allure.step('Получение списка заказов')
    def get_orders_list():
        return requests.get(URL.GETTING_A_LIST_OF_ORDERS)