from typing import Any
from database.create_models import User
from config_data.config import logger


def get_user_field(field_name: str, user_id: int) -> Any:
    """
    Функция получает значения указанного поля из таблицы User.
    :param field_name: Название поля данные которого нужно получить.
    :param user_id: Telegram ID пользователя чьи данные нужно найти.
    :return: Значение поля
    """
    try:
        user = User.get(User.user_id == user_id)
        return getattr(user, field_name)
    except Exception as e:
        logger.exception(f"User: {user_id}. Ошибка при получении данные: {e}")
        return None


def set_user_field(field_name: str, new_value: Any, user_id: int) -> bool:
    """
    Функция для установки значения указанному полю в таблице Users.
    :param field_name: Название поля, в котором нужно установить значение.
    :param new_value: Новое значение
    :param user_id: Telegram ID пользователя, данные которого будут меняться
    :return: True - если успешно обновилось, False - неуспешно
    """
    try:
        if not hasattr(User, field_name):
            print(f"Ошибка: поле {field_name} не существует")
            return False

        query = User.update(**{field_name: new_value}).where(User.user_id == user_id)
        rows_update = query.execute()

        return rows_update > 0

    except Exception as e:
        logger.exception(f"User: {user_id}. Ошибка при обновлении данных: {e}")
        return False


def counter(user_id: int) -> None:
    """
    Функция счетчик для показа количества переводов пользователя
    :param user_id: Telegram ID пользователя
    """
    user = User.get(User.user_id == user_id)
    user.counter += 1
    user.save()
