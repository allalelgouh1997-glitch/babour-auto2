import requests
import os
from datetime import datetime, timedelta

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = os.getenv("CHANNEL")
FOOTBALL_KEY = os.getenv("FOOTBALL_KEY")
HEADERS = {"X-Auth-Token": FOOTBALL_KEY}

def send_telegram(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={"chat_id": CHANNEL, "text": text, "parse_mode": "HTML"})

def get_matches(days=0):
    date = (datetime.now() + timedelta(days=days)).strftime("%Y-%m-%d")
    url = f"https://api.football-data.org/v4/matches?dateFrom={date}&dateTo={date}"
    try:
        r = requests.get(url, headers=HEADERS, timeout=20)
        return r.json().get("matches", []), date
    except:
        return [], date

def get_standings(comp_id):
    url = f"https://api.football-data.org/v4/competitions/{comp_id}/standings"
    try:
        r = requests.get(url, headers=HEADERS, timeout=20)
        table = r.json().get("standings", [])[0].get("table", [])
        d = {}
        for t in table:
            d[t["team"]["id"]] = {"pos": t["position"], "points": t["points"], "form": t.get("form","")}
        return d
    except:
        return {}

def predict_score(match, standings):
    home = match["homeTeam"]
    away = match["awayTeam"]
    h = standings.get(home["id"], {"points":20, "form":""})
    a = standings.get(away["id"], {"points":20, "form":""})
    h_wins = h["form"].count("W")
    a_wins = a["form"].count("W")
    diff = h["points"] - a["points"]

    # معادلة السكور
    home_goals = 1.5 + (h_wins * 0.3) + (diff * 0.05)
    away_goals = 1.0 + (a_wins * 0.3) - (diff * 0.05)

    # مانخليوش السكور سالب ولا كبير بزاف
    home_goals = max(0, min(4, round(home_goals)))
    away_goals = max(0, min(3, round(away_goals)))

    if home_goals > away_goals:
        win = f"{home['name']} يربح"
    elif away_goals > home_goals:
        win = f"{away['name']} يربح"
    else:
        win = "تعادل"

    return home_goals, away_goals, win

def run():
    matches, date = get_matches(0)
    label = "اليوم"
    if not matches:
        matches, date = get_matches(1)
        label = "غدا"
    if not matches:
        matches, date = get_matches(2)
        label = "بعد غدا"
    if not matches:
        send_telegram("⚽ <b>توقعات بابور</b>\n\nماكاينش ماتشات هاد 3 أيام")
        return

    text = f"🔥 <b>توقعات سكورات بابور - {label} ({date})</b>\n\n"
    cache = {}
    for m in matches[:8]:
        comp_id = m["competition"]["id"]
        if comp_id not in cache:
            cache[comp_id] = get_standings(comp_id)
        hg, ag, win = predict_score(m, cache[comp_id])
        text += f"🏆 {m['competition']['name']}\n⚽ {m['homeTeam']['name']} {hg} - {ag} {m['awayTeam']['name']}\n🎯 توقع: {win}\n\n"
    text += "⚠️ هادو توقعات بالتحليل، ماشي مضمونة 100%"
    send_telegram(text)

if __name__ == "__main__":
    run()
