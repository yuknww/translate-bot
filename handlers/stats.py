from telebot.types import Message
from database.user_crud import get_user_field
from loader import bot
from config_data.config import logger


@bot.message_handler(commands=["stats"])
def handle_stats(message: Message):
    """
    Функция обработчик для команды /stats. Выводит небольшую статистику пользователя.
    :param message: Объект Message
    """
    user_id = message.from_user.id
    created_date = get_user_field("created_at", user_id)
    count_use = get_user_field("counter", user_id)
    logger.info(f"Пользователь user_id: {user_id} вызвал команду /stats")

    bot.send_message(
        message.chat.id,
        f"Ваша статистика \n\nВ боте с {created_date} \nКоличество переводов: {count_use}",
    )
