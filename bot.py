import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

WELCOME = (
    "سلام! به NeuroTrade AI Learning Bot خوش آمدی. 🧠\n\n"
    "این ربات برای یادگیری تحلیل تکنیکال است. مثال‌ها ساختگی‌اند؛ "
    "ربات قیمت زنده، سیگنال خریدوفروش یا سفارش معاملاتی ارائه نمی‌کند."
)

MENU = InlineKeyboardMarkup([
    [InlineKeyboardButton("📘 آموزش اندیکاتورها", callback_data="indicators")],
    [InlineKeyboardButton("🧭 شناخت وضعیت‌های بازار", callback_data="regimes")],
    [InlineKeyboardButton("🧪 مثال داده ساختگی", callback_data="demo")],
    [InlineKeyboardButton("ℹ️ درباره ربات", callback_data="about")],
])

TEXTS = {
    "indicators": (
        "📘 آموزش اندیکاتورها\n\n"
        "• EMA: میانگین متحرک نمایی؛ به داده‌های جدیدتر وزن بیشتری می‌دهد.\n"
        "• RSI: نوسان‌گر مومنتوم در بازه ۰ تا ۱۰۰؛ به‌تنهایی آینده را مشخص نمی‌کند.\n"
        "• MACD: اختلاف میانگین‌های متحرک برای مطالعه مومنتوم.\n"
        "• ATR: برآورد دامنه نوسان؛ جهت حرکت را نشان نمی‌دهد.\n"
        "• VWAP: میانگین قیمت وزن‌دهی‌شده با حجم.\n\n"
        "هیچ اندیکاتوری به‌تنهایی نتیجه قطعی نمی‌دهد."
    ),
    "regimes": (
        "🧭 شناخت وضعیت بازار\n\n"
        "۱) رونددار: حرکت قیمت در یک جهت با ساختار نسبتاً پایدار.\n"
        "۲) خنثی/رنج: نوسان قیمت در محدوده‌ای مشخص.\n"
        "۳) پرنوسان: دامنه تغییرات بزرگ‌تر و نامنظم‌تر.\n\n"
        "این دسته‌بندی‌ها آموزشی‌اند و پیش‌بینی قطعی نیستند."
    ),
    "demo": (
        "🧪 مثال آموزشی با داده ساختگی\n\n"
        "قیمت‌های فرضی: 100، 101، 100.5، 102، 101.8، 103\n\n"
        "میانگین متحرک تغییرات قیمت را هموار می‌کند، اما ممکن است "
        "با تأخیر به تغییرات تازه واکنش نشان دهد.\n"
        "این اعداد واقعی نیستند."
    ),
    "about": (
        "ℹ️ NeuroTrade AI Learning Bot\n\n"
        "نسخه ۰.۱ — دستیار آموزشی تحلیل تکنیکال.\n"
        "به صرافی متصل نیست، داده زنده ندارد و معامله انجام نمی‌دهد."
    )
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME, reply_markup=MENU)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "دستورها:\n/start — منوی اصلی\n/help — راهنما\n"
        "/indicators — آموزش اندیکاتورها\n/demo — مثال ساختگی"
    )

async def indicators(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(TEXTS["indicators"], reply_markup=MENU)

async def demo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(TEXTS["demo"], reply_markup=MENU)

async def menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(TEXTS.get(query.data, "گزینه پیدا نشد."), reply_markup=MENU)

def main():
    if not TOKEN:
        raise RuntimeError("متغیر TELEGRAM_BOT_TOKEN تنظیم نشده است.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("indicators", indicators))
    app.add_handler(CommandHandler("demo", demo))
    app.add_handler(CallbackQueryHandler(menu_callback))
    app.run_polling()

if __name__ == "__main__":
    main()
