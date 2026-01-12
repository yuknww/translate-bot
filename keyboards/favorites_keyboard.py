from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


def favorites_keyboard() -> InlineKeyboardMarkup:
    """
    Функция создает клавиатуру с кнопкой для добавления перевода в избранное
    :return: Клавиатуру с кнопкой
    """
    favorites_button = InlineKeyboardButton(text="⭐", callback_data="add_favorites")

    keyboard = InlineKeyboardMarkup()
    keyboard.add(favorites_button)

    return keyboard
