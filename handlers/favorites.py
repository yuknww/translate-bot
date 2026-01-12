from database.favorites_crud import get_favorites_from_db
from loader import bot
from telebot.types import Message
from config_data.config import logger


@bot.message_handler(commands=["favorites"])
def handle_favorites(message: Message) -> None:
    """
    Функция обработчик команды /favorites, выводит список избранных переводов пользователя
    :param message: Объект Message.
    """
    user_id = message.from_user.id
    favorites_dict = get_favorites_from_db(user_id)
    if favorites_dict:
        message_parts = []
        for item in favorites_dict:
            for source, translation in item.items():
                message_parts.append(f"*{source}:* {translation}")

        text = "\n\n".join(message_parts)
        logger.info(f"Отправлены избранные переводы user_id: {user_id}")
        bot.send_message(
            message.chat.id,
            f"*Список избранных переводов⬇️*\n\n{text}",
            parse_mode="Markdown",
        )
    else:
        bot.send_message(message.chat.id, f"Список переводов пуст")
