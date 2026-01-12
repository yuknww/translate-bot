from telebot.types import Message
from database.create_models import User
from loader import bot
from config_data.config import logger

text = (
    "👋 *Привет!*\n"
    "Я — твой персональный бот-переводчик. Просто напиши слово — и я переведу его!\n\n"
    "🔄 Если ты пишешь *слово на русском*, я переведу его на *английский* (или другой язык, выбранный в настройках).\n"
    "🌍 Если слово *на иностранном языке* — переведу его на *русский*.\n\n"
    "📌 Вот что я умею:\n"
    "⭐ /favorites — показать избранные слова\n"
    "⚙️ /settings — изменить язык перевода\n"
    "📖 /history — история твоих переводов\n"
    "📊 /stats — небольшая статистика\n"
    "❓ /help — помощь и инструкция\n\n"
    "✨ После каждого перевода ты увидишь кнопку ⭐ — нажми, чтобы сохранить перевод в избранное.\n\n"
    "Начни с любого слова — и поехали! 🚀"
)


@bot.message_handler(commands=["start"])
def handle_start(message: Message) -> None:
    """
    Обработчик команды /start, отправляет человеку приветственное сообщение и, если он первый раз запускает бота,
    добавляет его в таблицу
    :param message: Объект Message.
    """
    user_id = message.from_user.id
    logger.info(f"Вызвана команда /start пользователем user_id: {user_id}")

    if not User.select().where(User.user_id == user_id).exists():
        User.create(user_id=user_id)

    bot.send_message(message.chat.id, text, parse_mode="Markdown")
    logger.info(f"Пользователю user_id: {user_id} отправлено приветственное сообщение")
