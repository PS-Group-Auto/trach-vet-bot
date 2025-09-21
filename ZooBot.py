from telebot import TeleBot, types
import os
import time

# --- Токен через змінну середовища ---
TOKEN = TOKEN = "8333989539:AAGZ0TTkL7yDi3VFRZD2qnKp_f0Sn-xo1S4"
bot = TeleBot(TOKEN)

# --- Головне меню ---
def main_menu():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Інформація про нас", callback_data="about"))
    markup.add(types.InlineKeyboardButton("Лікувальна косметика", callback_data="cosmetics"))
    markup.add(types.InlineKeyboardButton("Ветеринарна дієта", callback_data="diet"))
    markup.add(types.InlineKeyboardButton("Паразити", callback_data="parasites"))
    markup.add(types.InlineKeyboardButton("Додаткові матеріали", callback_data="materials"))
    return markup

# --- Підменю косметики ---
def cosmetics_menu():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Для котів", callback_data="cos_cats"))
    markup.add(types.InlineKeyboardButton("Для собак", callback_data="cos_dogs"))
    markup.add(types.InlineKeyboardButton("Для птахів", callback_data="cos_birds"))
    markup.add(types.InlineKeyboardButton("⬅️ Назад до головного меню", callback_data="back_main"))
    return markup

# --- Підменю дієти ---
def diet_menu():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("Для котів", callback_data="diet_cats"))
    markup.add(types.InlineKeyboardButton("Для собак", callback_data="diet_dogs"))
    markup.add(types.InlineKeyboardButton("⬅️ Назад до головного меню", callback_data="back_main"))
    return markup

# --- Команда /start ---
@bot.message_handler(commands=['start'])
def start(message):
    try:
        bot.delete_message(message.chat.id, message.message_id)
    except Exception as e:
        print(f"⚠️ Не вдалося видалити /start: {e}")

    try:
        with open("trach_logo.jpg", "rb") as photo:
            bot.send_photo(message.chat.id, photo)
    except Exception as e:
        print(f"⚠️ Не вдалося надіслати логотип: {e}")

    bot.send_message(
        message.chat.id,
        "🐾 Trach VET shop — магазин, де цінність переважає ціну. Оберіть розділ нижче:",
        reply_markup=main_menu()
    )

# --- Блокування текстових повідомлень без відповіді ---
@bot.message_handler(func=lambda message: True)
def block_text(message):
    try:
        bot.delete_message(message.chat.id, message.message_id)
    except Exception as e:
        print(f"⚠️ Не вдалося видалити повідомлення: {e}")

# --- Обробка кнопок ---
@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):
    if call.data == "about":
        text = (
            "«Trach VET» — це професійна ветеринарна допомога, рівень якої відповідає високим сучасним стандартам. "
            "Фахівці працюють з домашніми та свійськими тваринами. Послуги надають ветеринарні лікарі: дерматолог, нефролог, гастроентеролог.\n\n"
            "Пропонується можливість виїзду лікаря на дім.\n\n"
            "«Trach VET» успішно та ефективно працює, щоб допомогти вам повноцінно та комплексно дбати про ваших тварин, "
            "запобігати розвиткові захворювань та забезпечувати якісне харчування.\n\n"
            "Здійснюється продаж кормів для тварин, а також надаються фахові послуги підбору корму та харчування від марки «Farmina».\n\n"
            "Пропонуються тільки сертифіковані препарати, які пройшли перевірку та відповідають нормам і стандартам якості та безпеки. "
            "Лікар також проводить консультації телефоном.\n\n"
            "«Trach VET» пропонує широкий асортимент:\n• ліків для тварин\n• кормів\n• засобів захисту та догляду\n• аксесуарів\n• комбікорму для птиці."
        )
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅️ Назад до головного меню", callback_data="back_main"))
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=markup)

    elif call.data == "cosmetics":
        bot.edit_message_text("🧴 Оберіть категорію лікувальної косметики:", call.message.chat.id, call.message.message_id,
                              reply_markup=cosmetics_menu())

    elif call.data in ["cos_cats", "cos_dogs", "cos_birds"]:
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅️ Назад до косметики", callback_data="cosmetics"))
        markup.add(types.InlineKeyboardButton("⬅️ Головне меню", callback_data="back_main"))
        bot.edit_message_text("Привіт 👋", call.message.chat.id, call.message.message_id, reply_markup=markup)

    elif call.data == "diet":
        bot.edit_message_text("🥗 Оберіть категорію ветеринарної дієти:", call.message.chat.id, call.message.message_id,
                              reply_markup=diet_menu())

    elif call.data in ["diet_cats", "diet_dogs"]:
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅️ Назад до дієти", callback_data="diet"))
        markup.add(types.InlineKeyboardButton("⬅️ Головне меню", callback_data="back_main"))
        bot.edit_message_text("Пока 👋", call.message.chat.id, call.message.message_id, reply_markup=markup)

    elif call.data == "parasites":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅️ Назад до головного меню", callback_data="back_main"))
        bot.edit_message_text("🦟 Проблеми з паразитами можуть бути серйозними. Яка тварина вас цікавить?",
                              call.message.chat.id, call.message.message_id, reply_markup=markup)

    elif call.data == "materials":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("⬅️ Назад до головного меню", callback_data="back_main"))
        bot.edit_message_text("🎥 Відео", call.message.chat.id, call.message.message_id, reply_markup=markup)

    elif call.data == "back_main":
        bot.edit_message_text("🐾 Trach VET shop — магазин, де цінність переважає ціну. Оберіть розділ нижче:",
                              call.message.chat.id, call.message.message_id,
                              reply_markup=main_menu())

# --- Перевірка токена + запуск ---
try:
    bot.get_me()
    print("✅ Токен валідний, бот запускається...")
    bot.polling()
except Exception as e:
    print(f"❌ Виникла помилка: {e}")
    time.sleep(10)
