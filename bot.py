
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

from dotenv import load_dotenv
import os

load_dotenv()

TOKEN = os.getenv("TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Привет! Я бот Мишаня🙂")

async def words(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    answers = {
        "привет": "Здравствуйте 🙂",
        "пока": "Давай! Докинешь меня на такси?",
        "как дела": "Отлично! Сижу у Джимми 😄",
        "спасибо": "Всегда пожалуйста!",
        "пиво": "Я услышал слово пиво! Ты можешь мне купить пивка? Вот ссылочка на мой любимый пивной магазинчик - https://www.пивоман.com/catalog/",
        "как тебя зовут": "Ты дебил? Написано же что я бот Мишаня",
        "до свидания": "Спокойной ночи пупсик"
    }

    for word, reply in answers.items():
        if word in text:
            await update.message.reply_text(reply)
            return

    await update.message.reply_text("Как? Какое слово? 🤔")






       


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, words))

print("Бот запущен...")
app.run_polling()
