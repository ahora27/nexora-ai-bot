from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8596589119:AAGHJmTLn48FhEQuG-SQ1HzeDUD_cRaOC7g"

ADMIN_ID = 8690516437

user_data = {}

# ---------------- START ----------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["🛒 ثبت سفارش"]]

    await update.message.reply_text(
        "🚀 به Nexora AI خوش آمدید\n"
        "سیستم ثبت سفارش هوشمند فعال است.",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

# ---------------- HANDLE ----------------
async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.chat_id
    text = update.message.text

    # شروع سفارش
    if text == "🛒 ثبت سفارش":
        user_data[user_id] = {"step": "name"}
        await update.message.reply_text("👤 نام خود را وارد کنید:")
        return

    if user_id not in user_data:
        return

    step = user_data[user_id]["step"]

    # نام
    if step == "name":
        user_data[user_id]["name"] = text
        user_data[user_id]["step"] = "phone"
        await update.message.reply_text("📞 شماره تماس خود را وارد کنید:")
        return

    # شماره
    if step == "phone":
        user_data[user_id]["phone"] = text
        user_data[user_id]["step"] = "order"
        await update.message.reply_text("📝 نوع سفارش را توضیح دهید:")
        return

    # سفارش نهایی
    if step == "order":
        user_data[user_id]["order"] = text

        name = user_data[user_id]["name"]
        phone = user_data[user_id]["phone"]
        order = user_data[user_id]["order"]

        msg_user = "✅ سفارش شما با موفقیت ثبت شد."

        msg_admin = f"""
🚨 سفارش جدید Nexora AI

👤 نام: {name}
📞 شماره: {phone}
📝 سفارش: {order}

🆔 User ID: {user_id}
"""

        # پیام به کاربر
        await update.message.reply_text(msg_user)

        # پیام به ادمین
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=msg_admin
        )

        user_data.pop(user_id)


# ---------------- RUN BOT ----------------
app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

print("🚀 Nexora AI Bot is running...")

app.run_polling()
