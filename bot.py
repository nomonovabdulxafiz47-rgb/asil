import os
import telebot
from telebot import types

BOT_TOKEN = os.environ.get("BOT_TOKEN") or "YOUR_BOT_TOKEN_HERE"
bot = telebot.TeleBot(BOT_TOKEN)


@bot.message_handler(commands=["start"])
def send_welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_help = types.KeyboardButton("/help")
    btn_info = types.KeyboardButton("Ma'lumot")
    markup.add(btn_help, btn_info)

    bot.reply_to(
        message,
        f"Assalomu alaykum, {message.from_user.first_name}! Botga xush kelibsiz.",
        reply_markup=markup,
    )


@bot.message_handler(commands=["help"])
def send_help(message):
    bot.reply_to(
        message,
        "Mavjud buyruqlar:\n"
        "/start - Botni ishga tushirish\n"
        "/help - Yordam menyusi",
    )


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    if message.text == "Ma'lumot":
        bot.reply_to(message, "Bu Python (pyTelegramBotAPI) asosida yaratilgan bot shabloni.")
    else:
        bot.reply_to(message, f"Siz yubordingiz: {message.text}")


if __name__ == "__main__":
    print("Bot ishga tushdi...")
    bot.infinity_polling(skip_pending=True)
