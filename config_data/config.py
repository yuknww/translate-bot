import os
from dotenv import load_dotenv, find_dotenv
from loguru import logger

if not find_dotenv():
    exit("Переменные окружения не загружены т.к отсутствует файл .env")
else:
    load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
RAPID_API_KEY = os.getenv("RAPID_API_KEY")
RAPID_HOST_API = os.getenv("RAPID_HOST_API")
DEFAULT_COMMANDS = (
    ("start", "Запустить бота"),
    ("help", "Помощь и инструкция"),
    ("settings", "Настройка языка"),
    ("stats", "Статистика"),
    ("history", "История переводов"),
    ("favorites", "Избранные слова"),
)
LOG_PATH = os.path.join(os.path.dirname(__file__), "logs", "log.json")
os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)

logger.add(
    LOG_PATH,
    rotation="500 MB",
    level="INFO",
    format="{time:YYYY-MM-DD HH:mm:ss} | {level} | {message}",
    enqueue=True,
)
