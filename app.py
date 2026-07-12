import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardRemove
import base
import app_api

bot = telebot.TeleBot(base.TOKEN)

# علاقه‌مندی‌ها
favorite_movies = {}

@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = ReplyKeyboardMarkup(row_width=2, resize_keyboard=True)
    btn1 = KeyboardButton('🔍 جستجوی فیلم')
    btn2 = KeyboardButton('🎲 فیلم تصادفی')
    btn3 = KeyboardButton('❤️ علاقه‌مندی‌ها')
    btn4 = KeyboardButton('❓ راهنما')
    markup.add(btn1, btn2)
    markup.add(btn3, btn4)

    bot.reply_to(message, "🎬 خوش آمدید!\nاز دکمه‌ها استفاده کنید:", reply_markup=markup)


@bot.message_handler(func=lambda message: True)
def handle_buttons(message):
    if message.text == '🔍 جستجوی فیلم':
        msg = bot.reply_to(message, "🎬 نام فیلم را وارد کنید:")
        bot.register_next_step_handler(msg, search_movie)

    elif message.text == '🎲 فیلم تصادفی':
        loading = bot.reply_to(message, "⏳ در حال دریافت...")
        random_movie(message, loading)

    elif message.text == '❤️ علاقه‌مندی‌ها':
        show_favorites(message)

    elif message.text == '❓ راهنما':
        help_command(message)

    else:
        bot.reply_to(message, "❌ از دکمه‌ها استفاده کنید.")


def search_movie(message):
    movie_name = message.text.strip()
    if not movie_name:
        return bot.reply_to(message, "❌ نام فیلم خالی است!")

    loading = bot.reply_to(message, f"⏳ جستجو برای '{movie_name}'...")

    results = app_api.search_movie(movie_name)
    if not results:
        return bot.edit_message_text("❌ فیلمی پیدا نشد.", message.chat.id, loading.message_id)

    markup = InlineKeyboardMarkup(row_width=1)
    for m in results:
        year = m.get('release_date', '')[:4] or 'N/A'
        markup.add(InlineKeyboardButton(f"🎬 {m['title']} ({year})", callback_data=f"movie_{m['id']}"))

    bot.edit_message_text("نتایج جستجو:", message.chat.id, loading.message_id, reply_markup=markup)


def random_movie(message, loading_msg):
    movie = app_api.get_random_movie()
    if not movie:
        return bot.edit_message_text("❌ فیلم تصادفی پیدا نشد.", message.chat.id, loading_msg.message_id)

    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton(f"🎬 {movie['title']}", callback_data=f"movie_{movie['id']}"))
    bot.edit_message_text("🎲 فیلم تصادفی:", message.chat.id, loading_msg.message_id, reply_markup=markup)


@bot.callback_query_handler(func=lambda c: c.data.startswith("movie_"))
def show_details(call):
    movie_id = call.data.split("_")[1]
    movie = app_api.get_movie_details(movie_id)
    if not movie:
        return bot.answer_callback_query(call.id, "خطا در دریافت اطلاعات")

    text = f"""
🎬 {movie.get('title')}
📅 سال: {movie.get('release_date', 'نامشخص')[:4]}
⭐ امتیاز: {movie.get('vote_average', 'N/A')}
🎥 کارگردان: {movie.get('director', 'نامشخص')}

📝 خلاصه: {movie.get('overview', 'بدون خلاصه')}
    """

    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("❤️ اضافه به علاقه‌مندی", callback_data=f"fav_{movie_id}"))

    bot.send_message(call.message.chat.id, text, parse_mode='Markdown', reply_markup=markup)
    bot.answer_callback_query(call.id)


@bot.callback_query_handler(func=lambda c: c.data.startswith("fav_"))
def add_favorite(call):
    movie_id = call.data.split("_")[1]
    movie = app_api.get_movie_details(movie_id)
    if not movie:
        return bot.answer_callback_query(call.id, "خطا!")

    user_id = call.message.chat.id
    if user_id not in favorite_movies:
        favorite_movies[user_id] = []

    if movie['title'] not in [m['title'] for m in favorite_movies[user_id]]:
        favorite_movies[user_id].append(movie)
        bot.answer_callback_query(call.id, "✅ اضافه شد ❤️")
    else:
        bot.answer_callback_query(call.id, "قبلاً اضافه شده")


def show_favorites(message):
    user = message.chat.id
    if user not in favorite_movies or not favorite_movies[user]:
        return bot.reply_to(message, "❤️ هنوز علاقه‌مندی اضافه نکردی.")
    text = "❤️ علاقه‌مندی‌های شما:\n\n"
    for m in favorite_movies[user]:
        text += f"• {m.get('title')} ({m.get('release_date','')[:4]})\n"
    bot.reply_to(message, text, parse_mode='Markdown')


def help_command(message):
    bot.reply_to(message, "📖 جستجو کنید، فیلم تصادفی بگیرید و علاقه‌مندی‌هاتون رو ذخیره کنید.", 
                 reply_markup=ReplyKeyboardRemove())


if __name__ == '__main__':
    print("ربات در حال اجراست...")
    bot.infinity_polling()