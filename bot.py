import os
import telebot

TOKEN = os.environ.get("BOT_TOKEN")
CHANNEL_LINK = "https://t.me/hacker_LB_BHAI"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, f"हमारे चैनल से जुड़ने के लिए यहाँ क्लिक करें:\n{CHANNEL_LINK}")

bot.infinity_polling()
