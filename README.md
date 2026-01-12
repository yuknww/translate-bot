# Telegram Бот-переводчик

Этот бот переводит текст между языками прямо в Telegram. Поддерживает автоматическое определение языка и перевод на выбранный язык.

---

## Возможности

- Перевод текста на выбранный язык (в случае, если язык иностранный)
- Перевод текста с любого языка на русский (в случае, если язык текста русский)
- Добавление переводов в избранное, чтобы они всегда были под рукой (`/favorites`)
- Команда `/settings` для выбора языка
- Сохранение и возможность просмотра истории действий и запросов (`/history`)
- Вывод статистики пользователя (`/stats`)
- Вывод справки о работе бота (`/help`)

---

## Технологии

- Python 3.10+
- [pyTelegramBotAPI](https://github.com/eternnoir/pyTelegramBotAPI)
- [AIbit Translator](https://rapidapi.com/robust-api-robust-api-default/api/aibit-translator) — API для перевода
- [peewee](https://github.com/coleifer/peewee) — ORM для работы с базой данных
- [loguru](https://github.com/Delgan/loguru) — логирования действий
- [pagination](https://pypi.org/project/python-telegram-bot-pagination/) — для красивого вывода истории
- [python-dotenv](https://github.com/theskumar/python-dotenv) — для безопасного хранения токенов
- [requests](https://pypi.org/project/requests/) — для запросов и ответов к API

---

## Структура проекта  
```
python_basic_diploma/
├── api/
│ └── site_api_handler.py # Работа с внешним API (определение языка, перевод)
│
├── config_data/
│ └── config.py # Настройки бота: токены, API-ключи, команды, логирование
│
├── database/
│ ├── create_models.py # Инициализация БД и создание таблиц
│ ├── user_crud.py # Функции для изменения и получения данных из таблицы User
│ ├── favorites_crud.py # Функции для изменения и получения данных из таблицы Favorites
│ └── history_crud.py # Функции для изменения и получения данных из таблицы History
│
├── handlers/
│ ├── callback_query_handler/
│ │ ├── favorites_query.py # Кнопка "Добавить в избранное"
│ │ ├── history_query.py # Пагинация истории (/history)
│ │ └── settings_query.py # Смена языка (/settings)
│ │
│ ├── favorites.py # Обработчик /favorites
│ ├── help.py # Обработчик /help
│ ├── history.py # Обработчик /history
│ ├── settings.py # Обработчик /settings
│ ├── start.py # Обработчик /start
│ ├── stats.py # Обработчик /stats
│ └── message_handler.py # Основной обработчик сообщений
│
├── keyboards/
│ ├── favorites_keyboard.py # Клавиатура для избранного
│ └── settings_keyboard.py # Клавиатура выбора языка
│
├── utils/
│ └── set_bot_commands.py # Установка стандартных команд бота
│
├── .env.template # Шаблон переменных окружения
├── loader.py # Инициализация бота (диспетчер, хранилище)
├── requirements.txt # Зависимости
└── main.py # Запуск бота + создание БД
```
---
## Установка

1. Установите зависимости
    ```
   pip install -r requirements.txt
2. Создайте файл .env и добавьте туда переменные

```
BOT_TOKEN = "" # Токен бота полученный в BotFather
RAPID_API_KEY = # API ключ, полученный rapidapi.com
RAPID_HOST_API = # Хост с rapidapi
```
---
## Запуск бота
```
python main.py
```
---
## Команды бота

- `/start` Приветствие и добавление пользователя в таблицу
- `/help` Справка о работе бота
- `/settings` Настройка языка для перевода
- `/favorites` Вывод всех переводов добавленных в избранное
- `/history` Вывод истории действий и переводов
- `/stats` Вывод статистики пользователя

---
## Примеры

![Перевод](https://i.ibb.co/4HMQvYz/2025-05-20-12-36-57.png)

![История](https://i.ibb.co/SwHfVgGw/2025-05-20-12-41-32.png)

![Избранное](https://i.ibb.co/F1xRWcQ/2025-05-20-12-44-15.png)