import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 7198631531
RIB = os.getenv("RIB")
NOM = "ALLAL EL GOUH"
VIP_LINK = "https://t.me/+lkJ-FGF84m44Nzdk"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("💰 اشترك سيمانة - 50 درهم", callback_data="week"))
    markup.add(InlineKeyboardButton("🔥 اشترك شهر - 200 درهم", callback_data="month"))
    bot.send_message(m.chat.id, "🔥 مرحبا بيك فـ Babour VIP\n\n⚽ أحسن 2 ماتشات كل نهار\n🎯 سكور بالضبط + ثقة عالية\n\nختار الاشتراك:", reply_markup=markup)

@bot.callback_query_handler(func=lambda c: c.data in ["week", "month"])
def handle(c):
    prix = "50 درهم - سيمانة" if c.data == "week" else "200 درهم - شهر"
    bot.send_message(c.message.chat.id, f"💰 باش تشترك ({prix}):\n\nصيفط الفلوس لهاد RIB:\nRIB: {RIB}\nالسمية: {NOM}\nالبنك: بريد بنك\n\nمن بعد صيفط ليا صورة التحويل هنا 📸")

@bot.message_handler(content_types=['photo'])
def photo(m):
    markup = InlineKeyboardMarkup()
    markup.add(InlineKeyboardButton("✅ قبل", callback_data=f"accept_{m.from_user.id}"))
    markup.add(InlineKeyboardButton("❌ رفض", callback_data=f"reject_{m.from_user.id}"))
    bot.forward_message(ADMIN_ID, m.chat.id, m.message_id)
    bot.send_message(ADMIN_ID, f"واحد صيفط صورة التحويل\nالسمية: {m.from_user.first_name}", reply_markup=markup)
    bot.send_message(m.chat.id, "✅ وصلاتنا الصورة، كنتسناو التأكيد")

@bot.callback_query_handler(func=lambda c: c.data.startswith("accept_"))
def accept(c):
    user_id = c.data.split("_")[1]
    bot.send_message(user_id, f"🎉 مبروك! تم قبول الاشتراك\n\nهاهو رابط VIP:\n{VIP_LINK}")
    bot.send_message(c.message.chat.id, "✅ صيفطنا ليه الرابط")

@bot.callback_query_handler(func=lambda c: c.data.startswith("reject_"))
def reject(c):
    user_id = c.data.split("_")[1]
    bot.send_message(user_id, "❌ التحويل ماتقبلش، عافاك صيفط صورة واضحة")

print("Bot VIP khdam...")
bot.polling()
