from telegram.ext import Application, CommandHandler

# توکن بات
TOKEN = "8295810926:AAHILu9us_W4pLj-E-7MLiiqtiKnnBDVDgQ"

# وقتی کاربر /start میفرسته
async def start(update, context):
    await update.message.reply_text("سلام پویا! 🤖 بات روشنه و کار میکنه.")

# ساخت برنامه
app = Application.builder().token(TOKEN).build()

# ثبت فرمان /start
app.add_handler(CommandHandler("start", start))

print("✅ Bot is running...")

# اجرای بات
app.run_polling()
