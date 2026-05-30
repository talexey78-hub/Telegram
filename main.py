import telebot

# Замените 'ВАШ_ТОКЕН_ИЗ_BOTFATHER' на токен, который вы получили ранее
bot = telebot.TeleBot('6047241131:AAF9VrUHYqSyhuPMEm56ybe4Bu1WJGZREBA')

# Обработчик команды /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой первый телеграм-бот.")

# Обработчик любых текстовых сообщений
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Ты написал: {message.text}")

# Запуск бота в постоянном режиме прослушивания
bot.infinity_polling()
