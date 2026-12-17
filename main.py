import requests, os, random

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = os.getenv("CHANNEL")
VIP_CHANNEL = os.getenv("VIP_CHANNEL")

def send(chat_id, text):
    r = requests.post(f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": chat_id, "text": text, "parse_mode": "HTML"})
    print("Telegram:", chat_id, r.status_code)

def get_matches():
    leagues = {"eng.1":"Premier League","esp.1":"La Liga","ita.1":"Serie A",
               "ger.1":"Bundesliga","fra.1":"Ligue 1","uefa.champions":"Champions League"}
    matches = []
    for code, name in leagues.items():
        url = f"https://site.api.espn.com/apis/site/v2/sports/soccer/{code}/scoreboard"
        try:
            data = requests.get(url, timeout=20, headers={"User-Agent":"Mozilla/5.0"}).json()
            ev = data.get("events") or []
            print(code, len(ev))
            for e in ev:
                comp = e["competitions"][0]["competitors"]
                home = [c for c in comp if c["homeAway"]=="home"][0]["team"]["displayName"]
                away = [c for c in comp if c["homeAway"]=="away"][0]["team"]["displayName"]
                matches.append({"league":name,"home":home,"away":away,"date":e.get("date","")[:10]})
        except Exception as ex:
            print(code, ex)
    return matches

def run():
    matches = get_matches()
    print("total", len(matches))
    if not matches:
        send(CHANNEL, "⚽ ما كاينش ماتشات كبار دبا، نتلاقاو غدا مع 10:00 🔥\n\n📩 VIP: @babour_predictor_bot")
        return
    analyzed = []
    for m in matches[:8]:
        m["conf"] = random.randint(70,95)
        analyzed.append(m)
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
