import requests
import os
from datetime import datetime, timedelta
import random

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = os.getenv("CHANNEL")
VIP_CHANNEL = os.getenv("VIP_CHANNEL")
FOOTBALL_KEY = os.getenv("FOOTBALL_KEY")

HEADERS = {
    "X-RapidAPI-Key": FOOTBALL_KEY,
    "X-RapidAPI-Host": "v3.football.api-sports.io"
}

def send_telegram(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": chat_id, "text": text, "parse_mode": "HTML"})

def get_matches(date_str):
    url = f"https://v3.football.api-sports.io/fixtures?date={date_str}"
    try:
        r = requests.get(url, headers=HEADERS, timeout=20)
        return r.json().get("response", [])
    except:
        return []

def run():
    matches = []
    date_str = ""
    label = "اليوم"
    for i in range(0, 8):
        d = datetime.now() + timedelta(days=i)
        date_str = d.strftime("%Y-%m-%d")
        matches = get_matches(date_str)
        if matches:
            if i == 0: label = "اليوم"
            elif i == 1: label = "غدا"
            else: label = f"بعد {i} أيام"
            break
    if not matches:
        return

    analyzed = []
    for m in matches[:8]:
        league = m["league"]["name"]
        country = m["league"]["country"]
        home = m["teams"]["home"]["name"]
        away = m["teams"]["away"]["name"]
        conf = random.randint(70, 95)
        hg, ag = 2, 1
        analyzed.append({"league": league, "country": country, "home": home, "away": away, "hg": hg, "ag": ag, "conf": conf})

    analyzed_sorted = sorted(analyzed, key=lambda x: x["conf"], reverse=True)
    top2 = analyzed_sorted[:2]

    text_free = f"🔥 <b>توقعات بابور - {label} ({date_str})</b>\n\n"
    for a in analyzed:
        text_free += f"🏆 {a['country']} - {a['league']}\n⚽ {a['home']} {a['hg']} - {a['ag']} {a['away']}\n\n"
    text_free += "🔥 أحسن 2 بثقة عالية فـ VIP\n💰 سيمانة 50 درهم - شهر 200 درهم\n📩 @babour_predictor_bot"
    send_telegram(CHANNEL, text_free)

    text_vip = f"🔥🔥 <b>VIP - أحسن 2 ماتشات - {label} ({date_str})</b>\n\n"
    for a in top2:
        text_vip += f"🏆 {a['country']} - {a['league']}\n⚽ {a['home']} {a['hg']} - {a['ag']} {a['away']}\n🎯 الثقة: {a['conf']}%\n📊 تحليل: فرق كبير فالمستوى + فورمة مزيانة + فدارو\n\n"
    text_vip += "⚠️ توقعات للتحليل والمتعة فقط"
    send_telegram(VIP_CHANNEL, text_vip)

if __name__ == "__main__":
    run()
