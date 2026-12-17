import os
import json
import telebot

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

bot = telebot.TeleBot(TOKEN)
FILE = "configs.json"

def load_data():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "👑 Welcome to YAZAMA-VPN!\nសូមបញ្ចូល Code របស់អ្នក។")

@bot.message_handler(commands=['add'])
def add(message):
    if message.from_user.id != ADMIN_ID:
        return
    bot.reply_to(message, "ផ្ញើតាមទម្រង់៖\nCODE|V2RAY_CONFIG")

@bot.message_handler(commands=['list'])
def show(message):
    if message.from_user.id != ADMIN_ID:
        return
    data = load_data()
    bot.reply_to(message, "\n".join(data.keys()) or "No configs")

@bot.message_handler(commands=['delete'])
def delete(message):
    if message.from_user.id != ADMIN_ID:
        return
    code = message.text.replace("/delete", "").strip()
    data = load_data()
    data.pop(code, None)
    save_data(data)
    bot.reply_to(message, "Deleted: " + code)

@bot.message_handler(func=lambda m: True)
def receive(message):
    if message.from_user.id == ADMIN_ID and "|" in message.text:
        code, config = message.text.split("|", 1)
        data = load_data()
        data[code.strip()] = config.strip()
        save_data(data)
        bot.reply_to(message, "✅ Config Added!")
        return

    data = load_data()
    code = message.text.strip()
    if code in data:
        bot.reply_to(message, data[code])
    else:
        bot.reply_to(message, "❌ Code មិនត្រឹមត្រូវទេ!")

bot.infinity_polling()