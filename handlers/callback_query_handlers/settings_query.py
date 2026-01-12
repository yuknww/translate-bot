from telebot.types import CallbackQuery
from database.user_crud import get_user_field, set_user_field
from database.history_crud import add_history_to_db
from config_data.config import logger
from loader import bot

lang_codes = {
    "az": "Азербайджанский",
    "en": "Английский",
    "ar": "Арабский",
    "hy": "Армянский",
    "vi": "Вьетнамский",
    "el": "Греческий",
    "es": "Испанский",
    "it": "Итальянский",
    "kk": "Казахский",
    "ky": "Киргизский",
    "zh": "Китайский",
    "ko": "Корейский",
    "de": "Немецкий",
    "fa": "Персидский",
    "pl": "Польский",
    "pt": "Португальский",
    "tg": "Таджикский",
    "tr": "Турецкий",
    "uk": "Украинский",
    "uz": "Узбекский",
    "fr": "Французский",
    "ja": "Японский",
}


@bot.callback_query_handler(func=lambda callback: callback.data in lang_codes.keys())
def set_language_callback(callback: CallbackQuery) -> None:
    """
    Функция меняет стандартный язык для перевода пользователю.
    :param callback: Объект callback.
    """
    user_id = callback.from_user.id
    cur_lang = get_user_field("language", user_id)
    new_lang = callback.data

    if cur_lang == new_lang:
        bot.send_message(callback.message.chat.id, f"Этот язык уже выбран")
    else:
        add_history_to_db(
            user_id, "Сменить язык", f"Язык перевода изменён на {lang_codes[new_lang]}"
        )
        logger.info(
            f"User: {user_id} сменил язык. {lang_codes[cur_lang]} на {lang_codes[new_lang]}"
        )
        set_user_field("language", new_lang, user_id)
        bot.send_message(
            callback.message.chat.id,
            f"Вы успешно сменили язык на {lang_codes[new_lang]}",
        )
