"""Look and feel: CSS plus small HTML builders for the cards."""
import html
from datetime import date

CSS = """<style>
    /* Palette: teal #0f766e, blue #2563eb, sunset #f59e0b, coral #f97316, ink #12313a */
    .hero {
        padding: 28px 32px;
        border-radius: 18px;
        background: linear-gradient(120deg, #0f766e, #2563eb, #7c3aed, #0f766e);
        background-size: 300% 300%;
        animation: heroShift 12s ease infinite, fadeDown 0.7s ease both;
        color: white;
        margin-bottom: 20px;
        box-shadow: 0 10px 28px rgba(37, 99, 235, 0.25);
    }
    .hero h1 { color: white; margin: 0; padding: 0; }
    .hero p { margin: 6px 0 0; opacity: 0.92; }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #e3f4f1 0%, #e8f0fe 100%);
        border-right: 1px solid #cfe6e2;
    }

    /* Buttons */
    .stButton > button, .stDownloadButton > button {
        border-radius: 10px;
        border: 1px solid #99d5cd;
        transition: all 0.15s ease;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        border-color: #0f766e;
        color: #0f766e;
        transform: translateY(-1px);
    }
    .stButton > button[kind="primary"] {
        background: linear-gradient(120deg, #f59e0b, #f97316);
        border: none;
        color: white;
        font-weight: 600;
        box-shadow: 0 4px 12px rgba(249, 115, 22, 0.35);
    }
    .stButton > button[kind="primary"]:hover { color: white; filter: brightness(1.06); }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { gap: 6px; }
    .stTabs [data-baseweb="tab"] {
        background: #e3f4f1;
        border-radius: 10px 10px 0 0;
        padding: 8px 18px;
    }
    .stTabs [aria-selected="true"] {
        background: #0f766e;
        color: white !important;
    }
    .stTabs [aria-selected="true"] p { color: white !important; }
    .stTabs [data-baseweb="tab-highlight"] { background-color: #f59e0b; }

    /* Cards: itinerary days and metrics */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 14px;
        background: white;
        border-color: #cfe6e2;
        box-shadow: 0 2px 10px rgba(15, 118, 110, 0.08);
    }
    [data-testid="stMetric"] {
        background: white;
        border: 1px solid #cfe6e2;
        border-left: 5px solid #f59e0b;
        border-radius: 12px;
        padding: 12px 16px;
        box-shadow: 0 2px 8px rgba(15, 118, 110, 0.07);
    }
    [data-testid="stMetricValue"] { color: #0f766e; }

    /* Chat bubbles */
    [data-testid="stChatMessage"] {
        border-radius: 14px;
        padding: 12px 16px;
        background: white;
        border: 1px solid #d9ecea;
    }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
        background: #e8f0fe;
        border-color: #c7d8fb;
    }
    h2, h3, h4 { color: #0f766e; }

    /* ---------- Animations ---------- */
    @keyframes heroShift { 0% {background-position: 0% 50%;} 50% {background-position: 100% 50%;} 100% {background-position: 0% 50%;} }
    @keyframes fadeDown { from {opacity: 0; transform: translateY(-14px);} to {opacity: 1; transform: none;} }
    @keyframes fadeUp { from {opacity: 0; transform: translateY(16px);} to {opacity: 1; transform: none;} }
    @keyframes slideIn { from {opacity: 0; transform: translateX(-18px);} to {opacity: 1; transform: none;} }
    @keyframes fly { 0%,100% {transform: translate(0,0) rotate(0deg);} 50% {transform: translate(8px,-7px) rotate(-6deg);} }
    @keyframes glow { 0%,100% {box-shadow: 0 4px 12px rgba(249,115,22,0.35);} 50% {box-shadow: 0 4px 22px rgba(249,115,22,0.7);} }

    .hero .plane { display: inline-block; animation: fly 3s ease-in-out infinite; }
    [data-testid="stChatMessage"] { animation: slideIn 0.4s ease both; }
    [data-testid="stVerticalBlockBorderWrapper"] { animation: fadeUp 0.5s ease both; transition: transform 0.2s ease, box-shadow 0.2s ease; }
    [data-testid="stVerticalBlockBorderWrapper"]:hover { transform: translateY(-3px); box-shadow: 0 10px 22px rgba(15,118,110,0.16); }
    [data-testid="stMetric"] { animation: fadeUp 0.5s ease both; transition: transform 0.2s ease, box-shadow 0.2s ease; }
    [data-testid="stMetric"]:hover { transform: translateY(-4px) scale(1.02); box-shadow: 0 10px 20px rgba(245,158,11,0.25); }
    .stButton > button[kind="primary"] { animation: glow 2.4s ease-in-out infinite; }
    .stButton > button:active { transform: scale(0.96); }
    .stTabs [data-baseweb="tab"] { transition: background 0.25s ease, color 0.25s ease, transform 0.2s ease; }
    .stTabs [data-baseweb="tab"]:hover { transform: translateY(-2px); }
    .stTabs [data-baseweb="tab-panel"] { animation: fadeUp 0.45s ease both; }
    [data-testid="stSidebar"] .stButton { animation: slideIn 0.4s ease both; }

    @media (prefers-reduced-motion: reduce) {
        * { animation: none !important; transition: none !important; }
    }

/* ---------- Itinerary timeline ---------- */
.trip-stats { display: flex; gap: 12px; flex-wrap: wrap; margin: 8px 0 18px; }
.stat-pill { background: white; border: 1px solid #cfe6e2; border-radius: 999px; padding: 8px 16px;
  font-weight: 600; color: #12313a; animation: popIn 0.5s cubic-bezier(.2,1.4,.4,1) both; }
.stat-pill b { color: #f97316; }
.timeline { position: relative; margin-left: 22px; padding-left: 34px; border-left: 3px dashed #99d5cd; }
.day-card { position: relative; background: white; border: 1px solid #cfe6e2; border-radius: 18px;
  padding: 18px 20px 14px; margin-bottom: 22px; box-shadow: 0 4px 16px rgba(15,118,110,0.09);
  animation: fadeUp 0.6s ease both; transition: transform .25s ease, box-shadow .25s ease; }
.day-card:hover { transform: translateX(6px); box-shadow: 0 12px 28px rgba(37,99,235,0.18); }
.day-badge { position: absolute; left: -63px; top: 14px; width: 44px; height: 44px; border-radius: 50%;
  background: linear-gradient(135deg, #f59e0b, #f97316); color: white; font-weight: 800; font-size: 1.15rem;
  display: flex; align-items: center; justify-content: center; border: 4px solid #f5fbfa;
  box-shadow: 0 0 0 0 rgba(249,115,22,0.5); animation: ping 2.6s ease-out infinite; }
.day-title { font-size: 1.2rem; font-weight: 700; color: #0f766e; margin-bottom: 10px; }
.slot { display: flex; gap: 12px; align-items: flex-start; padding: 9px 12px; margin: 6px 0;
  border-radius: 12px; border-left: 4px solid; transition: transform .2s ease; }
.slot:hover { transform: scale(1.012); }
.slot .ico { font-size: 1.4rem; line-height: 1.2; }
.slot .lbl { font-size: .72rem; text-transform: uppercase; letter-spacing: .08em; font-weight: 700; opacity: .7; }
.slot .txt { color: #12313a; }
.slot.morning { background: #fff7e0; border-color: #f59e0b; }
.slot.afternoon { background: #e6f4ff; border-color: #2563eb; }
.slot.evening { background: #efe9ff; border-color: #7c3aed; }
.slot.food { background: #ffece3; border-color: #f97316; }
.chips { margin-top: 10px; display: flex; flex-wrap: wrap; gap: 8px; }
.chip { background: #e3f4f1; color: #0f766e; border-radius: 999px; padding: 4px 12px; font-size: .85rem;
  font-weight: 600; border: 1px solid #99d5cd; transition: all .2s ease; }
.chip:hover { background: #0f766e; color: white; transform: translateY(-2px) rotate(-1.5deg); }

/* ---------- Budget ---------- */
.budget-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 14px; margin: 10px 0; }
.budget-card { background: white; border: 1px solid #cfe6e2; border-radius: 16px; padding: 16px;
  animation: popIn .55s cubic-bezier(.2,1.4,.4,1) both; transition: transform .25s ease, box-shadow .25s ease; }
.budget-card:hover { transform: translateY(-6px) rotate(-1deg); box-shadow: 0 14px 26px rgba(245,158,11,0.25); }
.budget-card .ico { font-size: 1.8rem; display: inline-block; animation: bob 3s ease-in-out infinite; }
.budget-card .name { font-weight: 700; color: #12313a; margin-top: 4px; }
.budget-card .amt { font-size: 1.5rem; font-weight: 800; color: #0f766e; }
.bar { height: 8px; background: #e3f4f1; border-radius: 99px; overflow: hidden; margin-top: 8px; }
.bar > span { display: block; height: 100%; border-radius: 99px; background: linear-gradient(90deg, #0f766e, #f59e0b);
  transform-origin: left; animation: grow 1.2s ease both .3s; }
.total-banner { margin-top: 14px; padding: 14px 20px; border-radius: 16px; color: white; font-weight: 700;
  background: linear-gradient(120deg, #f59e0b, #f97316, #ec4899); background-size: 200% 200%;
  animation: heroShift 6s ease infinite; display: flex; justify-content: space-between; flex-wrap: wrap; }

/* ---------- Weather ---------- */
.wx-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(130px, 1fr)); gap: 14px; margin: 10px 0 18px; }
.wx-card { position: relative; overflow: hidden; border-radius: 20px; padding: 16px 14px; color: white; text-align: center;
  animation: popIn .6s cubic-bezier(.2,1.4,.4,1) both; transition: transform .3s ease, box-shadow .3s ease;
  box-shadow: 0 8px 20px rgba(0,0,0,0.12); }
.wx-card:hover { transform: translateY(-8px) scale(1.04); box-shadow: 0 18px 32px rgba(0,0,0,0.22); }
.wx-card::after { content: ""; position: absolute; top: -50%; left: -60%; width: 40%; height: 200%;
  background: rgba(255,255,255,0.22); transform: rotate(20deg); animation: shine 5s ease-in-out infinite; }
.wx-cool { background: linear-gradient(160deg, #38bdf8, #2563eb); }
.wx-mild { background: linear-gradient(160deg, #34d399, #0f766e); }
.wx-warm { background: linear-gradient(160deg, #fbbf24, #f97316); }
.wx-hot { background: linear-gradient(160deg, #fb923c, #dc2626); }
.wx-rain { background: linear-gradient(160deg, #64748b, #1e3a8a); }
.wx-day { font-weight: 700; letter-spacing: .05em; }
.wx-date { font-size: .78rem; opacity: .85; }
.wx-icon { font-size: 2.6rem; margin: 6px 0; display: inline-block; animation: bob 3.2s ease-in-out infinite; }
.wx-temp { font-size: 1.6rem; font-weight: 800; }
.wx-low { font-size: .85rem; opacity: .9; }
.wx-rainbar { height: 6px; background: rgba(255,255,255,0.3); border-radius: 99px; margin-top: 10px; overflow: hidden; }
.wx-rainbar > span { display: block; height: 100%; background: white; border-radius: 99px; transform-origin: left; animation: grow 1.2s ease both .4s; }
.wx-rainlbl { font-size: .75rem; margin-top: 4px; opacity: .95; }

/* ---------- Welcome / empty state ---------- */
.welcome { text-align: center; padding: 26px 10px; animation: fadeUp .7s ease both; }
.welcome .big { font-size: 3.2rem; display: inline-block; animation: fly 3s ease-in-out infinite; }
.welcome h3 { margin: 6px 0 4px; }
.welcome p { color: #4b6670; }

@keyframes popIn { from {opacity: 0; transform: scale(.85) translateY(14px);} to {opacity: 1; transform: none;} }
@keyframes ping { 0% {box-shadow: 0 0 0 0 rgba(249,115,22,0.55);} 70%,100% {box-shadow: 0 0 0 14px rgba(249,115,22,0);} }
@keyframes bob { 0%,100% {transform: translateY(0);} 50% {transform: translateY(-5px);} }
@keyframes grow { from {transform: scaleX(0);} to {transform: scaleX(1);} }
@keyframes shine { 0%,60% {left: -60%;} 100% {left: 140%;} }
</style>"""

HERO = """
<div class="hero">
<h1><span class="plane">✈️</span> TravelBuddy AI</h1>
<p>Your multi-agent trip planner: places, food, weather, budget and maps.</p>
</div>
"""

WELCOME = """
<div class="welcome">
<div class="big">🧳</div>
<h3>Where to next?</h3>
<p>Type a destination in the sidebar, then tap a quick button or ask me anything.</p>
</div>
"""


def esc(value):
    return html.escape(str(value))


def stats_html(plan):
    places = {p for day in plan["days"] for p in day["places"]}
    total = sum(plan["budget"].values())
    items = [
        ("📍", plan["destination"]),
        ("📅", f"<b>{len(plan['days'])}</b> days"),
        ("🏛️", f"<b>{len(places)}</b> places"),
        ("💰", f"<b>₹{total:,}</b> est."),
    ]
    pills = "".join(
        f'<div class="stat-pill" style="animation-delay:{i * 0.1}s">{icon} {text if icon != "📍" else esc(text)}</div>'
        for i, (icon, text) in enumerate(items)
    )
    return f'<div class="trip-stats">{pills}</div>'


def itinerary_html(plan):
    cards = []
    for i, day in enumerate(plan["days"]):
        slots = [
            ("morning", "🌅", "Morning", day["morning"]),
            ("afternoon", "☀️", "Afternoon", day["afternoon"]),
            ("evening", "🌙", "Evening", day["evening"]),
            ("food", "🍽️", "Food", day["food"]),
        ]
        rows = "".join(
            f'<div class="slot {css}"><span class="ico">{icon}</span>'
            f'<div><div class="lbl">{label}</div><div class="txt">{esc(text)}</div></div></div>'
            for css, icon, label, text in slots
        )
        chips = "".join(f'<span class="chip">📍 {esc(p)}</span>' for p in day["places"])
        cards.append(
            f'<div class="day-card" style="animation-delay:{i * 0.15}s">'
            f'<div class="day-badge">{esc(day["day"])}</div>'
            f'<div class="day-title">{esc(day["title"])}</div>{rows}'
            f'<div class="chips">{chips}</div></div>'
        )
    return f'<div class="timeline">{"".join(cards)}</div>'


BUDGET_ICONS = {"stay": "🏨", "food": "🍜", "transport": "🚌", "activities": "🎟️"}


def budget_html(costs):
    total = sum(costs.values()) or 1
    cards = []
    for i, (name, amount) in enumerate(costs.items()):
        pct = round(amount / total * 100)
        cards.append(
            f'<div class="budget-card" style="animation-delay:{i * 0.12}s">'
            f'<span class="ico">{BUDGET_ICONS.get(name, "💸")}</span>'
            f'<div class="name">{esc(name.title())}</div>'
            f'<div class="amt">₹{amount:,}</div>'
            f'<div class="bar"><span style="width:{pct}%"></span></div>'
            f'<div style="font-size:.78rem;opacity:.7;margin-top:4px">{pct}% of trip</div></div>'
        )
    banner = (
        f'<div class="total-banner"><span>Total per person</span><span>₹{total:,}</span></div>'
    )
    return f'<div class="budget-grid">{"".join(cards)}</div>{banner}'


def weather_style(high, rain):
    if rain >= 60:
        return "wx-rain", "🌧️"
    if rain >= 30:
        return "wx-cool", "⛅"
    if high >= 36:
        return "wx-hot", "🔥"
    if high >= 29:
        return "wx-warm", "☀️"
    if high >= 20:
        return "wx-mild", "🌤️"
    return "wx-cool", "❄️"


def weather_html(days):
    cards = []
    for i, day in enumerate(days):
        rain = day["rain"] or 0
        css, icon = weather_style(day["max"], rain)
        when = date.fromisoformat(day["date"])
        cards.append(
            f'<div class="wx-card {css}" style="animation-delay:{i * 0.08}s">'
            f'<div class="wx-day">{when.strftime("%a").upper()}</div>'
            f'<div class="wx-date">{when.strftime("%d %b")}</div>'
            f'<div class="wx-icon">{icon}</div>'
            f'<div class="wx-temp">{day["max"]:.0f}°</div>'
            f'<div class="wx-low">Low {day["min"]:.0f}°</div>'
            f'<div class="wx-rainbar"><span style="width:{rain}%"></span></div>'
            f'<div class="wx-rainlbl">💧 {rain}% rain</div></div>'
        )
    return f'<div class="wx-grid">{"".join(cards)}</div>'