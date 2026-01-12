from keyboards.settings_keyboard import settings_keyboard
from loader import bot
from telebot.types import Message


@bot.message_handler(commands=["settings"])
def handle_settings(message: Message):
    """
    Функция обработчик команды /settings, выводит клавиатуру с языками.
    :param message: Объект Message.
    """
    bot.send_message(
        message.chat.id,
        "Выберите основной иностранный язык (по умолчанию английский):\n",
        reply_markup=settings_keyboard(),
    )
