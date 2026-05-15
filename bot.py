import telebot
from telebot import types
import openpyxl
import random
from telebot.apihelper import ApiException
import time

# Инициализация бота
bot = telebot.TeleBot("YOUR TOKEN BOT TG")

# Основное меню
main_menu = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
key_random = types.KeyboardButton("🎰случайный фильм")
key_menu = types.KeyboardButton("📒главное меню")
main_menu.add(key_random, key_menu)

# Меню опций
option_menu = types.InlineKeyboardMarkup()
key_install = types.InlineKeyboardButton(text="скачать видео по ссылке", callback_data="install")
key_junr = types.InlineKeyboardButton(text="фильм по жанрам", callback_data="junr")
option_menu.add(key_install, key_junr)

# Меню жанров
junr_menu = types.InlineKeyboardMarkup()
key_boevik = types.InlineKeyboardButton(text="🔫боевик", callback_data="boevik")
key_warior = types.InlineKeyboardButton(text="⚔️война", callback_data="warior")
key_detektiv = types.InlineKeyboardButton(text="🕵️‍♂️детектив", callback_data="detektiv")
key_drama = types.InlineKeyboardButton(text="🎭драма", callback_data="drama")
key_history = types.InlineKeyboardButton(text="🏛️история", callback_data="history")
key_comedy = types.InlineKeyboardButton(text="😂комедия", callback_data="comedy")
key_mult = types.InlineKeyboardButton(text="🧸мультфильм", callback_data="mult")
key_advent = types.InlineKeyboardButton(text="🗺️приключения", callback_data="advent")
key_sport = types.InlineKeyboardButton(text="⚽спорт", callback_data="sport")
key_horror = types.InlineKeyboardButton(text="👻ужастик", callback_data="horror")
key_fantas = types.InlineKeyboardButton(text="🚀фантастика", callback_data="fantas")
key_zombi = types.InlineKeyboardButton(text="🧟зомби", callback_data="zombi")
key_bio = types.InlineKeyboardButton(text="биография", callback_data="bio")
key_kriminal = types.InlineKeyboardButton(text="криминал", callback_data="kriminal")
junr_menu.add(key_advent, key_boevik)
junr_menu.add(key_comedy, key_detektiv)
junr_menu.add(key_warior, key_drama)
junr_menu.add(key_history, key_mult)
junr_menu.add(key_sport, key_horror)
junr_menu.add(key_fantas, key_zombi)
junr_menu.add(key_bio, key_kriminal)

def get_repeat_junr_markup(genre):
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton(text="🔄 Повторить", callback_data=f"repeat_{genre}"))
    return markup

def safe_send_message(chat_id, text, reply_markup=None):
    try:
        bot.send_message(chat_id, text, reply_markup=reply_markup)
    except ApiException as e:
        if "bot was blocked by the user" in str(e).lower():
            print(f"Пользователь {chat_id} заблокировал бота")
        else:
            print(f"Ошибка при отправке сообщения: {e}")
    except Exception as e:
        print(f"Неизвестная ошибка: {e}")

def send_random_film(chat_id, file_name=None, genre=None):
    try:
        if file_name:
            book = openpyxl.open(file_name, read_only=True)
            sheet = book.active
            random_row = random.randint(1, sheet.max_row)
            name = sheet[random_row][1].value
            link = sheet[random_row][2].value
            plot = sheet[random_row][3].value
            text = f"Случайный фильм ({genre}): {name}\nСсылка: {link}\n\nСюжет: {plot}"
            safe_send_message(chat_id, text, reply_markup=get_repeat_junr_markup(genre))
        else:
            book = openpyxl.open("фильмы.xlsx", read_only=True)
            sheet = book.active
            random_row = random.randint(1, sheet.max_row)
            name = sheet[random_row][0].value
            link = sheet[random_row][1].value
            plot = sheet[random_row][2].value
            text = f"Случайный фильм: {name}\nСсылка: {link}\n\nСюжет: {plot}"
            safe_send_message(chat_id, text)
    except Exception as e:
        print(f"Ошибка при выборе фильма: {e}")
        safe_send_message(chat_id, "Произошла ошибка при выборе фильма. Попробуйте позже.")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    safe_send_message(
        message.chat.id,
        "Добро пожаловать в нашего бота\n"
        "в данном боте вы сможете выбрать случайный фильм и также\n"
        "скачать любое видео по ссылке",
        reply_markup=main_menu
    )

@bot.message_handler(func=lambda message: True)
def handle_all_message(message):
    try:
        if message.text == "🎰случайный фильм":
            send_random_film(message.chat.id)
        elif message.text == "📒главное меню":
            safe_send_message(message.chat.id, "главное меню", reply_markup=option_menu)
    except Exception as e:
        print(f"Ошибка обработки сообщения: {e}")

@bot.callback_query_handler(func=lambda call: True)
def handle_callback(call):
    try:
        junr_files = {
            "boevik": ("боевик.xlsx", "боевик"),
            "warior": ("война.xlsx", "война"),
            "detektiv": ("детектив.xlsx", "детектив"),
            "drama": ("драма.xlsx", "драма"),
            "history": ("исторический.xlsx", "история"),
            "comedy": ("комедия.xlsx", "комедия"),
            "mult": ("мультфильм.xlsx", "мультфильм"),
            "advent": ("приключения.xlsx", "приключения"),
            "sport": ("спорт.xlsx", "спорт"),
            "horror": ("ужасы.xlsx", "ужасы"),
            "fantas": ("фантастика.xlsx", "фантастика"),
            "zombi": ("зомби.xlsx", "зомби"),
            "bio": ("биография.xlsx", "биография"),
            "kriminal": ("криминал.xlsx", "криминал")
        }
        
        if call.data == "junr":  
            safe_send_message(call.message.chat.id, "выбери жанр", reply_markup=junr_menu)
        elif call.data == "install":
            safe_send_message(call.message.chat.id, "Данная функция в разработке\nПриносим свои извинения🥺")
        elif call.data.startswith("repeat_"):
            genre = call.data.replace("repeat_", "")
            for key, value in junr_files.items():
                if value[1] == genre:
                    send_random_film(call.message.chat.id, value[0], genre)
                    break
        elif call.data in junr_files:
            file_name, genre = junr_files[call.data]
            send_random_film(call.message.chat.id, file_name, genre)
    except Exception as e:
        print(f"Ошибка обработки callback: {e}")

if __name__ == '__main__':
    while True:
        try:
            print("Бот запущен...")
            bot.polling(none_stop=True)
        except Exception as e:
            print(f"Ошибка в работе бота: {e}")
            print("Перезапуск через 5 секунд...")
            time.sleep(5)