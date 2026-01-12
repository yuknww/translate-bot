from config_data.config import logger
from database.create_models import User, History
from typing import Any


def add_history_to_db(user_id: int, request: str, response: str) -> None:
    """
    Функция для добавления действий пользователя в таблицу History
    :param user_id: Telegram ID пользователя
    :param request: Действие "запрос" пользователя. Например: "Смена языка в /settings"
    :param response: Ответ от бота. Например: "Язык изменён на ..."
    """
    try:
        user = User.get(User.user_id == user_id)
        History.create(user_id=user, request=request, response=response)
        logger.info(
            f"Добавлено в историю: user_id: {user_id}. Действие: {request} Ответ: {response}"
        )
    except Exception as e:
        logger.exception(f"User: {user_id} Ошибка при записи истории: {e}")


def get_history_from_db(user_id: int, page: int = 1, per_page: int = 5) -> Any:
    """
    Функция для получения истории пользователя. Получает данные из полей и формирует список словарей для отправки
    в callback обработчик.
    :param user_id: Telegram ID пользователя, чья история формируется.
    :param page: Номер начальной страницы для пагинации.
    :param per_page: Определяет сколько записей будет на одной странице.
    :return: Список словарей с историей пользователя и количество записей.
    """
    user = User.get(User.user_id == user_id)
    try:
        history = (
            History.select()
            .where(History.user_id == user)
            .order_by(History.date.desc())
        )
        total = history.count()
        offset = (page - 1) * per_page
        entries = history.offset(offset).limit(per_page)

        all_entries = [
            {
                "id": entry.id,
                "date": entry.date.strftime("%Y-%m-%d"),
                "request": entry.request,
                "response": entry.response,
            }
            for entry in entries
        ]

        logger.info(f"Отправлена история пользователю user: {user_id}")
        return all_entries, total
    except Exception as e:
        logger.exception(
            f"User: {user_id}. Ошибка при получение истории из базы данных: {e}"
        )
        return [None]
