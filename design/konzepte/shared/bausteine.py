#!/usr/bin/env python3
"""Gemeinsame Bausteine (Texte und HTML-Teile) für die Startseiten-Konzepte. Wird von build.py importiert.

Aufruf aus design/konzepte:  python3 shared/build.py .
Überschreibt 1-editorial bis 5-kapitel. Texte und Reihenfolge der Abschnitte stehen hier."""
import pathlib, sys

SPOT = "https://open.spotify.com/show/3E35kanFLtbwVKBiv0YYSd"
APPLE = "https://podcasts.apple.com/de/podcast/love-yourself-speak-yourself/id1783864488"

FONTS = {
    "A": ("Noto Serif Display + Poppins", "family=Noto+Serif+Display:ital,wght@0,400;0,500;1,400;1,500&family=Poppins:wght@300;400;600",
          "--serif: 'Noto Serif Display', Georgia, serif; --sans: 'Poppins', system-ui, sans-serif; --hw: 500;"),
    "B": ("Playfair Display + Manrope", "family=Playfair+Display:ital,wght@0,400;0,500;1,400&family=Manrope:wght@300;400;600",
          "--serif: 'Playfair Display', Georgia, serif; --sans: 'Manrope', system-ui, sans-serif; --hw: 400;"),
    "E": ("Gloock + Poppins", "family=Gloock&family=Poppins:wght@300;400;600",
          "--serif: 'Gloock', Georgia, serif; --sans: 'Poppins', system-ui, sans-serif; --hw: 400;"),
}

def head(title, font, style, extra_head=""):
    name, url, vars_ = FONTS[font]
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Katharina Niesche</title>
<meta name="description" content="Business-Mentoring für Coaches, die noch nicht vom Coaching leben können. Neubau oder Umbau.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{url}&display=swap">
<link rel="stylesheet" href="../shared/system.css">
<style>
  :root {{ {vars_} }}
{style}
</style>
<script src="../shared/system.js" defer></script>{extra_head}
</head>
"""

def header(progress=False):
    bar = '\n  <span class="progress" aria-hidden="true"></span>' if progress else ""
    return f"""<header class="header">
  <div class="wrap">
    <a class="logo" href="#">Katharina Niesche</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav"><span aria-hidden="true"></span>Menü</button>
    <nav class="nav" id="nav" aria-label="Hauptnavigation"><a href="#">Business is Calling</a><a href="#">Free Guide</a><a href="#">Über mich</a><a href="#">Veranstaltungen</a><a class="cta" href="#">Infocall</a></nav>
  </div>{bar}
</header>
"""

def hero(h1=None, extra="", photo="portrait-garten.jpg", pos="50% 22%"):
    h1 = h1 or '<h1 class="h-hero">Niemand bucht ein Coaching-Angebot. <i>Sie buchen dich.</i></h1>'
    return f"""<section class="hero s s-aub" id="start">
  <div class="hero-photo"><img src="../img/{photo}" alt="Katharina Niesche lächelnd mit einer Tasse Kaffee im Garten" width="962" height="1800" style="object-position:{pos}" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-text" data-enter>
      <p class="kicker"><span class="line"></span><span>Business-Mentorin für Coaches</span></p>
      {h1}
      <p class="lead">Für Coaches, die noch nicht vom Coaching leben können. Egal ob du gerade erst startest oder längst sichtbar bist und trotzdem nicht gebucht wirst.</p>
      <div class="actions"><a class="btn" href="#">Strategie-Infocall buchen</a><a class="link link-quiet" href="#wo">Wo stehst du?</a></div>{extra}
    </div>
  </div>
</section>
"""

WORDS = ["Deine Story", "Deine Haltung", "Dein Vibe", "Deine Personal Brand"]
def band():
    return '<div class="band s s-bur" aria-label="Deine Story, deine Haltung, dein Vibe, deine Personal Brand">' + "".join(f"<span>{w}</span>" for w in WORDS) + "</div>\n"

def kicker(no, label):
    n = f"<span>{no}</span>" if no else ""
    return f'<p class="kicker">{n}<span class="line"></span><span>{label}</span></p>'

NEUBAU = ["Zertifikat ist da, der Plan nicht.", "Du coachst für lau und nennst es Erfahrung sammeln.", "Dein Job zahlt die Miete, und dein Business bleibt im Kopf."]
UMBAU = ["Du postest, gehst auf Events, netzwerkst. Und die Anfragen bleiben aus.", "Dein Angebot fühlt sich nicht stimmig an, und beim Preis wirst du leise.", "Im Verkaufsgespräch verzettelst du dich, und die Kundin spürt es."]
H_WO = 'Zwei Ausgangslagen. <i>Ein Ziel, regelmäßig gebucht werden.</i>'
H_NEU = 'Du startest gerade. <i>Und noch steht nichts.</i>'
H_UM = 'Du bist sichtbar. <i>Aber niemand bucht.</i>'
def rows(items):
    return '<div class="rows">' + "".join(f'<div class="row"><span aria-hidden="true">·</span><span>{t}</span></div>' for t in items) + "</div>"

FLOORS = [("Basis", "Fundament", "Wer bin ich?"), ("01", "Der Empfang", "Wie wirke ich?"), ("02", "Das Wohnzimmer", "Für wen bin ich da?"),
          ("03", "Der Salon", "Was verkaufe ich?"), ("04", "Der Balkon", "Wie werde ich gesehen?"), ("Krone", "Das Dach", "Wofür stehe ich?")]
H_VILLA = 'Noch eine Weiterbildung macht dich <i>nicht buchbarer.</i>'
P_VILLA = 'Die meisten Coaches lernen weiter, statt gebucht zu werden. Ich glaube nicht an noch mehr Wissen. Ich glaube daran, dass deine Story längst deine Positionierung ist. Deshalb bauen wir dein Business von innen nach außen. Wie ein Haus. Ob Neubau oder Umbau.'

RESULTS = ["Du weißt, für wen du da bist und bei welchem Problem du die Lösung bist.",
           "Du positionierst dich und dein Angebot klar, online wie offline.",
           "Du erzählst deine Story so, dass sie verkauft. Weil du den Weg deiner Kundin selbst gegangen bist.",
           "Dein Angebot löst ein konkretes Problem und zeigt den direkten Weg dahin.",
           "Dein Verkaufsgespräch hat Struktur. Du klärst das Anliegen, positionierst die Zusammenarbeit und gehst mit Einwänden um, ohne dich zu verzetteln.",
           "Du hast eine Sichtbarkeitsstrategie, die die Richtigen zu dir bringt."]
def results(bg, no):
    items = "".join(f"<li><b>{i+1:02d}</b><p>{t}</p></li>" for i, t in enumerate(RESULTS))
    return f"""<section class="section s {bg}">
  <div class="wrap">
    <div class="stack reveal" style="margin-bottom:56px">{kicker(no, 'Was du am Ende kannst')}<h2 class="h2" style="max-width:20ch">Kein gutes Gefühl. <i>Ein Business, das gebucht wird.</i></h2></div>
    <ol class="results" data-stagger>{items}</ol>
  </div>
</section>
"""

def way_cards(colors):
    a, b, c = colors
    return f"""<div class="ways" data-stagger>
      <article class="way s {a}"><span class="num" aria-hidden="true">I.</span><span class="tag">Kostenlos</span><h3>Free Guide<small>Warum ich dir folge und buche</small></h3><p><b>Für dich, wenn</b> du erst mal allein checken willst, wie dein Instagram auf deine Wunschkundin wirkt.</p><div class="foot"><a class="link" href="#">Guide holen</a></div></article>
      <article class="way s {b}"><span class="num" aria-hidden="true">II.</span><span class="tag">Kostenlos · 45 Minuten · Zoom</span><h3>Strategie-Infocall<small>45 Minuten nur für dich</small></h3><p><b>Für dich, wenn</b> du wissen willst, was dir gerade im Weg steht und ob Neubau oder Umbau zu dir passt.</p><div class="foot"><a class="link" href="#">Infocall buchen</a></div></article>
      <article class="way s {c}"><span class="num" aria-hidden="true">III.</span><span class="tag">1:1 Mentoring</span><h3>Business is Calling<small>Neubau oder Umbau</small></h3><p><b>Für dich, wenn</b> du es jetzt richtig angehen willst und bereit bist, die Extra-Meile zu gehen.</p><div class="foot"><a class="link" href="#">Neubau</a><a class="link" href="#">Umbau</a></div></article>
    </div>"""

def ways(bg, no, colors):
    return f"""<section class="section s {bg}">
  <div class="wrap">
    <div class="reveal" style="margin-bottom:48px">{kicker(no, 'Dein Weg')}</div>
    {way_cards(colors)}
  </div>
</section>
"""

ABOUT_H = 'Ich war sichtbar. <i>Und trotzdem hat kaum jemand gebucht.</i>'
ABOUT_P = 'Ich hab in Coaching-Bubble-Sprache gesprochen und wollte niemanden ausschließen. Also war ich für niemanden die Richtige. Heute weiß ich, für wen ich da bin, welches Problem ich löse und warum gerade ich.'
ABOUT_Q = 'Ich bin beide Wege gegangen, den Neubau und den Umbau. Deshalb weiß ich, was wirklich zählt, damit Kundinnen buchen.'
KAFFEE = '<img src="../img/portrait-kaffee.jpg" alt="Katharina Niesche lachend mit einer Tasse Kaffee in einem hellen Raum" width="742" height="1258" loading="lazy" style="object-position:50% 30%">'

def events(shade, no):
    cls = "" if shade == "bur" else " shade-aub"
    return f"""<section class="events s s-bur{cls}">
  <img src="../img/kerzen.jpg" alt="Kerzenlicht an einem gedeckten Tisch bei einem Retreat-Abend" width="1600" height="924" loading="lazy">
  <div class="wrap"><div class="events-text reveal">
    {kicker(no, 'Veranstaltungen')}
    <h2 class="h2">Workshops, Events und Retreats. <i>Nicht zuhören, sondern umsetzen.</i></h2>
    <p class="lead">Live arbeiten wir an deinem Business, mit Frauen, die genauso viel Bock haben wie du.</p>
    <a class="btn" href="#" style="align-self:flex-start">Zu den Terminen</a>
  </div></div>
</section>
"""

EPS = [("podcast-1.jpg", "mit Marina Ulm", "Wie sich Sales leicht anfühlen: Remote Sales, Selbstwert und Authentizität"),
       ("podcast-3.jpg", "mit Melinda Schröder", "Wie funktioniert der Weg vom Hustle zum Overflow wirklich?"),
       ("podcast-5.jpg", "mit Marula Sednawi", "Ausstrahlung entscheidet: Präsenz, Wirkung und Selbstbewusstsein"),
       ("podcast-4.jpg", "Solo", "Meine 3 Prinzipien der Selbstführung")]
def podcast(bg, no):
    eps = "".join(f'<li><a href="{SPOT}"><img src="../img/{i}" alt="" width="624" height="351" loading="lazy"><span><em>{g}</em>{t}</span></a></li>' for i, g, t in EPS)
    return f"""<section class="section s {bg}" id="podcast">
  <div class="wrap split split-4-7">
    <div class="stack reveal" style="gap:26px">
      {kicker(no, 'Podcast')}
      <h2 class="h2">Love Yourself <i>Speak Yourself</i></h2>
      <p class="lead">Dein Podcast für Selbstliebe, persönliches Wachstum und ein erfülltes Leben. Für unterwegs, mit Gästinnen und solo.</p>
      <div class="actions" style="gap:4px 28px"><a class="link" href="{SPOT}">Spotify</a><a class="link" href="{APPLE}">Apple Podcasts</a><a class="link" href="#">YouTube</a></div>
    </div>
    <ul class="episodes" aria-label="Ausgewählte Folgen" data-stagger>{eps}</ul>
  </div>
</section>
"""

def closing(bg="s-but"):
    return f"""<section class="section s {bg}">
  <div class="wrap closing reveal">
    <h2>Aus „irgendwann kann ich davon leben“ <i>wird ein Datum.</i></h2>
    <a class="btn" href="#">Strategie-Infocall buchen</a>
  </div>
</section>
"""

FOOTER = f"""<footer class="footer s s-nacht">
  <div class="wrap">
    <div class="footer-top"><span class="footer-name">Katharina <i>Niesche</i></span><span class="tag">Business-Mentorin für Coaches</span></div>
    <div class="footer-cols">
      <div><p class="tag">Seiten</p><a href="#">Über mich</a><a href="#">Business is Calling</a><a href="#">Kostenfreier Guide</a><a href="#">Veranstaltungen</a><a href="#">Mein Podcast</a></div>
      <div><p class="tag">Social Media</p><a href="https://www.instagram.com/katharinaniesche">Instagram</a><a href="{SPOT}">Spotify</a><a href="#">YouTube</a></div>
      <div><p class="tag">Rechtliches</p><a href="#">Datenschutzerklärung</a><a href="#">Impressum</a><span class="muted" style="padding:6px 0">© 2026 Katharina Niesche</span></div>
    </div>
  </div>
</footer>
"""

def page(OUT, folder, title, font, style, body, body_class="", extra_head="", progress=False, tail=""):
    cls = f' class="{body_class}"' if body_class else ""
    html = head(title, font, style, extra_head) + f"<body{cls}>\n\n" + header(progress) + "\n<main>\n\n" + body + "\n</main>\n\n" + FOOTER + tail + "\n</body>\n</html>\n"
    d = OUT / folder
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html)

