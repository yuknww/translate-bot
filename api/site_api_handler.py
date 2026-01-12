import requests
from config_data import config
from config_data.config import logger
from database.user_crud import get_user_field


def get_language(user_id: int) -> str:
    """
    Функция находит пользователя по user_id и возвращает поле language (выбранный язык для перевода)
    :param user_id: Telegram id пользователя

    :return: Код языка для перевода
    """
    cur_lang = get_user_field("language", user_id)
    return cur_lang


def detect_language(text: str) -> str:
    """
    Функция определяет язык текста через API.
    :param text: Исходный текст.
    :return: Код страны, например "en".
    """
    url = f"https://{config.RAPID_HOST_API}/api/v1/translator/detect-language"

    payload = {"text": text}
    headers = {
        "x-rapidapi-key": config.RAPID_API_KEY,
        "x-rapidapi-host": config.RAPID_HOST_API,
        "Content-Type": "application/json",
    }
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=5)
        response.raise_for_status()
        data = response.json()
        return data["source_lang_code"]
    except (requests.RequestException, ValueError) as e:
        logger.exception(f"Ошибка определения языка: {e}")
        return "Возникла ошибка, попробуйте позже"


def translate(text: str, user_id: int) -> str:
    """
    Функция переводит текст через API, на выбранный пользователем язык.
    :param text: Текст который нужно перевести.
    :param user_id: Telegram id пользователя

    :return: Сам переведённый текст.
    """
    source_lang = detect_language(text)

    url = f"https://{config.RAPID_HOST_API}/api/v1/translator/text"
    headers = {
        "x-rapidapi-key": config.RAPID_API_KEY,
        "x-rapidapi-host": config.RAPID_HOST_API,
        "Content-Type": "application/json",
    }
    to_lang = get_language(user_id) if source_lang == "ru" else "ru"
    payload = {"from": source_lang, "to": to_lang, "text": text}

    try:
        response = requests.post(url, json=payload, headers=headers, timeout=5)
        response.raise_for_status()
        data = response.json()

        if "trans" not in data:
            raise KeyError("Ошибка при переводе")

        return data["trans"]

    except Exception as e:
        logger.exception(f"Ошибка перевода текста для user_id={user_id}: {e}")
        return "Ошибка перевода. Попробуйте позже."
