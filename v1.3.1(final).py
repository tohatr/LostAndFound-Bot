import telebot
from telebot import types
from datetime import datetime

TOKEN = "кодик введи сюда да"
bot = telebot.TeleBot(TOKEN)

# простая бд
lost_items = []
found_items = []

#статистика
lost_stats = {}
found_stats= {}

def today():
    return datetime.now().strftime("%Y.%m.%d")


#кнопки
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("📌 LOST","✅ FOUND")
    markup.add("📊 STATS", "📋 LIST")
    return markup


def back_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🔙 Назад")
    return markup

# старт
@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Добро пожаловать в Бот поиска потерянных вещей в It-top\nВыбери действие:",
        reply_markup=main_menu())


# обработка кнопок
@bot.message_handler(func=lambda message: True)
def handle_buttons(message):

    if message.text =="📌 LOST":
        msg = bot.send_message(
            message.chat.id,
            "Напиши шо потерял(можешь указать аудиторию):",
            reply_markup=back_menu())
        bot.register_next_step_handler(msg, save_lost)

    elif message.text=="✅ FOUND":
        msg = bot.send_message(
            message.chat.id,
            "Напиши шо нашел(можешь указать аудиторию):",
            reply_markup=back_menu())
        bot.register_next_step_handler(msg, save_found)

    elif message.text == "📊 STATS":
        show_stats(message)
    elif message.text == "📋 LIST":
        show_list(message)
    elif message.text == "🔙 Назад":
        start(message)


def save_lost(message):

    text = message.text.strip()

    if text=="" or text=="🔙 Назад":
        start(message)
        return

    lost_items.append(text)

    date = today()
    lost_stats[date] = lost_stats.get(date, 0) + 1

    bot.send_message(
        message.chat.id,
        "Сохранено ✅",
        reply_markup=back_menu())


def save_found(message):

    text = message.text.strip()

    if text=="" or text=="🔙 Назад":
        start(message)
        return

    found_items.append(text)

    date = today()
    found_stats[date] = found_stats.get(date, 0) + 1

    bot.send_message(
        message.chat.id,
        "Сохранено ✅",
        reply_markup=back_menu())
def show_list(message):

    msg = "Список вещей:\n\n"

    msg += "❌Потеряли:\n"

    if lost_items:
        for item in lost_items:
            msg += f"- {item}\n"
    else:
        msg += "Пусто\n"

    msg += "\n✅Нашли:\n"

    if found_items:
        for item in found_items:
            msg += f"- {item}\n"
    else:
        msg += "Пусто\n"

    bot.send_message(
        message.chat.id,
        msg,
        reply_markup=back_menu())


# STATS
def show_stats(message):
    date = today()
    lost_today = lost_stats.get(date, 0)
    found_today = found_stats.get(date, 0)
    bot.send_message(
        message.chat.id,
        f"📊 Статистика за сегодня ({date}):\n\n"
        f"❌Потеряно: {lost_today}\n"
        f"✅Найдено: {found_today}",
        reply_markup=back_menu())
print("запущено")
bot.polling()