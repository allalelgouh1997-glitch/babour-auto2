import requests
import os
from datetime import datetime

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = os.getenv("CHANNEL")
FOOTBALL_KEY = os.getenv("FOOTBALL_KEY")

def send_telegram(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHANNEL, "text": text, "parse_mode": "HTML"})

def get_matches():
    today = datetime.now().strftime("%Y-%m-%d")
    url = f"https://api.football-data.org/v4/matches?dateFrom={today}&dateTo={today}"
    headers = {"X-Auth-Token": FOOTBALL_KEY}
    try:
        r = requests.get(url, headers=headers, timeout=20)
        return r.json().get("matches", [])
    except:
        return []

def run():
    matches = get_matches()
    if not matches:
        send_telegram("⚽ <b>توقعات بابور - اليوم</b>\n\nماكاينش ماتشات كبار اليوم، نتلاقاو غدا مع 10:00 🔥")
        return
    text = "🔥 <b>توقعات بابور - توقعات اليوم</b>\n\n"
    for m in matches[:8]:
        home = m["homeTeam"]["name"]
        away = m["awayTeam"]["name"]
        comp = m["competition"]["name"]
        text += f"🏆 {comp}\n⚽ {home} vs {away}\n🎯 توقع: أكثر من 1.5 هدف + الفريق المضيف مايخسرش\n\n"
    text += "✅ حظ موفق، نتلاقاو غدا مع 10:00"
    send_telegram(text)

if __name__ == "__main__":
    run()
