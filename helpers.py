from faker import Faker
from datetime import date, timedelta

fake = Faker()

def generate_random_courier_body():
    return {
        "login": fake.user_name(),
        "password": fake.password(length=10, upper_case=False, lower_case=True),
        "firstName": fake.first_name()
    }

def create_order_body(color=None):

    body = {
        "firstName": fake.first_name(),
        "lastName": fake.last_name(),
        "address": fake.address(),
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": (date.today() + timedelta(days=2)).isoformat(),
        "comment": "Тестовый заказ"
    }

    if color:
        body["color"] = color

    return body