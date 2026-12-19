
import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

TOKEN = os.getenv("BOT_TOKEN")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

def main_menu():
    keyboard = [
        [InlineKeyboardButton("🛒 خرید اشتراک", callback_data="buy")],
        [InlineKeyboardButton("💎 تعرفه‌ها", callback_data="prices")],
        [InlineKeyboardButton("👨‍💻 پشتیبانی", callback_data="support")],
        [InlineKeyboardButton("📖 راهنما", callback_data="help")],
    ]
    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🌐 به VAYRA VPN خوش آمدید!\n\n"
        "اتصال پایدار، سریع و مطمئن.\n\n"
        "یکی از گزینه‌های زیر را انتخاب کنید:",
        reply_markup=main_menu()
    )


async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "buy":
        text = "🛒 برای خرید اشتراک، لطفاً با پشتیبانی ارتباط بگیرید."

    elif query.data == "prices":
        text = "💎 برای اطلاع از تعرفه‌های فعال، با پشتیبانی تماس بگیرید."

    elif query.data == "support":
        text = "👨‍💻 پشتیبانی VAYRA VPN\n\nبرای دریافت راهنمایی پیام بفرستید."

    elif query.data == "help":
        text = "📖 راهنمای VAYRA\n\nاز منوی اصلی گزینه موردنظر را انتخاب کنید."

    else:
        text = "گزینه نامعتبر است."

    await query.message.reply_text(
        text,
        reply_markup=main_menu()
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))

    print("VAYRA VPN Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
