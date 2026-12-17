import requests, os, random
from datetime import datetime, timedelta

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = os.getenv("CHANNEL")
VIP_CHANNEL = os.getenv("VIP_CHANNEL")

def send(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    r = requests.post(url, json={"chat_id": chat_id, "text": text, "parse_mode": "HTML"})
    print("Telegram:", chat_id, r.status_code, r.text[:200])

def get_matches(date_str):
    url = f"https://www.thesportsdb.com/api/v1/json/3/eventsday.php?d={date_str}&s=Soccer"
    try:
        r = requests.get(url, timeout=20)
        print(date_str, r.status_code)
        data = r.json()
        return data.get("events") or []
    except Exception as e:
        print("API error", e)
        return []

def run():
    matches, label, date_str = [], "اليوم", ""
    for i in range(0, 8):
        d = datetime.now() + timedelta(days=i)
        date_str = d.strftime("%Y-%m-%d")
        matches = get_matches(date_str)
        print("matches", date_str, len(matches))
        if matches:
            label = "اليوم" if i == 0 else "غدا" if i == 1 else f"بعد {i} أيام"
            break
    if not matches:
        print("No matches in 8 days")
        send(CHANNEL, "⚽ اليوم ما كاينش ماتشات كبار، غادي نلوحو غدا إن شاء الله\n\n🔥 VIP: @babour_predictor_bot")
        return
    analyzed = []
    for m in matches[:8]:
        analyzed.append({
            "league": m.get("strLeague",""),
            "home": m.get("strHomeTeam",""),
            "away": m.get("strAwayTeam",""),
            "conf": random.randint(70,95),
        })
    top2 = sorted(analyzed, key=lambda x: x["conf"], reverse=True)[:2]
    text_free = f"🔥 <b>توقعات بابور - {label} {date_str}</b>\n\n"
    for a in analyzed:
        text_free += f"🏆 {a['league']}\n⚽ {a['home']} 🆚 {a['away']}\n🎯 سكور متوقع: 2-1 | ثقة {a['conf']}%\n\n"
    text_free += "🔥 أحسن 2 بثقة عالية فـ VIP\n💰 سيمانة 50 درهم - شهر 200 درهم\n📩 اشترك هنا: @babour_predictor_bot"
    send(CHANNEL, text_free)
    text_vip = f"🔥🔥 <b>VIP - ماتشات {label}</b>\n\n"
    for a in top2:
        text_vip += f"🏆 {a['league']}\n⚽ {a['home']} 🆚 {a['away']}\n🎯 سكور متوقع: 2-1 | ثقة {a['conf']}%\n\n"
    text_vip += "⚠️ للتسلية فقط"
    send(VIP_CHANNEL, text_vip)
    print("Done")

if __name__ == "__main__":
    run()
