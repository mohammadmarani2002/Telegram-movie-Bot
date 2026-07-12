import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

import base
import app_api

bot = telebot.TeleBot(base.TOKEN)


@bot.message_handler(commands=['media'])
def show_media(message):
    markup = InlineKeyboardMarkup(row_width=1)
    
    btn1 = InlineKeyboardButton('🖼 Show Photo', callback_data='photo')
    btn2 = InlineKeyboardButton('🎥 Show Video', callback_data='video')
    btn3 = InlineKeyboardButton('🎵 Show Music', callback_data='audio')
    
    markup.add(btn1, btn2, btn3)

    bot.send_message(message.chat.id, "انتخاب کنید:", reply_markup=markup)


@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    try:
        if call.data == 'photo':
            with open('./media/images.jpg', 'rb') as photo:
                bot.send_photo(call.message.chat.id, photo, caption='این یک عکس محلی است!')
                
        elif call.data == 'video':
            bot.send_video(
                call.message.chat.id, 
                video="https://sample-videos.com/video123/mp4/720/big_buck_bunny_720p_1mb.mp4",
                caption="این یک ویدیو تست است"
            )
            
        elif call.data == 'audio':
            bot.send_message(call.message.chat.id, "🎵 بخش موسیقی هنوز پیاده‌سازی نشده!")
            
        # تأیید به کاربر که دکمه زده شده
        bot.answer_callback_query(call.id, "✅ انجام شد!")
        
    except Exception as e:
        bot.send_message(call.message.chat.id, f"❌ خطا: {str(e)}")
        print(f"Error: {e}")


if __name__ == '__main__':
    print("🤖 Media Bot is running...")
    bot.infinity_polling()