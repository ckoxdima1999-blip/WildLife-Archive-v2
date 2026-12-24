from urllib import response

import telebot
from telebot import types  
from google import genai

from logic import get_news, get_extinct, client
# Вставь сюда свой API-ключ






TOKEN = ""

bot = telebot.TeleBot(TOKEN)

news_cache = None
last_request_time = 0




# Главное меню
def main_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)

    news_button = types.InlineKeyboardButton(
        "📰 Последние новости",
        callback_data="news"
    )

    topics_button = types.InlineKeyboardButton(
        "🌍 Темы новостей",
        callback_data="topics"
    )

    about_button = types.InlineKeyboardButton(
        "ℹ️ О проекте",
        callback_data="about"
    )

    extinct_button = types.InlineKeyboardButton(
        "🐾 Вымершие животные",
        callback_data="extinct"
    )
    markup.add(news_button, topics_button)
    markup.add(extinct_button, about_button)


    return markup




# Команда /start
@bot.message_handler(commands=["start"])
def start(message):
    bot.send_message(
        message.chat.id,
        "🌿 Добро пожаловать в Wildlife News!\n\n"
        "Здесь ты можешь узнавать о:\n"
        "• Вымирании животных\n"
        "• Изменении климата\n"
        "• Экологических катастрофах\n\n"
        "Выбери интересующий раздел:",
        reply_markup=main_menu()
    )


# Обработка нажатий на кнопки
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):

    if call.data == "news":
        bot.answer_callback_query(call.id)

        bot.send_message(
            call.message.chat.id,
            "🔎 Ищу последние экологические новости..."
        )

        news = get_news()

        bot.send_message(
            call.message.chat.id,
            news,
            parse_mode="HTML",
            disable_web_page_preview=True
        )

    elif call.data == "topics":
        bot.answer_callback_query(call.id)

        bot.send_message(
            call.message.chat.id,
            "🌍 Основные темы проекта:\n\n"
            "1. 🐾 Вымирающие виды животных\n"
            "2. 🌡 Глобальное потепление\n"
            "3. 🌊 Загрязнение океанов\n"
            "4. 🌳 Вырубка лесов\n"
            "5. 🦠 Исчезновение экосистем"
        )

    elif call.data == "about":
        bot.answer_callback_query(call.id)

        bot.send_message(
            call.message.chat.id,
            "🌿 Wildlife News — образовательный проект "
            "о состоянии природы и влиянии человека "
            "на окружающую среду."
        )
        
    elif call.data == "extinct":
        bot.answer_callback_query(call.id)

        bot.send_message(
            call.message.chat.id,
            "Ищу информацию о вымерших видах животных..."
        )
        extinct = get_extinct()
        bot.send_message(
            call.message.chat.id,
            extinct,
            parse_mode="HTML",
            disable_web_page_preview=True
        )

print("Wildlife News запущен!")

bot.infinity_polling()
