import os
import google.generativeai as genai
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

# Отримуємо ключі із змінних середовища
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
BOT_TOKEN = os.getenv("BOT_TOKEN")

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привіт!\n\n"
        "Я AI-бот 💪\n"
        "Напиши будь-яке повідомлення, і я дам тобі мотивацію!"
    )


async def motivate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text

    prompt = f"""
Ти професійний мотиваційний тренер.

Користувач написав:
"{user_text}"

Дай сильну мотивацію українською мовою.

Не пиши, що ти ШІ.
Пиши коротко.
Відповідь 3-8 речень.
"""

    try:
        response = model.generate_content(prompt)
        await update.message.reply_text(response.text)

    except Exception:
        await update.message.reply_text(
            "❌ Помилка при зверненні до Gemini."
        )


print("BOT_TOKEN =", repr(BOT_TOKEN))
app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, motivate))

print("Бот запущений!")

app.run_polling()