class URL:
    BASE_URL = "https://qa-scooter.praktikum-services.ru"
    CREATING_COURIER = f"{BASE_URL}/api/v1/courier"
    DELETE_COURIER = f"{BASE_URL}/api/v1/courier/{{courier_id}}"
    COURIERS_LOGIN = f"{BASE_URL}/api/v1/courier/login"
    CREATING_ORDER = f"{BASE_URL}/api/v1/orders"
    GETTING_A_LIST_OF_ORDERS = f"{BASE_URL}/api/v1/orders"
