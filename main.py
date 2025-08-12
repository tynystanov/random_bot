import telebot
from telebot import types
from config import TOKEN
from logic import variant_game

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    buttons = ['1️⃣', '2️⃣', '3️⃣', '4️⃣', '5️⃣', 'отмена']
    markup.add(*[types.KeyboardButton(btn) for btn in buttons])
    bot.send_message(message.chat.id, "Давай сыграем в игру 'Угадай число'. Выбери число от 1 до 5:", reply_markup=markup)

@bot.message_handler(content_types=['text'])
def game(message):
    text = message.text
    emoji_to_number = {
        '1️⃣': 1,
        '2️⃣': 2,
        '3️⃣': 3,
        '4️⃣': 4,
        '5️⃣': 5
    }

    if text == 'отмена':
        bot.send_message(message.chat.id, "Спасибо за игру! 👋")
        return
    elif text in emoji_to_number:
        user_choice = emoji_to_number[text]
        result = variant_game(user_choice)
        bot.send_message(message.chat.id, result)
    else:
        bot.send_message(message.chat.id, "Пожалуйста, выбери число от 1 до 5 или нажми 'отмена'.")

if __name__ == '__main__':
    print("Бот запущен...")
    try:
        bot.polling(non_stop=True)
    except Exception as e:
        print(f"Ошибка при запуске: {e}")