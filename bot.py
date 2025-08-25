import telebot

bot = telebot.TeleBot('8384308355:AAE3U0a0mzssrWPHd4K9Bzy_AVXWO97McT4')

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "مرحبا بك يا صديقي 👋")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)

bot.infinity_polling()
