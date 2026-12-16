import telebot, os
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 7198631531
RIB = os.getenv("RIB")
NOM = "ALLAL EL GOUH"
VIP_LINK = "https://t.me/+lkJ-FGF84m44Nzdk"

bot = telebot.TeleBot(BOT_TOKEN)
updates = bot.get_updates(offset=-10, timeout=10)
for u in updates:
    if u.message and u.message.text == "/start":
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("💰 اشترك سيمانة - 50 درهم", callback_data="week"))
        markup.add(InlineKeyboardButton("🔥 اشترك شهر - 200 درهم", callback_data="month"))
        bot.send_message(u.message.chat.id, "🔥 مرحبا بيك فـ Babour VIP\n\n⚽ أحسن 2 ماتشات كل نهار\n\nختار الاشتراك:", reply_markup=markup)
    if u.message and u.message.photo:
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("✅ قبل", callback_data=f"accept_{u.message.from_user.id}"))
        markup.add(InlineKeyboardButton("❌ رفض", callback_data=f"reject_{u.message.from_user.id}"))
        bot.forward_message(ADMIN_ID, u.message.chat.id, u.message.message_id)
        bot.send_message(ADMIN_ID, f"واحد صيفط صورة التحويل: {u.message.from_user.first_name}", reply_markup=markup)
        bot.send_message(u.message.chat.id, "✅ وصلاتنا الصورة، كنتسناو التأكيد")
    if u.callback_query:
        data = u.callback_query.data
        chat_id = u.callback_query.message.chat.id
        if data in ["week", "month"]:
            prix = "50 درهم - سيمانة" if data == "week" else "200 درهم - شهر"
            bot.send_message(chat_id, f"💰 باش تشترك ({prix}):\n\nRIB: {RIB}\nالسمية: {NOM}\nالبنك: بريد بنك\n\nمن بعد صيفط صورة التحويل هنا 📸")
        if data.startswith("accept_"):
            user_id = data.split("_")[1]
            bot.send_message(user_id, f"🎉 مبروك! تم قبول الاشتراك\n\nهاهو رابط VIP:\n{VIP_LINK}")
        if data.startswith("reject_"):
            user_id = data.split("_")[1]
            bot.send_message(user_id, "❌ التحويل ماتقبلش")

print("VIP check done")
