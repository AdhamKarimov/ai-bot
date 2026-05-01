import google.generativeai as genai
from telegram import Update
from telegram.ext import ContextTypes
from config import GEMINI_API_KEY, SYSTEM_PROMPT

genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel(
    model_name="models/gemini-flash-latest",
    system_instruction=SYSTEM_PROMPT
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! TechShop ga xush kelibsiz! 🛍️\n\n"
        "Buyruqlar:\n"
        "/start — Boshlash\n"
        "/help — Yordam\n"
        "/ask [savol] — Savol berish\n\n"
        "Misol: /ask iPhone 15 narxi qancha?"
    )

# /help buyrug'i
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Qanday foydalanish:\n\n"
        "/ask iPhone 15 tavsiya qilasizmi?\n"
        "/ask 3 million so'mga noutbuk\n"
        "/ask Samsung yoki Xiaomi?\n"
    )

async def ask_ai(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_question = " ".join(context.args)

    if not user_question:
        await update.message.reply_text(
            "❗ Savol kiriting!\n"
            "Misol: /ask iPhone 15 narxi qancha?"
        )
        return

    await update.message.chat.send_action("typing")

    try:
        response = model.generate_content(user_question)
        await update.message.reply_text(response.text)

    except Exception as e:
        await update.message.reply_text(f"Xatolik yuz berdi: {e}")