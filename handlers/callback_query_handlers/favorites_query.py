from telebot.types import CallbackQuery
from database.favorites_crud import add_favorites_to_db
from database.history_crud import add_history_to_db
from loader import bot


@bot.callback_query_handler(func=lambda callback: callback.data == "add_favorites")
def add_favorites_callback(callback: CallbackQuery) -> None:
    """
    Callback обработчик кнопки со звездой добавить в избранное под каждым переводом
    :param callback: Объект callback.
    """
    user_id = callback.from_user.id

    source_text = callback.message.reply_to_message.text
    text = callback.message.text

    if add_favorites_to_db(user_id, source_text, text):
        add_history_to_db(
            user_id, "Перевод добавлен в избранное", f"{source_text}: {text}"
        )
        bot.send_message(callback.message.chat.id, "Добавлено в избранное: /favorites")
    else:
        bot.send_message(callback.message.chat.id, "Перевод уже в избранном")
