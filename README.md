# NeuroTrade AI Telegram Learning Bot — v0.1

ربات آموزشی تلگرام برای آشنایی با مفاهیم تحلیل تکنیکال.

## امکانات
- `/start` منوی اصلی
- `/help` راهنما
- `/indicators` توضیح EMA، RSI، MACD، ATR و VWAP
- `/demo` مثال با اعداد ساختگی
- منوی تعاملی برای شناخت وضعیت‌های کلی بازار

## محدودیت نسخه
این نسخه به صرافی متصل نیست، قیمت زنده یا سیگنال معاملاتی ندارد و سفارش ثبت نمی‌کند.

## نصب و اجرا

نیازمند Python 3.10 یا بالاتر.

1. در تلگرام از BotFather یک ربات بساز و توکن خصوصی آن را دریافت کن.
2. در پوشه پروژه محیط مجازی بساز:

### Windows PowerShell
```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
```

### Linux/macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. نصب وابستگی‌ها:
```bash
pip install -r requirements.txt
```

4. توکن را به‌صورت متغیر محیطی تنظیم کن:

### Windows PowerShell
```powershell
$env:TELEGRAM_BOT_TOKEN="توکن_خصوصی_ربات"
python bot.py
```

### Linux/macOS
```bash
export TELEGRAM_BOT_TOKEN="توکن_خصوصی_ربات"
python bot.py
```

5. در تلگرام ربات را باز کن و `/start` بفرست.

**امنیت:** توکن را برای هیچ‌کس ارسال نکن و داخل کد یا مخزن عمومی قرار نده.
