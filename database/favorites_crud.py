from config_data.config import logger
from database.create_models import User, Favorites


def add_favorites_to_db(user_id: int, source_text: str, text: str) -> bool:
    """
    Функция добавляет перевод слова в избранные пользователя.
    :param user_id: Telegram ID пользователя
    :param source_text: Исходный текст.
    :param text: Переведённый текст.
    :return: True - при успешном добавлении, False - если возникла ошибка
    """
    try:
        user = User.get(user_id=user_id)
        cur_favorites = get_favorites_from_db(user_id)

        if {source_text: text} in cur_favorites:
            logger.info(f"Ошибка! User: {user_id}. Перевод уже добавлен в избранное")
            return False

        else:
            Favorites.create(
                user_id=user, source_text=source_text, translated_text=text
            )
            logger.info(
                f"User: {user_id} добавил перевод в избранное. {source_text}: {text}"
            )
            return True

    except Exception as e:
        logger.exception(
            f"User: {user_id}. Не удалось добавить в избранное, ошибка: {e}"
        )
        return False


def get_favorites_from_db(user_id: int) -> list:
    """
    Функция получает избранные переводы пользователя из таблицы
    :param user_id: Telegram ID пользователя
    :return: Возвращает список со словарями избранных переводов в формате {исходный текст: перевод}
    """
    user = User.get(user_id=user_id)
    try:
        favorites = (
            Favorites.select()
            .where(Favorites.user_id == user)
            .order_by(Favorites.created_at.desc())
        )
        return [{fav.source_text: fav.translated_text} for fav in favorites]

    except Exception as e:
        logger.exception(
            f"User: {user_id}. Ошибка при получение избранных из базы данных: {e}"
        )
        return [None]
