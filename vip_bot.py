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
        bot.send_message(u.message.chat.id, f"🔥 مرحبا بيك فـ Babour VIP\n\n⚽ أحسن 2 ماتشات كل نهار\n🎯 سكور بالضبط\n\n💰 باش تشترك:\nسيمانة - 50 درهم\nشهر - 200 درهم\n\nصيفط الفلوس لهاد RIB:\nRIB: {RIB}\nالسمية: {NOM}\nالبنك: بريد بنك\n\nمن بعد صيفط صورة التحويل هنا 📸\nوغادي نعطيوك رابط VIP")
    if u.message and u.message.photo:
        markup = InlineKeyboardMarkup()
        markup.add(InlineKeyboardButton("✅ قبل", callback_data=f"accept_{u.message.from_user.id}"))
        markup.add(InlineKeyboardButton("❌ رفض", callback_data=f"reject_{u.message.from_user.id}"))
        bot.forward_message(ADMIN_ID, u.message.chat.id, u.message.message_id)
        bot.send_message(ADMIN_ID, f"واحد صيفط صورة التحويل: {u.message.from_user.first_name}", reply_markup=markup)
        bot.send_message(u.message.chat.id, "✅ وصلاتنا الصورة، كنتسناو التأكيد")
    if u.callback_query:
        data = u.callback_query.data
        if data.startswith("accept_"):
            user_id = data.split("_")[1]
            bot.send_message(user_id, f"🎉 مبروك! تم قبول الاشتراك\n\nهاهو رابط VIP:\n{VIP_LINK}")
        if data.startswith("reject_"):
            user_id = data.split("_")[1]
            bot.send_message(user_id, "❌ التحويل ماتقبلش")

print("VIP check done")
