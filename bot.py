import telebot
import json
import os

TOKEN = os.environ.get("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

DATA_FILE = "totaal.json"

def load_total():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f).get("total", 0)
    return 0

def save_total(total):
    with open(DATA_FILE, "w") as f:
        json.dump({"total": total}, f)

total = load_total()

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    global total

    text = message.text.strip()

    if text == "/totaal":
        bot.reply_to(message, f"Totaal: {total}")
        return

    if text == "/reset":
        total = 0
        save_total(total)
        bot.reply_to(message, "Teller teruggezet naar 0.")
        return

    try:
        if text.startswith("+"):
            total += float(text[1:].replace(",", "."))
        elif text.startswith("-"):
            total -= float(text[1:].replace(",", "."))
        else:
            return

        save_total(total)
        bot.reply_to(message, f"Totaal: {total:g}")

    except ValueError:
        pass

print("Bot is online!")
bot.infinity_polling()
