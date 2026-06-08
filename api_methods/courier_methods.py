import requests 
import allure
from url import URL

class CourierMethods:
    
    @staticmethod
    @allure.step('Создать курьера')
    def create_courier(body): 
        return requests.post(URL.CREATING_COURIER, data=body)
    
    @staticmethod 
    def login_courier(body): 
        return requests.post(URL.COURIERS_LOGIN, data=body)

    @staticmethod 
    def delete_courier(courier_id): 
        url = URL.DELETE_COURIER.format(courier_id=courier_id)
        return requests.delete(url=url)
    