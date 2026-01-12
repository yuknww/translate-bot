from telebot.types import Message
from database.history_crud import get_history_from_db
from loader import bot
from telegram_bot_pagination import InlineKeyboardPaginator


@bot.message_handler(commands=["history"])
def handle_history(message: Message) -> None:
    """
    Обработчик команды /history, выводит историю пользователя использую пагинацию.
    :param message: Объект Message.
    """
    user_id = message.from_user.id
    entries, total = get_history_from_db(user_id)

    if not entries:
        bot.send_message(message.chat.id, "История пуста")
        return

    per_page = 5
    total_pages = (total + per_page - 1) // per_page

    paginator = InlineKeyboardPaginator(
        page_count=total_pages, current_page=1, data_pattern="history_{page}"
    )

    last_date = None
    text = "*Ваша история запросов:* \n\n"
    for entry in entries:
        current_data = entry["date"]
        if current_data != last_date:
            text += f"📅 *{current_data}*\n\n"
            last_date = current_data

        text += f"🔹*Действие:* {entry['request']}\n{entry['response']}\n\n"

    bot.send_message(
        message.chat.id, text, reply_markup=paginator.markup, parse_mode="Markdown"
    )
