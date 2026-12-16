"""Linktree · Runde 1 (16.12.2026). Erzeugt die fünf Konzepte und die Vergleichsseite.
Aufruf: python3 design/konzepte/linktree/build.py
Die Bilder in vorschau/ entstehen mit Chromium headless (360 × 700, doppelte Auflösung, reduzierte Bewegung)."""
from pathlib import Path

HERE = Path(__file__).parent
IMG = "../../website/img/"

HEAD = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Linktree · Katharina Niesche</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="../../website/assets/tokens.css">
<link rel="stylesheet" href="../../website/assets/website.css">
<link rel="stylesheet" href="linktree.css">
</head>
<body>
"""

FOOT = """
<p class="lk-legal s s-aub"><a href="#">Impressum</a><a href="#">Datenschutz</a></p>
</body>
</html>
"""

SOCIAL = """<ul class="lk-social" aria-label="Social Media und Podcast">
  <li><a href="https://www.instagram.com/katharinaniesche" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle class="dot" cx="17" cy="7" r=".9"/></svg></a></li>
  <li><a href="https://www.tiktok.com/@katharinaniesche" rel="noopener" aria-label="TikTok"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 3.5v11.2a3.6 3.6 0 1 1-3.6-3.6"/><path d="M13.5 3.5c.5 2.7 2.3 4.4 5 4.6"/></svg></a></li>
  <li><a href="https://open.spotify.com/show/3E35kanFLtbwVKBiv0YYSd" rel="noopener" aria-label="Podcast auf Spotify"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M7.4 9.6c3-1 6.6-.7 9.2.9"/><path d="M7.9 12.6c2.5-.7 5.2-.5 7.4.8"/><path d="M8.5 15.4c1.9-.5 3.9-.3 5.6.6"/></svg></a></li>
  <li><a href="https://www.youtube.com/@KatharinaNiesche/podcasts" rel="noopener" aria-label="Podcast auf YouTube"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10.3 9.3v5.4l4.6-2.7z"/></svg></a></li>
  <li><a href="https://podcasts.apple.com/de/podcast/love-yourself-speak-yourself/id1783864488" rel="noopener" aria-label="Podcast auf Apple Podcasts"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="10.2" r="2.2"/><path d="M8.2 14.4a5.6 5.6 0 1 1 7.6 0"/><path d="M5.6 17.2a9.2 9.2 0 1 1 12.8 0"/><path d="M12 14v6.5"/></svg></a></li>
</ul>"""

# Ziel, Text (Button), Text (Zeile)
LINKS = [
    ("../../website/veranstaltungen.html#termine", "Zum WE ARE WORTHY Retreat", "WE ARE WORTHY Retreat"),
    ("../../website/guide.html", "Free Guide holen", "Free Guide"),
    ("#", "Strategie-Infocall buchen", "Strategie-Infocall"),
    ("../../website/index.html#wege", "Zum 1:1 Mentoring", "1:1 Mentoring"),
    ("../../website/index.html", "Zur Website", "Zur Website"),
]

NAME = '<h1 class="lk-name">Katharina <i>Niesche</i></h1>'
PORTRAIT = f'<img src="{IMG}portrait-garten.jpg" alt="Katharina lacht mit einer Kaffeetasse in der Hand im Garten" width="962" height="1800" fetchpriority="high">'


def buttons(cls="", main=True, links=LINKS):
    out = []
    for i, (href, text, _) in enumerate(links):
        extra = " is-main" if (i == 0 and main) else ""
        out.append(f'<a class="lk-b{extra}" href="{href}">{text}</a>')
    return f'<nav class="lk-btns {cls}" aria-label="Links">' + "".join(out) + "</nav>"


def rows():
    out = []
    for i, (href, _, text) in enumerate(LINKS):
        extra = " is-main" if i == 0 else ""
        out.append(f'<a class="lk-row{extra}" href="{href}">{text}</a>')
    return '<nav class="lk-rows" aria-label="Links">' + "".join(out) + "</nav>"


def claim(text):
    return f'<p class="lk-claim">{text}</p>'


CONCEPTS = []

# 1 Bühne
CONCEPTS.append(dict(
    file="1-buehne.html", title="Bühne",
    desc="Dein Foto füllt oben die Fläche, Aubergine läuft von unten hinein wie im Hero der Website. Dein Name steht auf dem Foto. Eckige Buttons wie auf der Website.",
    claim="Für einen Coaching-Business-Aufbau, der dich aus deinem 9-to-5 rausholt.",
    body=lambda c: f"""<main class="lk k1 s s-aub">
  <div class="lk-photo">{PORTRAIT}<div class="lk-head lk-in">{NAME}</div></div>
  <div class="lk-body lk-in">
    {claim(c)}
    {SOCIAL}
    {buttons()}
  </div>
</main>"""))

# 2 Bogen
CONCEPTS.append(dict(
    file="2-bogen.html", title="Bogen",
    desc="Großes Porträt im Bogen mit versetzter Butter-Linie, alles mittig. Ruhig und edel. Runde Buttons passend zum Bogen.",
    claim="Ich helfe Coaches, gebucht zu werden. Nicht verglichen.",
    body=lambda c: f"""<main class="lk k2 s s-aub">
  <div class="lk-archbox lk-in"><div class="lk-arch"><div class="pic">{PORTRAIT}</div></div></div>
  <div class="lk-body lk-in">
    {NAME}
    {claim(c)}
    {SOCIAL}
    {buttons("lk-pill")}
  </div>
</main>"""))

# 3 Banner mit Porträt
CONCEPTS.append(dict(
    file="3-banner.html", title="Banner mit Porträt",
    desc="Die schöne Version deines bisherigen Linktree. Oben ein Stimmungsbild mit klarem Schnitt und Butter-Linie, dein rundes Porträt sitzt auf der Kante. Leicht abgerundete Buttons wie das Retreat-Ticket.",
    claim="Für Coaches, bei denen aus „irgendwann kündige ich“ ein Datum wird.",
    body=lambda c: f"""<main class="lk k3 s s-aub">
  <div class="lk-banner"><img src="{IMG}kerzen.jpg" alt="" width="1600" height="924"></div>
  <div class="lk-avatar lk-in"><div class="pic">{PORTRAIT}</div></div>
  <div class="lk-body lk-in">
    {NAME}
    {claim(c)}
    {SOCIAL}
    {buttons("lk-soft")}
  </div>
</main>"""))

# 4 Cover
TAPE_WORDS = ["Deine Story", "Deine Haltung", "Dein Vibe", "Deine Personal Brand"]
tape_half = "".join(f"<span>{w}</span><span>✦</span>" for w in TAPE_WORDS)
CONCEPTS.append(dict(
    file="4-cover.html", title="Cover",
    desc="Wie ein Magazin-Titel. Großes Foto, dein Name sehr groß in Gloock, das Laufband der Website als Schnitt. Die Links sind Zeilen mit feinen Linien statt Kästen.",
    claim="Business-Mentorin für Coaches, die raus aus dem 9-to-5 wollen.",
    body=lambda c: f"""<main class="lk k4 s s-aub">
  <div class="lk-photo">{PORTRAIT}<div class="lk-head lk-in">{NAME}{claim(c)}</div></div>
  <div class="lk-tape" aria-hidden="true"><div class="lk-tape-track">{tape_half * 2}</div></div>
  <div class="lk-body lk-in">
    {rows()}
    {SOCIAL}
  </div>
</main>"""))

# 5 Zweifarbig
TICKET = '<a class="lk-ticket" href="../../website/veranstaltungen.html#termine"><span class="lk-ticket-main"><small>Retreat · 7. bis 10. März 2027</small><strong>WE ARE WORTHY</strong></span><span class="lk-ticket-stub"><span>→</span></span></a>'
CONCEPTS.append(dict(
    file="5-zweifarbig.html", title="Zweifarbig",
    desc="Oben Burgundy mit deinem Foto in runden Ecken, ein schräger Schnitt zu Aubergine. Das Retreat steht als kleines Ticket über den Buttons, die Buttons sind ausgefüllt im Wechsel Butter und Eierschale.",
    claim="Coaching ist deine Berufung. Jetzt wird es dein Beruf.",
    body=lambda c: f"""<main class="lk k5 s s-aub">
  <div class="lk-top s s-bur">
    <div class="lk-card pic lk-in">{PORTRAIT}</div>
    <div class="lk-head lk-in">{NAME}{claim(c)}</div>
  </div>
  <div class="lk-body lk-in">
    {TICKET}
    {buttons("lk-filled", main=False, links=LINKS[1:])}
    {SOCIAL}
  </div>
</main>"""))

for k in CONCEPTS:
    html = HEAD.format(title=k["title"]) + k["body"](k["claim"]) + FOOT
    (HERE / k["file"]).write_text(html, encoding="utf-8")

# Vergleichsseite
items = []
for i, k in enumerate(CONCEPTS, 1):
    items.append(f"""    <div class="cmp-item">
      <p class="kicker"><span>0{i}</span><span class="line"></span><span>Konzept</span></p>
      <h3>{k['title']}</h3>
      <a class="cmp-shot" href="{k['file']}"><img src="vorschau/{k['file'].replace('.html', '.jpg')}" alt="Konzept {i}: {k['title']} auf dem Handy" width="360" height="700"></a>
      <p>{k['desc']}</p>
      <p class="muted">Satz: {k['claim']}</p>
      <a class="link" href="{k['file']}">Einzeln öffnen</a>
    </div>""")
items.append("""    <div class="cmp-item">
      <p class="kicker"><span>00</span><span class="line"></span><span>Zum Vergleich</span></p>
      <h3>Bisheriger Entwurf</h3>
      <a class="cmp-shot" href="../../website/linktree.html"><img src="vorschau/0-bisher.jpg" alt="Bisheriger Entwurf auf dem Handy" width="360" height="700"></a>
      <p>Der Stand vom Vormittag. Wird ersetzt, sobald du ein Konzept gewählt hast.</p>
    </div>""")

index = HEAD.format(title="Vergleich").replace("<body>\n", "<body class=\"s s-aub\">\n") + f"""<main class="cmp">
  <div class="cmp-head stack">
    <p class="kicker"><span class="line"></span><span>Linktree · Runde 1</span></p>
    <h2 class="h2">Fünf Konzepte. <i>Welches ist deins?</i></h2>
    <p class="lead">Jedes Bild zeigt 360 × 700 Pixel, ein Klick öffnet das Konzept zum Ausprobieren. So viel sieht man ungefähr im Instagram-Browser auf einem Samsung Galaxy S. Auf einem iPhone ist etwas mehr Platz, dann wird das Foto größer. Impressum und Datenschutz liegen bewusst darunter.</p>
  </div>
  <div class="cmp-grid">
{chr(10).join(items)}
  </div>
</main>
</body>
</html>
"""
(HERE / "index.html").write_text(index, encoding="utf-8")
print("fertig:", ", ".join(k["file"] for k in CONCEPTS), "+ index.html")
