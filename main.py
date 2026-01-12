from database.create_models import create_models
from loader import bot
from handlers import *
from utils.set_bot_commands import set_default_commands

if __name__ == "__main__":
    create_models()
    set_default_commands(bot)
    bot.infinity_polling()
