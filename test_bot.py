from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = "8900667219:AAFSg3TJueJ2d63b4YdcLjdV5kI645NGh-M"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("START CALLED")
    await update.message.reply_text("Бот жив")

app = Application.builder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))

print("BOT STARTED")
app.run_polling()