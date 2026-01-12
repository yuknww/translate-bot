from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def settings_keyboard() -> InlineKeyboardMarkup:
    """
    Функция создаёт клавиатуру с выбором языка.
    :return: Клавиатуру с названиями языков.
    """
    buttons_data = [
        {"text": "Азербайджанский", "callback_data": "az"},
        {"text": "Английский", "callback_data": "en"},
        {"text": "Арабский", "callback_data": "ar"},
        {"text": "Армянский", "callback_data": "hy"},
        {"text": "Вьетнамский", "callback_data": "vi"},
        {"text": "Греческий", "callback_data": "el"},
        {"text": "Испанский", "callback_data": "es"},
        {"text": "Итальянский", "callback_data": "it"},
        {"text": "Казахский", "callback_data": "kk"},
        {"text": "Киргизский", "callback_data": "ky"},
        {"text": "Китайский", "callback_data": "zh"},
        {"text": "Корейский", "callback_data": "ko"},
        {"text": "Немецкий", "callback_data": "de"},
        {"text": "Персидский", "callback_data": "fa"},
        {"text": "Польский", "callback_data": "pl"},
        {"text": "Португальский", "callback_data": "pt"},
        {"text": "Таджикский", "callback_data": "tg"},
        {"text": "Турецкий", "callback_data": "tr"},
        {"text": "Украинский", "callback_data": "uk"},
        {"text": "Узбекский", "callback_data": "uz"},
        {"text": "Французский", "callback_data": "fr"},
        {"text": "Японский", "callback_data": "ja"},
    ]

    keyboard = InlineKeyboardMarkup()
    for i in range(0, len(buttons_data), 2):
        row_buttons = buttons_data[i : i + 2]
        keyboard.row(
            *[
                InlineKeyboardButton(btn["text"], callback_data=btn["callback_data"])
                for btn in row_buttons
            ]
        )
    return keyboard
