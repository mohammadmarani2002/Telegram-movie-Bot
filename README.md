``markdown
# 🤖 Telegram Movie Bot

## 📌 معرفی
این پروژه یک ربات تلگرام برای جستجوی اطلاعات فیلم‌ها با استفاده از `pyTelegramBotAPI` و API عمومی `moviesapi.ir` هستش.

## 🛠️ تکنولوژی‌های استفاده‌شده
- Python 3.10+
- pyTelegramBotAPI
- Requests

## 📂 ساختار پروژه
```

Telegram-Movie-Bot/
│
├── bot.py             # کد اصلی ربات
├── app_api.py         # اتصال به API فیلم
├── base.py            # توکن ربات (نباید به گیت‌هاب فرستاده بشه)
└── requirements.txt   # لیست کتابخونه‌های مورد نیاز

```

## 🚀 نصب و اجرا

```bash
# ۱. کلون کردن پروژه
git clone https://github.com/mohammadmarani2002/Telegram-Movie-Bot.git
cd Telegram-Movie-Bot

# ۲. ایجاد محیط مجازی
python -m venv venv
source venv/bin/activate  # برای لینوکس/مک
.\venv\Scripts\activate   # برای ویندوز

# ۳. نصب کتابخونه‌ها
pip install -r requirements.txt

# ۴. اجرا
python bot.py
```

📸 نمونه خروجی

(اسکرین‌شات به‌زودی اضافه می‌شود)

👨‍💻 نویسنده

محمد مرانی
                                                                                                                     https://github.com/mohammadmarani2002
📝 نکات

· توکن ربات باید توی فایل base.py قرار بگیره.
· این فایل نباید به گیت‌هاب فرستاده بشه (با .gitignore).

```
