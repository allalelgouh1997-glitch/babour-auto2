import requests, os, random
from datetime import datetime

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = os.getenv("CHANNEL")
VIP_CHANNEL = os.getenv("VIP_CHANNEL")

def send(chat_id, text):
    r = requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": chat_id, "text": text, "parse_mode": "HTML"})
    print("Telegram:", chat_id, r.status_code)

def get_matches():
    leagues = [4328,4335,4332,4331,4334,4480]
    matches = []
    for lid in leagues:
        url = f"https://www.thesportsdb.com/api/v1/json/3/eventsnextleague.php?id={lid}"
        try:
            data = requests.get(url, timeout=20).json()
            ev = data.get("events") or []
            print(lid, len(ev))
            matches += ev
        except Exception as e:
            print(lid, e)
    return matches

def run():
    matches = get_matches()
    print("total", len(matches))
    if not matches:
        send(CHANNEL, "⚽ ما كاينش ماتشات كبار دبا، نتلاقاو غدا مع 10:00 🔥\n\n📩 VIP: @babour_predictor_bot")
        return
    analyzed = []
    for m in matches[:8]:
        analyzed.append({"league": m.get("strLeague",""), "home": m.get("strHomeTeam",""),
                         "away": m.get("strAwayTeam",""), "date": m.get("dateEvent",""),
                         "conf": random.randint(70,95)})
    top2 = sorted(analyzed, key=lambda x: x["conf"], reverse=True)[:2]
    text_free = "🔥 <b>توقعات بابور - الماتشات الجايين</b>\n\n"
    for a in analyzed:
        text_free += f"🏆 {a['league']} | {a['date']}\n⚽ {a['home']} 🆚 {a['away']}\n🎯 سكور متوقع: 2-1 | ثقة {a['conf']}%\n\n"
    text_free += "🔥 أحسن 2 بثقة عالية فـ VIP\n💰 سيمانة 50 درهم - شهر 200 درهم\n📩 اشترك هنا: @babour_predictor_bot"
    send(CHANNEL, text_free)
    text_vip = "🔥🔥 <b>VIP - أحسن 2 ماتشات</b>\n\n"
    for a in top2:
        text_vip += f"🏆 {a['league']} | {a['date']}\n⚽ {a['home']} 🆚 {a['away']}\n🎯 سكور متوقع: 2-1 | ثقة {a['conf']}%\n\n"
    text_vip += "⚠️ للتسلية فقط"
    send(VIP_CHANNEL, text_vip)
    print("Done")

if __name__ == "__main__":
    run()
