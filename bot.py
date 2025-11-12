import os
import logging
from dotenv import load_dotenv
import telebot
from telebot import types

# Загрузка переменных окружения
load_dotenv()

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Получение токена из переменных окружения
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

if not TELEGRAM_BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN не установлен в переменных окружения")

# Создание экземпляра бота
bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    """Обработчик команды /start"""
    bot.reply_to(message, 'Привет! Я телеграм бот. Напиши /help для списка команд.')


@bot.message_handler(commands=['help'])
def help_command(message):
    """Обработчик команды /help"""
    help_text = """
Доступные команды:
/start - Начать работу с ботом
/help - Показать это сообщение
    """
    bot.reply_to(message, help_text)


@bot.message_handler(func=lambda message: True)
def echo(message):
    """Эхо-обработчик для текстовых сообщений"""
    bot.reply_to(message, message.text)


def main():
    """Основная функция запуска бота"""
    logger.info("Бот запущен...")
    bot.infinity_polling()


if __name__ == '__main__':
    main()

