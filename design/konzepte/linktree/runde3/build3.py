"""Linktree · Runde 3 (16.12.2026). Erzeugt fünf Varianten von Konzept 1 aus Runde 2, Handy-Bilder und die Vergleichsseite.
Aufruf: python3 design/konzepte/linktree/runde2/build3.py
Styles (lokal/) und Fotos (img/) liegen in diesem Ordner, damit jede Seite auch einzeln mit Bild aufgeht.
Die Laptop-Fotos (img/arbeit-*.jpg) hat Katharina als Beispiel geschickt, sie sind nur Platzhalter bis zum Shooting."""
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
SITE = "../../../website/"
CHROME = Path.home() / "Library/Caches/ms-playwright/chromium_headless_shell-1223/chrome-headless-shell-mac-arm64/chrome-headless-shell"

HEAD = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Linktree Runde 3 · Katharina Niesche</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="lokal/tokens.css">
<link rel="stylesheet" href="lokal/website.css">
<link rel="stylesheet" href="linktree2.css">
<link rel="stylesheet" href="linktree3.css">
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

NAME = '<h1 class="lk-name">Katharina <i>Niesche</i></h1>'
PORTRAIT = '<img src="img/portrait-garten.jpg" alt="Katharina lacht mit einer Kaffeetasse in der Hand im Garten" width="962" height="1800" fetchpriority="high">'
BUTTONS = [
    (SITE + "guide.html", "Kostenloser Social Media Guide"),
    (SITE + "index.html#wege", "1:1 Mentoring"),
    (SITE + "index.html", "Website"),
    ("#", "Strategie-Infocall buchen"),
]
TAPE = "".join(f"<span>{w}</span><span>✦</span>" for w in ["Deine Story", "Deine Haltung", "Dein Vibe", "Deine Personal Brand"]) * 2


def ticket(butter=False):
    cls = "tk is-butter" if butter else "tk"
    return (f'<a class="{cls}" href="{SITE}veranstaltungen.html#termine"><span class="tk-main"><small>Retreat · 7. bis 10. März 2027</small>'
            '<strong>WE ARE WORTHY</strong></span><span class="tk-stub"><span>→</span></span></a>')


def links(mods="", butter_ticket=False):
    btns = "".join(f'<a class="lb{" is-alt" if i % 2 == 0 else ""}" href="{h}">{t}</a>' for i, (h, t) in enumerate(BUTTONS))
    return f'<nav class="lk-links {mods}" aria-label="Links">{ticket(butter_ticket)}{btns}</nav>'


def claim(t):
    return f'<p class="lk-claim">{t}</p>'


C = []

def variant(file, title, desc, claim_text, img, shade, mods="", main_cls=""):
    C.append(dict(file=file, title=title, desc=desc, claim=claim_text,
        body=lambda c, img=img, shade=shade, mods=mods, main_cls=main_cls: f"""<main class="lk r3 {main_cls} s s-aub">
  <div class="lk-banner is-dark {shade}"><img src="img/{img}" alt="" width="735" height="1105" style="object-position:50% 46%"></div>
  <div class="lk-avatar">{PORTRAIT}</div>
  <div class="lk-body lk-in">
    {NAME}
    {claim(c)}
    {SOCIAL}
    {links(mods)}
  </div>
</main>"""))

variant("a-schwarz.html", "A · Schwarz",
    "Genau wie Konzept 1, nur mit schwarzem Schatten in gleicher Stärke. Buttons mit abgerundeten Ecken wie das Ticket, ohne Pfeil.",
    "Deine Persönlichkeit ist dein Unterschied. Wir machen sie buchbar.", "arbeit-1.jpg", "is-black")
variant("b-zweites-foto.html", "B · Zweites Foto",
    "Wie A, aber mit deinem zweiten Laptop-Foto, auf dem die Tastatur und das Eiskaffee-Glas näher sind.",
    "Für Coaches, die nicht die nächste Coach sein wollen. Sondern die, die gebucht wird.", "arbeit-2.jpg", "is-black")
variant("c-eierschale.html", "C · Helle Buttons",
    "Wie A, aber die Buttons sind ausgefüllt in Eierschale. Das Ticket bleibt rot und hebt sich so trotzdem ab.",
    "Andere bauen dir ein Angebot. Ich baue mit dir eine Personal Brand, die gebucht wird.", "arbeit-1.jpg", "is-black", mods="is-egg")
variant("d-nacht.html", "D · Nacht statt Schwarz",
    "Wie A, aber der Schatten ist Nacht, das dunkelste Lila der Website. Fast schwarz, passt aber zu den Farben.",
    "Kein Business von der Stange. Deins, mit deiner Story und einer Community, die bucht.", "arbeit-1.jpg", "is-nacht")
variant("e-gross.html", "E · Größeres Porträt",
    "Gewählt (16.12.2026). Größeres Porträt, Schatten in Aubergine, oben leichter, damit man Laptop und Kaffee besser erkennt.",
    "Mit deiner Persönlichkeit zum Coaching-Business, das gebucht wird.", "arbeit-1.jpg", "is-soft-aub", main_cls="is-big")

for k in C:
    (HERE / k["file"]).write_text(HEAD.format(title=k["title"]) + k["body"](k["claim"]) + FOOT, encoding="utf-8")

# Handy-Bilder für die Vergleichsseite (360 × 700, doppelte Auflösung, ohne Animation)
shots = HERE / "vorschau"
shots.mkdir(exist_ok=True)
for k in C:
    png = shots / k["file"].replace(".html", ".png")
    subprocess.run([str(CHROME), "--headless", "--hide-scrollbars", "--force-prefers-reduced-motion", "--force-device-scale-factor=2",
                    "--window-size=360,700", "--virtual-time-budget=5000", f"--screenshot={png}", (HERE / k["file"]).resolve().as_uri()],
                   capture_output=True)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "82", str(png), "--out", str(png.with_suffix(".jpg"))], capture_output=True)
    png.unlink(missing_ok=True)

items = []
for i, k in enumerate(C, 1):
    shot = k["file"].replace(".html", ".jpg")
    items.append(f"""    <div class="cmp-item">
      <p class="kicker"><span>{k["title"][0]}</span><span class="line"></span><span>Konzept</span></p>
      <h3>{k['title']}</h3>
      <a class="cmp-shot" href="{k['file']}"><img src="vorschau/{shot}" alt="Konzept {i}: {k['title']} auf dem Handy" width="360" height="700"></a>
      <p>{k['desc']}</p>
      <p class="muted">Satz: {k['claim']}</p>
      <a class="link" href="{k['file']}">Einzeln öffnen</a>
    </div>""")

index = HEAD.format(title="Vergleich").replace("<body>\n", '<body class="s s-aub">\n') + f"""<main class="cmp">
  <div class="cmp-head stack">
    <p class="kicker"><span class="line"></span><span>Linktree · Runde 3</span></p>
    <h2 class="h2">Banner dunkel, <i>fünf Varianten.</i></h2>
    <p class="lead">Überall mit schwarzem Schatten statt Lila, Buttons mit abgerundeten Ecken und Pfeil nur am Ticket. Jede Variante hat einen anderen Satz. Jedes Bild zeigt 360 × 700 Pixel, so viel sieht man ungefähr im Instagram-Browser auf einem Samsung Galaxy S. Ein Klick öffnet das Konzept, es geht auch einzeln mit Bild auf. Die Laptop-Fotos sind deine Beispiele und nur Platzhalter bis zum Shooting.</p>
  </div>
  <div class="cmp-grid">
{chr(10).join(items)}
  </div>
</main>
</body>
</html>
"""
(HERE / "index.html").write_text(index, encoding="utf-8")
print("fertig:", ", ".join(k["file"] for k in C), "+ index.html + vorschau/")
