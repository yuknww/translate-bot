from telebot.types import CallbackQuery
from telegram_bot_pagination import InlineKeyboardPaginator

from database.history_crud import get_history_from_db
from loader import bot


@bot.callback_query_handler(func=lambda callback: callback.data.startswith("history_"))
def history_callback(callback: CallbackQuery):
    """
    Функция обрабатывает смену страниц при выводе истории
    :param callback: Объект Callback.
    """
    page = int(callback.data.split("_")[1])
    user_id = callback.from_user.id
    per_page = 5

    entries, total = get_history_from_db(user_id, page=page, per_page=per_page)
    total_pages = (total + per_page - 1) // per_page

    paginator = InlineKeyboardPaginator(
        page_count=total_pages, current_page=page, data_pattern="history_{page}"
    )

    last_date = None
    text = "*Ваша история запросов:* \n\n"
    for entry in entries:
        current_data = entry["date"]
        if current_data != last_date:
            text += f"📅 *{current_data}*\n\n"
            last_date = current_data

        text += f"🔹*Действие:* {entry['request']}\n{entry['response']}\n\n"

    bot.edit_message_text(
        chat_id=callback.message.chat.id,
        message_id=callback.message.message_id,
        text=text,
        reply_markup=paginator.markup,
        parse_mode="Markdown",
    )
