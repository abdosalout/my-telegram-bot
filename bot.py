from telegram import Update, InputMediaPhoto
from telegram.ext import Application, CommandHandler, ContextTypes

# Your bot token
TOKEN = "8258439200:AAFyh4aQF9nAEUEsTEZFO_s7_IPjDqDFljU"

# List of image URLs (must be public and working — NO TRAILING SPACES!)
IMAGE_URLS = [
    "https://i.ibb.co/zhK2jqF8/Screenshot-193.png",
    "https://i.ibb.co/nNDWqmyC/Screenshot-183.png",
    "https://i.ibb.co/p6KZNcSC/ophMrPS2.jpg"
]

# Handle /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    # Create media group
    media_group = [InputMediaPhoto(media=url) for url in IMAGE_URLS]

    # Send album
    await context.bot.send_media_group(chat_id=chat_id, media=media_group)

    # Send promotional message without link preview
    promo_text = "👉 To unlock all clips (including 20 exclusive videos), click here: https://bit.ly/42b9Ghg"
    await context.bot.send_message(
        chat_id=chat_id,
        text=promo_text,
        disable_web_page_preview=True  # Prevents Telegram from showing preview
    )

# Create application
app = Application.builder().token(TOKEN).build()

# Add handler
app.add_handler(CommandHandler("start", start))

# Start bot
print("✅ Bot is running! Open Telegram and send /start")
app.run_polling()
