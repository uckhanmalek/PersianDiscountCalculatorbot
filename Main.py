import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("سلام Yousef! مبلغ اولیه و پرداختی رو بفرست تا درصد تخفیف رو حساب کنم.\nمثال: 15000 9850")

async def calculate_discount(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        original, paid = map(int, update.message.text.split())
        discount = original - paid
        percent = (discount / original) * 100
        await update.message.reply_text(
            f"💰 مبلغ اولیه: {original}\n💸 پرداختی: {paid}\n🔻 تخفیف: {discount}\n📉 درصد تخفیف: {percent:.2f}٪"
        )
    except:
        await update.message.reply_text("❗ لطفاً دو عدد وارد کن: مبلغ اولیه و پرداختی، با فاصله بین‌شون.")

app = ApplicationBuilder().token(os.getenv("BOT_TOKEN")).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, calculate_discount))
app.run_polling()
