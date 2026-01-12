from api.site_api_handler import translate
from database.user_crud import counter
from database.history_crud import add_history_to_db
from config_data.config import logger
from keyboards.favorites_keyboard import favorites_keyboard
from loader import bot
from telebot.types import Message


@bot.message_handler(content_types=["text"])
def handle_message(message: Message) -> None:
    """
    Функция обработчик всех сообщений от пользователя. Получает текст и переводит его на выбранный язык.
    :param message: Объект Message.
    """
    user_id = message.from_user.id
    source_text = message.text
    translated = translate(message.text, user_id)

    counter(user_id)
    logger.info(f"User: {user_id}. Выполнен перевод")
    add_history_to_db(user_id, "Выполнен перевод", f"{source_text}: {translated}")
    bot.reply_to(message, translated, reply_markup=favorites_keyboard())
