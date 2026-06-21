import telebot
import requests

bot = telebot.TeleBot('8934810856:AAHxwZMjMBdaLfrtCS4nfI7pf7ewIqSSj_k')

API_KEY = "1a5f9099"

waiting_users = {}

@bot.message_handler(commands=["start"])
def start(message):

    markup = telebot.types.InlineKeyboardMarkup()

    btn1 = telebot.types.InlineKeyboardButton("🎬 جستجوی فیلم",callback_data="search_movie")
    btn2 = telebot.types.InlineKeyboardButton("🏆 ۱۰ فیلم برتر",callback_data="top_movies")
    markup.add(btn1, btn2)

    bot.send_message(message.chat.id,"یکی را انتخاب کن:",reply_markup=markup)

@bot.callback_query_handler(func=lambda c:True)
def callback(call):

    if call.data == "search_movie":
        waiting_users[call.from_user.id] = True
        
        bot.send_message(call.message.chat.id,"نام فیلم را وارد کن:")

    elif call.data == "top_movies":
        bot.send_message(call.message.chat.id,"""🏆 ۱۰ فیلم برتر
1. The Shawshank Redemption
2. The Godfather
3. The Dark Knight
4. Interstellar
5. Fight Club
6. Inception
7. Forrest Gump
8. Pulp Fiction
9. Schindler's List
10. The Matrix""")
    bot.answer_callback_query(call.id)


@bot.message_handler(func=lambda m:True)
def movie(message):
    user_id = message.from_user.id

    if user_id in waiting_users:
        movie_name = message.text
        url = f"http://www.omdbapi.com/?t={movie_name}&apikey={API_KEY}"
        data = requests.get(url).json()

        if data["Response"] == "True":
            text = f"""
🎬 نام فیلم: {data['Title']}
⭐ نمره فیلم: {data['imdbRating']}
🎥 کارگردان: {data['Director']}
👥 بازیگران برتر: {data['Actors']}
🎭 ژانر: {data['Genre']}
"""

            bot.send_message(message.chat.id,text)

        else:
            bot.send_message(message.chat.id,"فیلم پیدا نشد!")

        del waiting_users[user_id]


print("Bot Started...")
bot.infinity_polling()