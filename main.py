import telebot
import os
import random
from botLogic import gen_pass, gen_emodji, flip_coin, gen_ecology

bot = telebot.TeleBot("8038116058:AAHc1f0rx8A4L2PDP4OfTRO4cCtsWfI4yts")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши команду /hello, /bye, /pass, /emodji, /coin, /mem, /animals, /ecology")

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['pass'])
def send_password(message):
    password = gen_pass(10)  # Устанавливаем длину пароля, например, 10 символов
    bot.reply_to(message, f"Вот твой сгенерированный пароль:, {password}" )

@bot.message_handler(commands=['emodji'])
def send_emodji(message):
    emodji = gen_emodji()
    bot.reply_to(message, f"Вот эмоджи': {emodji}")

@bot.message_handler(commands=['coin'])
def send_coin(message):
    coin = flip_coin()
    bot.reply_to(message, f"Монетка выпала так: {coin}")

@bot.message_handler(commands=['mem'])
def send_mem(message):
    files = os.listdir('images')
    img_name = random.choice(files)
    with open(f'images/{img_name}', 'rb') as f:
        bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=['animals'])
def send_animals(message):
    files = os.listdir('animals')
    img_name = random.choice(files)
    with open(f'animals/{img_name}', 'rb') as f:
        bot.send_photo(message.chat.id, f)

@bot.message_handler(commands=['ecology'])
def send_ecology(message):
    ecology = gen_ecology()
    bot.reply_to(message, f"Ключевые экологические угрозы на 2026 год: {ecology}")

bot.polling()