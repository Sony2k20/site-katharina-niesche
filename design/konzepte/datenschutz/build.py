"""Baut die drei Konzepte für die Datenschutzerklärung (Runde 1, 19.12.2026). Gewählt: Konzept 3 Kapitel,
übernommen als design/website/datenschutz.html (dort von Hand gepflegt, nicht mehr von hier erzeugt).

Kopf mit Visitenkarte, Listen, Zwischenüberschriften und Links sind in allen drei gleich, nur das
Inhaltsverzeichnis unterscheidet sich (18 Abschnitte statt 3 wie im Impressum):
1 Eng und scrollbar, 2 Zwei Spalten, 3 Kapitel.
Text aus text.py. Aufruf: python3 build.py im Ordner design/konzepte/datenschutz.
"""
from pathlib import Path

from text import GENERATOR, sections

HERE = Path(__file__).parent
W = "../../website/"

MAIL = '<a class="rt-mail" href="mailto:coaching@katharinaniesche.de">coaching@katharinaniesche.de</a>'

HEAD = f"""<section class="s s-aub rt-head" id="start">
  <div class="wrap rt-card-grid">
    <div class="stack" data-enter>
      <p class="kicker"><span class="line"></span><span>Rechtliches</span></p>
      <h1 class="h2">Datenschutz. <i>Was mit deinen Daten passiert.</i></h1>
    </div>
    <div class="rt-card reveal">
        <div><p class="tag">Verantwortlich</p><p class="rt-card-name">Katharina Niesche</p><p>Grunaer Straße 28a<br>01069 Dresden<br>Deutschland</p></div>
        <div><p class="tag">Kontakt</p><p>E-Mail: {MAIL}<br>Impressum: <a class="rt-mail" href="{W}impressum.html">katharinaniesche.de/impressum</a></p></div>
        <div><p class="tag">Stand</p><p>25. Oktober 2026</p></div>
      </div>
  </div>
</section>"""

GEN = f'<p class="rt-gen">Erstellt mit kostenlosem <a class="rt-mail" href="{GENERATOR[1]}">Datenschutz-Generator.de</a> von Dr. Thomas Schwenke</p>'

# Kapitel für Konzept 3: (Titel, ids der Abschnitte), Reihenfolge wie im Original
CHAPTERS = [
    ("Allgemeines", ["praeambel", "uebersicht", "rechtsgrundlagen", "speicherung", "rechte", "geschaeftliche-leistungen"]),
    ("Auf dieser Website", ["hosting", "cookies"]),
    ("Kontakt und Termine", ["kontakt", "nutzerkonto", "terminbuchung", "videokonferenzen", "messenger"]),
    ("Statistik, Newsletter, Social Media", ["webanalyse", "newsletter", "social-media"]),
    ("Zum Schluss", ["aenderung", "begriffe"]),
]

SECS = sections()
BY_ID = {sid: (num, sid, title, body) for num, sid, title, body in SECS}
assert [s for _, ids in CHAPTERS for s in ids] == [sid for _, sid, _, _ in SECS]


def article(num, sid, title, body):
    return f'<article id="{sid}" class="reveal"><h2 class="rt-title"><span>{num}</span>{title}</h2><div class="rt-text">{body}</div></article>'


def toc_item(num, sid, title):
    return f'<li><a href="#{sid}"><span>{num}</span>{title}</a></li>'


def page(name, main):
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Datenschutzerklärung · {name} · Katharina Niesche</title>
<meta name="description" content="Datenschutzerklärung der Website von Katharina Niesche, Business-Mentorin für Coaches.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="{W}assets/tokens.css">
<link rel="stylesheet" href="{W}assets/website.css">
<link rel="stylesheet" href="datenschutz.css">
<script src="{W}assets/website.js" defer></script>
<script src="datenschutz.js" defer></script>
</head>
<body>
<!-- Erzeugt von build.py. Nicht von Hand ändern. -->
<header class="header">
  <div class="wrap">
    <a class="logo" href="{W}index.html">Katharina Niesche</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav"><span aria-hidden="true"></span>Menü</button>
    <nav class="nav" id="nav" aria-label="Hauptnavigation"><div class="nav-drop"><button class="nav-drop-btn" type="button" aria-expanded="false" aria-controls="nav-angebote">1:1 Mentoring</button><div class="nav-drop-panel" id="nav-angebote"><a href="{W}neubau.html">Business is Calling Neubau<small>Ready, dein Coaching-Business zu starten?</small></a><a href="{W}umbau.html">Business is Calling Umbau<small>Ready, dein bestehendes Business zu schärfen?</small></a></div></div><a href="{W}guide.html">Free Guide</a><a href="{W}ueber-mich.html">Über mich</a><a href="{W}veranstaltungen.html">Veranstaltungen</a><a class="cta" href="#">Strategie-Infocall</a></nav>
  </div>
</header>

<main>
{HEAD}

{main}
</main>

<footer class="footer s s-nacht">
  <div class="wrap">
    <div class="footer-top"><span class="footer-name">Katharina <i>Niesche</i></span><span class="tag">Business-Mentorin für Coaches</span></div>
    <div class="footer-cols">
      <div><p class="tag">Seiten</p><a href="{W}ueber-mich.html">Über mich</a><a href="{W}neubau.html">1:1 Mentoring</a><a href="{W}guide.html">Kostenfreier Guide</a><a href="{W}veranstaltungen.html">Veranstaltungen</a><a href="#">Mein Podcast</a></div>
      <div><p class="tag">Social Media</p><a href="https://www.instagram.com/katharinaniesche">Instagram</a><a href="https://open.spotify.com/show/3E35kanFLtbwVKBiv0YYSd">Spotify</a><a href="#">YouTube</a></div>
      <div><p class="tag">Rechtliches</p><a href="#start" aria-current="page">Datenschutzerklärung</a><a href="{W}impressum.html">Impressum</a><span class="muted footer-copy">© 2026 Katharina Niesche</span></div>
    </div>
  </div>
</footer>

</body>
</html>
"""


def articles():
    return "\n      ".join(article(*s) for s in SECS)


def concept_1():
    toc = "".join(toc_item(n, s, t) for n, s, t, _ in SECS)
    main = f"""<section class="section s s-egg">
  <div class="wrap rt-toc-grid">
    <div class="rt-toc-col">
      <nav class="rt-toc rt-toc-tight" aria-label="Inhalt dieser Seite">
        <p class="tag">Inhalt</p>
        <ol>{toc}</ol>
      </nav>
    </div>
    <div class="rt-articles">
      {articles()}
      {GEN}
    </div>
  </div>
</section>"""
    return page("Konzept 1 Eng", main)


def concept_2():
    toc = "".join(toc_item(n, s, t) for n, s, t, _ in SECS)
    main = f"""<section class="section s s-egg">
  <div class="wrap rt-wide">
    <nav class="rt-toc rt-toc-cols reveal" aria-label="Inhalt dieser Seite">
      <p class="tag">Inhalt</p>
      <ol>{toc}</ol>
    </nav>
    <div class="rt-articles">
      {articles()}
      {GEN}
    </div>
  </div>
</section>"""
    return page("Konzept 2 Zwei Spalten", main)


def concept_3():
    toc, text = [], []
    for i, (name, ids) in enumerate(CHAPTERS, 1):
        subs = "".join(toc_item(*BY_ID[s][:3]) for s in ids)
        toc.append(f'<li class="rt-ch"><a href="#kapitel-{i}"><span>{i}</span>{name}</a><ol>{subs}</ol></li>')
        arts = "\n        ".join(article(*BY_ID[s]) for s in ids)
        text.append(f"""<div class="rt-chapter" id="kapitel-{i}">
        <p class="kicker rt-ch-head"><span class="line"></span><span>Kapitel {i} · {name}</span></p>
        {arts}
      </div>""")
    main = f"""<section class="section s s-egg">
  <div class="wrap rt-toc-grid">
    <div class="rt-toc-col">
      <nav class="rt-toc rt-toc-ch" aria-label="Inhalt dieser Seite">
        <p class="tag">Inhalt</p>
        <ol>{"".join(toc)}</ol>
      </nav>
    </div>
    <div class="rt-articles">
      {chr(10).join("      " + t for t in text).strip()}
      {GEN}
    </div>
  </div>
</section>"""
    return page("Konzept 3 Kapitel", main)


CHOSEN = '<span class="tag">Gewählt am 19.12.2026</span>'


def index():
    cards = [
        ("1-eng.html", "1", "Eng und scrollbar", "Wie das Impressum: links alle 18 Abschnitte, rechts der Text. Ab 900px stehen die Einträge enger. Passt das Verzeichnis nicht auf den Bildschirm, scrollt es in sich selbst und hält den Abschnitt, den du gerade liest, im Blick.", "Am Handy wie im Impressum, das Verzeichnis steht über dem Text."),
        ("2-spalten.html", "2", "Zwei Spalten", "Das Verzeichnis steht in zwei Spalten über dem Text und läuft nicht mit. Dafür siehst du alle 18 Abschnitte auf einen Blick. Text und Verzeichnis stehen in einer ruhigen Spalte in der Mitte.", "Am Handy eine Spalte, wie im Impressum."),
        ("3-kapitel.html", "3", "Kapitel", "Links fünf Kapitel, die mitlaufen. Das Kapitel, in dem du gerade liest, klappt auf und zeigt seine Abschnitte. Im Text beginnt jedes Kapitel mit einem kleinen Label. Reihenfolge wie im Original.", "Am Handy stehen nur die fünf Kapitel über dem Text."),
    ]
    lis = "".join(
        f'<li><a href="{href}"><span class="num">{n}</span>{CHOSEN if n == "3" else ""}<strong>{name}</strong><p>{desc}</p><p class="muted">{note}</p><span class="link">Ansehen</span></a></li>'
        for href, n, name, desc, note in cards
    )
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vergleich · Datenschutz · Katharina Niesche</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="{W}assets/tokens.css">
<link rel="stylesheet" href="{W}assets/website.css">
<link rel="stylesheet" href="datenschutz.css">
</head>
<body>
<!-- Erzeugt von build.py. Nicht von Hand ändern. -->
<main>
<section class="section s s-aub">
  <div class="wrap">
    <div class="stack section-head-lg">
      <p class="kicker"><span class="line"></span><span>Datenschutz · Runde 1</span></p>
      <h1 class="h2">Drei Verzeichnisse für den Datenschutz. <i>Welches nimmst du?</i></h1>
      <p class="lead measure">Kopf, Visitenkarte und Text sind in allen drei gleich, nur das Inhaltsverzeichnis ist anders. Der Text ist 1:1 von der alten Seite, aber mit „ich“ statt „wir“ und „du“ statt „Sie“. Er beschreibt noch die Wix-Technik und wird vor dem Launch neu erstellt.</p>
    </div>
    <ol class="rt-cmp">{lis}</ol>
  </div>
</section>
</main>
</body>
</html>
"""


if __name__ == "__main__":
    for name, html in [("1-eng.html", concept_1()), ("2-spalten.html", concept_2()), ("3-kapitel.html", concept_3()), ("index.html", index())]:
        (HERE / name).write_text(html, encoding="utf-8")
        print("geschrieben:", name)
