
class CourierMessages:
    
    # Успешные сообщения
    CREATE_SUCCESS = {"ok": True}
    
    # Ошибки создания
    DUPLICATE_LOGIN_ERROR = "Этот логин уже используется. Попробуйте другой."
    MISSING_FIELDS_ERROR = "Недостаточно данных для создания учетной записи"

    # Ошибки логина
    LOGIN_NOT_FOUND_ERROR = "Учетная запись не найдена"
    LOGIN_MISSING_FIELDS_ERROR = "Недостаточно данных для входа"

    DELETE_MISSING_ID_ERROR = "Недостаточно данных для удаления курьера" 
    DELETE_NOT_FOUND_ERROR = "Курьера с таким id нет."