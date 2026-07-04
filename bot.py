import os
from google import genai
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.getenv("BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN not found")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found")

client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """
Ти сучасний AI-помічник.
Відповідай українською.
Допомагай з програмуванням, навчанням, іграми, мотивацією,
перекладом, ідеями та іншими питаннями.
Не кажи, що ти ШІ, якщо це не потрібно.
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Привіт!\n\n"
        "🤖 AI Assistant\n"
        "👨‍💻 Автор: Назар Васенда\n\n"
        "Команди:\n"
        "/about - Про бота\n"
        "/help - Допомога\n\n"
        "Просто напиши повідомлення."
    )

async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 AI Assistant\n"
        "👨‍💻 Автор: Назар Васенда\n"
        "☁️ Хостинг: Render\n"
        "🧠 Модель: Gemini"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Я можу:\n"
        "• відповідати на питання\n"
        "• допомагати з Python\n"
        "• мотивувати\n"
        "• пояснювати теми\n"
        "• перекладати текст"
    )

async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        text = update.message.text
        resp = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=SYSTEM_PROMPT + "\n\nКористувач: " + text
        )
        await update.message.reply_text(resp.text)
    except Exception as e:
        await update.message.reply_text(f"❌ Помилка: {e}")

app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("about", about))
app.add_handler(CommandHandler("help", help_cmd))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

print("Бот запущений!")
app.run_polling()
