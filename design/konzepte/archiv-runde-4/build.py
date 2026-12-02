#!/usr/bin/env python3
"""Erzeugt die fünf Startseiten-Konzepte der Runde 4 aus gemeinsamen Bausteinen.

Aufruf aus design/konzepte:  python3 shared/build.py .
Überschreibt 1-editorial bis 5-kapitel. Texte und Reihenfolge der Abschnitte stehen hier."""
import pathlib, sys

OUT = pathlib.Path(sys.argv[1])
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

def page(folder, title, font, style, body, body_class="", extra_head="", progress=False, tail=""):
    cls = f' class="{body_class}"' if body_class else ""
    html = head(title, font, style, extra_head) + f"<body{cls}>\n\n" + header(progress) + "\n<main>\n\n" + body + "\n</main>\n\n" + FOOTER + tail + "\n</body>\n</html>\n"
    d = OUT / folder
    d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(html)

# ---------------------------------------------------------------- Konzept 1 · Editorial
k1_style = """  /* Konzept 1 · Editorial: der Favorit, weiterentwickelt. Brand-Villa als Treppe aus sechs Teasern. */
  .cases { display: grid; }
  .case { padding: clamp(40px, 4.4vw, 56px) clamp(24px, 3.8vw, 48px); display: flex; flex-direction: column; gap: 22px; }
  .case .btn { align-self: flex-start; margin-top: auto; }
  @media (min-width: 900px) { .cases { grid-template-columns: 1fr 1fr; } }
  .steps { list-style: none; margin: 64px 0 0; padding: 0; display: grid; grid-template-columns: repeat(2, 1fr); border-top: 1px solid var(--line); }
  .steps li { padding: 26px 18px 22px; display: flex; flex-direction: column; gap: 8px; border-left: 1px solid var(--line); }
  .steps li:nth-child(odd) { border-left: 0; padding-left: 0; }
  .steps strong { font: var(--hw) 22px/1.2 var(--serif); color: var(--fg); }
  .steps em { font: italic 400 16px/1.35 var(--serif); color: var(--text); }
  @media (min-width: 1100px) {
    .steps { grid-template-columns: repeat(6, 1fr); align-items: end; border-top: 0; }
    .steps li { border-left: 1px solid var(--line); border-top: 1px solid var(--line-strong); padding: 24px 18px 0; justify-content: flex-start; }
    .steps li:first-child { border-left: 0; padding-left: 0; }
    .steps li:nth-child(1) { min-height: 150px; } .steps li:nth-child(2) { min-height: 185px; } .steps li:nth-child(3) { min-height: 220px; }
    .steps li:nth-child(4) { min-height: 255px; } .steps li:nth-child(5) { min-height: 290px; } .steps li:nth-child(6) { min-height: 325px; }
    .steps li:nth-child(6) { background: var(--butter); padding-left: 18px; } .steps li:nth-child(6) * { color: var(--aubergine) !important; }
  }
  .overlap { display: grid; align-items: center; }
  .overlap .pic { height: clamp(480px, 60vw, 760px); }
  .overlap-card { position: relative; padding: clamp(40px, 5.6vw, 72px) clamp(24px, 5vw, 64px); margin: -96px var(--pad-x) 0; display: flex; flex-direction: column; gap: 24px; }
  .quote { font: italic 500 clamp(21px, 2vw, 24px)/1.35 var(--serif); color: var(--accent); }
  @media (min-width: 900px) { .overlap { grid-template-columns: 1fr 1fr; } .overlap-card { margin: 0 max(var(--pad-x), calc((100vw - var(--max)) / 2 + var(--pad-x))) 0 -120px; } }"""
k1 = hero() + band() + f"""
<section class="section s s-cre" id="wo">
  <div class="wrap">
    <div class="stack reveal" style="margin-bottom:56px">{kicker('01', 'Wo stehst du gerade?')}<h2 class="h2" style="max-width:20ch">{H_WO}</h2></div>
    <div class="cases" data-stagger>
      <article class="case s s-aub"><span class="tag">Business is Calling · Neubau</span><h3 class="h3">{H_NEU}</h3>{rows(NEUBAU)}<a class="btn" href="#">Zum Neubau</a></article>
      <article class="case s s-bur"><span class="tag">Business is Calling · Umbau</span><h3 class="h3">{H_UM}</h3>{rows(UMBAU)}<a class="btn" href="#">Zum Umbau</a></article>
    </div>
  </div>
</section>

<section class="section s s-bur">
  <div class="wrap">
    <div class="split split-6-5 reveal"><div class="stack">{kicker('02', 'Das mache ich anders')}<h2 class="h2">{H_VILLA}</h2></div><p class="lead">{P_VILLA}</p></div>
    <ol class="steps" aria-label="Die Brand-Villa" data-stagger>""" + "".join(f'<li><span class="tag">{a}</span><strong>{b}</strong><em>{c}</em></li>' for a, b, c in FLOORS) + """</ol>
  </div>
</section>

""" + results("s-aub", "03") + ways("s-cre", "04", ("s-aub", "s-but", "s-bur")) + f"""
<section class="overlap s s-aub">
  <div class="pic">{KAFFEE}</div>
  <div class="overlap-card s s-cre reveal">
    {kicker('05', 'Über mich')}
    <h2 class="h3">{ABOUT_H}</h2>
    <p>{ABOUT_P}</p>
    <p class="quote">{ABOUT_Q}</p>
    <a class="link" href="#">Meine ganze Story</a>
  </div>
</section>

""" + events("bur", "06") + podcast("s-aub", "07") + closing()
page("1-editorial", "Konzept 1 · Editorial", "A", k1_style, k1)

# ---------------------------------------------------------------- Konzept 2 · Salon
k2_style = """  /* Konzept 2 · Salon: Reiter statt Liste für die Ausgangslagen, die Brand-Villa baut sich von unten auf. */
  .scroll-cue { margin-top: 12px; display: inline-flex; align-items: center; gap: 12px; font: 600 11px var(--sans); letter-spacing: 2px; text-transform: uppercase; color: var(--muted); text-decoration: none; }
  .scroll-cue span { width: 1px; height: 36px; background: var(--butter); transform-origin: top; animation: cue 2.4s var(--ease) infinite; }
  @keyframes cue { 0% { transform: scaleY(0); } 50% { transform: scaleY(1); transform-origin: top; } 51% { transform-origin: bottom; } 100% { transform: scaleY(0); transform-origin: bottom; } }
  .tabs { display: flex; flex-wrap: wrap; gap: 12px; margin: 40px 0 0; }
  .tabs button { flex: 1 1 260px; min-height: 64px; display: flex; flex-direction: column; align-items: flex-start; gap: 4px; padding: 16px 24px; border: 1px solid var(--line); background: transparent; color: var(--aubergine); font: var(--hw) 24px/1.2 var(--serif); cursor: pointer; text-align: left; transition: background-color .4s, color .4s, border-color .4s; }
  .tabs button small { font: 600 11px var(--sans); letter-spacing: 2px; text-transform: uppercase; color: var(--burgundy); }
  .tabs button:hover { border-color: var(--aubergine); }
  .tabs button[aria-selected="true"] { background: var(--aubergine); color: var(--creme); border-color: var(--aubergine); }
  .tabs button[aria-selected="true"] small { color: var(--butter); }
  .tabs button:nth-child(2)[aria-selected="true"] { background: var(--burgundy); border-color: var(--burgundy); }
  .panel { margin-top: 12px; padding: clamp(40px, 5vw, 72px) clamp(24px, 4vw, 64px); display: grid; gap: 32px 64px; animation: fade .6s var(--ease); }
  .panel .btn { justify-self: start; }
  @media (min-width: 900px) { .panel { grid-template-columns: minmax(0, 5fr) minmax(0, 6fr); align-items: start; } }
  @keyframes fade { from { opacity: 0; transform: translateY(8px); } }
  .villa { list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column-reverse; gap: 8px; }
  .villa li { display: grid; grid-template-columns: 64px 1fr auto; gap: 16px; align-items: baseline; padding: 18px 24px; background: var(--pflaume); transition: background-color .4s, transform .5s var(--ease); }
  .villa li:hover { background: var(--burgundy); }
  .villa li:first-child { background: var(--butter); } .villa li:first-child * { color: var(--aubergine) !important; }
  .villa strong { font: var(--hw) 22px/1.2 var(--serif); color: var(--creme); }
  .villa em { font: italic 400 17px/1.3 var(--serif); color: var(--sand); }
  .villa li:nth-child(1) { margin-inline: 0; } .villa li:nth-child(2) { margin-inline: 3%; } .villa li:nth-child(3) { margin-inline: 6%; }
  .villa li:nth-child(4) { margin-inline: 9%; } .villa li:nth-child(5) { margin-inline: 12%; } .villa li:nth-child(6) { margin-inline: 15%; }
  @media (max-width: 640px) { .villa li { grid-template-columns: 1fr; gap: 2px; margin-inline: 0 !important; } }
  @media (prefers-reduced-motion: no-preference) { .js .villa li.reveal { transform: translateX(-28px); } .js .villa li.reveal.is-in { transform: none; } }
  .about { display: grid; }
  .about .pic { min-height: 520px; }
  .about .text { padding: var(--pad-y) var(--pad-x); display: flex; flex-direction: column; gap: 26px; justify-content: center; }
  .about blockquote { margin: 0; padding-left: 24px; border-left: 2px solid var(--butter); font: italic 400 clamp(22px, 2.2vw, 28px)/1.35 var(--serif); color: var(--butter); }
  @media (min-width: 900px) { .about { grid-template-columns: 1fr 1fr; } .about .text { padding-right: max(var(--pad-x), calc((100vw - var(--max)) / 2 + var(--pad-x))); } }"""
k2 = hero(extra='\n      <a class="scroll-cue" href="#wo"><span aria-hidden="true"></span>Scrollen</a>') + band() + f"""
<section class="section s s-cre" id="wo">
  <div class="wrap">
    <div class="stack reveal">{kicker('01', 'Wo stehst du gerade?')}<h2 class="h2" style="max-width:20ch">{H_WO}</h2></div>
    <div class="tabs" role="tablist" aria-label="Deine Ausgangslage">
      <button type="button" role="tab" id="t-neu" aria-selected="true" aria-controls="p-neu"><small>Neubau</small>Ich starte gerade</button>
      <button type="button" role="tab" id="t-um" aria-selected="false" aria-controls="p-um" tabindex="-1"><small>Umbau</small>Ich bin schon sichtbar</button>
    </div>
    <div class="panel s s-aub" role="tabpanel" id="p-neu" aria-labelledby="t-neu"><div class="stack"><h3 class="h3">{H_NEU}</h3><a class="btn" href="#">Zum Neubau</a></div>{rows(NEUBAU)}</div>
    <div class="panel s s-bur" role="tabpanel" id="p-um" aria-labelledby="t-um" hidden><div class="stack"><h3 class="h3">{H_UM}</h3><a class="btn" href="#">Zum Umbau</a></div>{rows(UMBAU)}</div>
  </div>
</section>

<section class="section s s-aub">
  <div class="wrap split split-5-6">
    <div class="stack reveal">{kicker('02', 'Das mache ich anders')}<h2 class="h2">{H_VILLA}</h2><p class="lead">{P_VILLA}</p></div>
    <ol class="villa" aria-label="Die Brand-Villa, vom Fundament bis zum Dach" data-stagger>""" + "".join(f'<li><span class="tag">{a}</span><strong>{b}</strong><em>{c}</em></li>' for a, b, c in FLOORS) + """</ol>
  </div>
</section>

""" + results("s-bur", "03") + ways("s-cre", "04", ("s-but", "s-aub", "s-bur")) + f"""
<section class="about s s-aub">
  <div class="pic">{KAFFEE}</div>
  <div class="text reveal">
    {kicker('05', 'Über mich')}
    <h2 class="h2" style="font-size:clamp(34px,3.8vw,54px)">{ABOUT_H}</h2>
    <p>{ABOUT_P}</p>
    <blockquote>{ABOUT_Q}</blockquote>
    <a class="link" href="#">Meine ganze Story</a>
  </div>
</section>

""" + events("bur", "06") + podcast("s-aub", "07") + closing()
page("2-salon", "Konzept 2 · Salon", "B", k2_style, k2)

# ---------------------------------------------------------------- Konzept 3 · Bewegung
k3_style = """  /* Konzept 3 · Bewegung: mehr Animation. Überschrift baut sich Zeile für Zeile auf, Laufband,
     Ausgangslagen öffnen sich beim Darüberfahren, die Brand-Villa als Bauplan mit wachsender Linie. */
  .h-hero .ln { display: block; overflow: hidden; padding-bottom: .06em; }
  .h-hero .ln > span { display: block; }
  @media (prefers-reduced-motion: no-preference) {
    .h-hero .ln > span { animation: rise 1.1s var(--ease) both; }
    .h-hero .ln:nth-child(2) > span { animation-delay: .12s; } .h-hero .ln:nth-child(3) > span { animation-delay: .24s; }
    @keyframes rise { from { transform: translateY(105%); } }
  }
  .marquee { display: flex; align-items: center; overflow: hidden; }
  .marquee-track { display: flex; gap: 56px; width: max-content; padding: 24px 0; animation: slide 36s linear infinite; }
  .marquee.is-paused .marquee-track, .marquee:hover .marquee-track { animation-play-state: paused; }
  .marquee-track span { font: 400 clamp(22px, 2.4vw, 32px)/1 var(--serif); color: var(--butter); white-space: nowrap; }
  .marquee-track span::after { content: "✦"; margin-left: 56px; font: 14px var(--sans); vertical-align: 6px; }
  .marquee-btn { flex: none; margin: 0 var(--pad-x) 0 16px; min-height: 44px; padding: 0 16px; border: 1px solid rgba(244, 227, 161, .4); background: none; color: var(--butter); font: 600 11px var(--sans); letter-spacing: 2px; text-transform: uppercase; cursor: pointer; }
  @keyframes slide { to { transform: translateX(-50%); } }
  .open { display: flex; flex-direction: column; gap: 12px; }
  .open article { flex: 1; padding: clamp(36px, 4vw, 56px) clamp(24px, 3.4vw, 48px); display: flex; flex-direction: column; gap: 20px; transition: flex-grow .8s var(--ease); }
  .open .more { display: grid; grid-template-rows: 1fr; transition: grid-template-rows .8s var(--ease), opacity .6s; }
  .open .more > div { overflow: hidden; display: flex; flex-direction: column; gap: 20px; }
  .open .btn { align-self: flex-start; }
  @media (min-width: 960px) {
    .open { flex-direction: row; min-height: 560px; }
    .open article:hover, .open article:focus-within { flex-grow: 1.7; }
    .open:hover article:not(:hover):not(:focus-within) .more { grid-template-rows: 0fr; opacity: .2; }
  }
  .plan { position: relative; margin-top: 72px; }
  .plan-line { position: absolute; left: 0; right: 0; top: 11px; height: 1px; background: rgba(244, 227, 161, .25); }
  .plan-line::after { content: ""; position: absolute; inset: 0; background: var(--butter); transform: scaleX(0); transform-origin: left; transition: transform 2.4s var(--ease); }
  .plan.is-in .plan-line::after { transform: scaleX(1); }
  .plan ol { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(2, 1fr); gap: 40px 24px; position: relative; }
  .plan li { display: flex; flex-direction: column; gap: 8px; }
  .plan li::before { content: ""; width: 23px; height: 23px; border-radius: 50%; border: 1px solid var(--butter); background: var(--aubergine); margin-bottom: 14px; transition: background-color .6s; transition-delay: calc(var(--i, 0) * 380ms + 200ms); }
  .plan.is-in li::before { background: var(--butter); }
  .plan strong { font: var(--hw) 22px/1.2 var(--serif); color: var(--creme); }
  .plan em { font-style: normal; color: var(--sand); }
  @media (min-width: 900px) { .plan ol { grid-template-columns: repeat(6, 1fr); } }
  @media (max-width: 899px) { .plan-line { display: none; } }
  .about { display: grid; gap: 56px; align-items: center; }
  .about .pic { aspect-ratio: 4 / 5; }
  .about .big { font: 400 clamp(34px, 4.2vw, 60px)/1.1 var(--serif); color: var(--creme); }
  @media (min-width: 900px) { .about { grid-template-columns: minmax(0, 7fr) minmax(0, 4fr); gap: 96px; } }"""
k3_h1 = '<h1 class="h-hero"><span class="ln"><span>Niemand bucht ein</span></span><span class="ln"><span>Coaching-Angebot.</span></span><span class="ln"><span><i>Sie buchen dich.</i></span></span></h1>'
def open_card(cls, tag, h, items, btn):
    return f'<article class="s {cls}" tabindex="-1"><span class="tag">{tag}</span><h3 class="h3">{h}</h3><div class="more"><div>{rows(items)}<a class="btn" href="#">{btn}</a></div></div></article>'
k3 = hero(h1=k3_h1) + f"""<div class="marquee s s-bur" id="laufband" aria-label="Deine Story, deine Haltung, dein Vibe, deine Personal Brand">
  <div class="marquee-track" aria-hidden="true">""" + "".join(f"<span>{w}</span>" for w in WORDS * 4) + """</div>
  <button class="marquee-btn" type="button" data-marquee-toggle aria-controls="laufband" aria-pressed="false">Pause</button>
</div>

<section class="section s s-cre" id="wo">
  <div class="wrap">
    <div class="stack reveal" style="margin-bottom:56px">""" + kicker('01', 'Wo stehst du gerade?') + f"""<h2 class="h2" style="max-width:20ch">{H_WO}</h2></div>
    <div class="open">{open_card('s-aub', 'Business is Calling · Neubau', H_NEU, NEUBAU, 'Zum Neubau')}{open_card('s-bur', 'Business is Calling · Umbau', H_UM, UMBAU, 'Zum Umbau')}</div>
  </div>
</section>

<section class="section s s-aub">
  <div class="wrap">
    <div class="split split-6-5 reveal"><div class="stack">{kicker('02', 'Das mache ich anders')}<h2 class="h2">{H_VILLA}</h2></div><p class="lead">{P_VILLA}</p></div>
    <div class="plan" data-watch><div class="plan-line" aria-hidden="true"></div>
      <ol aria-label="Die Brand-Villa, Schritt für Schritt">""" + "".join(f'<li style="--i:{i}"><span class="tag">{a}</span><strong>{b}</strong><em>{c}</em></li>' for i, (a, b, c) in enumerate(FLOORS)) + """</ol>
    </div>
  </div>
</section>

""" + results("s-cre", "03") + ways("s-bur", "04", ("s-cre", "s-but", "s-aub")) + f"""
<section class="section s s-aub">
  <div class="wrap about">
    <div class="stack reveal" style="gap:28px">
      {kicker('05', 'Über mich')}
      <p class="big">{ABOUT_H.replace('<i>', '<i class="accent">')}</p>
      <p class="lead">{ABOUT_P}</p>
      <p class="accent" style="font:400 clamp(20px,1.9vw,24px)/1.4 var(--serif)">{ABOUT_Q}</p>
      <a class="link" href="#">Meine ganze Story</a>
    </div>
    <div class="pic reveal">{KAFFEE}</div>
  </div>
</section>

""" + events("bur", "06") + podcast("s-aub", "07") + closing()
page("3-bewegung", "Konzept 3 · Bewegung", "E", k3_style, k3, body_class="no-italic")

# ---------------------------------------------------------------- Konzept 4 · Bento
k4_style = """  /* Konzept 4 · Bento: nach dem Hero alles auf einen Blick in Kacheln verschiedener Farben,
     die Brand-Villa als Kachelhaus, unten das Fundament. */
  .quick { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 8px; }
  .quick a { display: inline-flex; align-items: center; gap: 10px; min-height: 44px; padding: 0 16px; border: 1px solid rgba(244, 227, 161, .35); text-decoration: none; font: 400 14px var(--sans); color: var(--sand); background: rgba(45, 19, 48, .5); transition: border-color .4s, background-color .4s; }
  .quick a:hover { border-color: var(--butter); background: var(--aubergine); }
  .quick b { font: var(--hw) 17px var(--serif); color: var(--butter); }
  .bento { display: grid; gap: 14px; grid-template-columns: 1fr; }
  .tile { position: relative; overflow: hidden; padding: clamp(28px, 3vw, 44px); display: flex; flex-direction: column; gap: 16px; min-height: 260px; text-decoration: none; transition: transform .45s var(--ease); }
  a.tile:hover, .tile:has(a:hover) { transform: translateY(-2px); }
  .tile h3 { font-size: clamp(24px, 2.4vw, 34px); line-height: 1.1; }
  .tile .foot { margin-top: auto; display: flex; flex-wrap: wrap; gap: 4px 20px; }
  .tile.photo { color: var(--sand); justify-content: flex-end; min-height: 420px; }
  .tile.photo img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; transition: transform 1.2s var(--ease); }
  .tile.photo:hover img { transform: scale(1.03); }
  .tile.photo::before { content: ""; position: absolute; inset: 0; z-index: 1; background: linear-gradient(0deg, rgba(94, 19, 40, .95) 20%, rgba(94, 19, 40, .45) 60%, rgba(94, 19, 40, .15)); }
  .tile.photo > :not(img) { position: relative; z-index: 2; }
  .tile .cover { width: 100%; aspect-ratio: 16 / 9; object-fit: cover; }
  @media (min-width: 760px) { .bento { grid-template-columns: repeat(6, 1fr); } .t-6 { grid-column: span 6; } .t-3 { grid-column: span 3; } .t-2 { grid-column: span 3; } .t-4 { grid-column: span 6; } }
  @media (min-width: 1100px) { .bento { grid-template-columns: repeat(12, 1fr); } .t-6 { grid-column: span 6; } .t-4 { grid-column: span 4; } .t-7 { grid-column: span 7; } .t-5 { grid-column: span 5; } .t-2 { grid-column: span 4; } }
  .house { display: grid; gap: 10px; grid-template-columns: repeat(2, 1fr); max-width: 980px; margin: 56px auto 0; list-style: none; padding: 0; }
  .house li { padding: 24px; display: flex; flex-direction: column; gap: 6px; min-height: 140px; justify-content: flex-end; transition: transform .45s var(--ease); }
  .house li:hover { transform: translateY(-2px); }
  .house .wide { grid-column: 1 / -1; }
  .house .base { min-height: 110px; }
  .house strong { font: var(--hw) 22px/1.2 var(--serif); color: var(--fg); }
  .house em { font: italic 400 16px/1.3 var(--serif); }
  .roof { clip-path: polygon(50% 0, 100% 62%, 100% 100%, 0 100%, 0 62%); min-height: 190px !important; text-align: center; align-items: center; }
  .about { display: grid; gap: 14px; }
  .about .pic { min-height: 420px; }
  .about .card { padding: clamp(36px, 4.4vw, 64px); display: flex; flex-direction: column; gap: 24px; }
  @media (min-width: 900px) { .about { grid-template-columns: minmax(0, 5fr) minmax(0, 7fr); } }"""
FLOOR_COLORS = ["s-pfl", "s-aub", "s-pfl", "s-aub", "s-pfl", "s-but"]
house_order = [5, 2, 3, 4, 0, 1]  # Dach oben, dann Salon/Balkon/…, Fundament unten
house_items = []
# Reihen von oben: Dach | Salon, Balkon, Wohnzimmer | Fundament, Empfang
layout = [(5, "s-but roof wide"), (4, "s-pfl"), (3, "s-aub"), (2, "s-aub"), (1, "s-pfl"), (0, "s-cre wide base")]
k4_house = "".join(f'<li class="s {c}"><span class="tag">{FLOORS[i][0]}</span><strong>{FLOORS[i][1]}</strong><em>{FLOORS[i][2]}</em></li>' for i, c in layout)
k4 = hero(extra='\n      <div class="quick"><a href="#wo"><b>Neubau</b> Du startest gerade</a><a href="#wo"><b>Umbau</b> Du bist sichtbar</a></div>') + band() + f"""
<section class="section s s-cre" id="wo">
  <div class="wrap">
    <div class="stack reveal" style="margin-bottom:48px">{kicker('01', 'Alles auf einen Blick')}<h2 class="h2" style="max-width:20ch">{H_WO}</h2></div>
    <div class="bento" data-stagger>
      <article class="tile s s-aub t-6"><span class="tag">Business is Calling · Neubau</span><h3>{H_NEU}</h3>{rows(NEUBAU)}<div class="foot"><a class="btn" href="#">Zum Neubau</a></div></article>
      <article class="tile s s-bur t-6"><span class="tag">Business is Calling · Umbau</span><h3>{H_UM}</h3>{rows(UMBAU)}<div class="foot"><a class="btn" href="#">Zum Umbau</a></div></article>
      <article class="tile s s-but t-4"><span class="tag">I · Kostenlos</span><h3>Free Guide <i>Warum ich dir folge und buche</i></h3><p>Für dich, wenn du erst mal allein checken willst, wie dein Instagram auf deine Wunschkundin wirkt.</p><div class="foot"><a class="link" href="#">Guide holen</a></div></article>
      <article class="tile s s-aub t-4"><span class="tag">II · Kostenlos · 45 Minuten · Zoom</span><h3>Strategie-Infocall <i>nur für dich</i></h3><p>Für dich, wenn du wissen willst, was dir gerade im Weg steht und ob Neubau oder Umbau zu dir passt.</p><div class="foot"><a class="link" href="#">Infocall buchen</a></div></article>
      <article class="tile s s-bur t-4"><span class="tag">III · 1:1 Mentoring</span><h3>Business is Calling <i>Neubau oder Umbau</i></h3><p>Für dich, wenn du es jetzt richtig angehen willst und bereit bist, die Extra-Meile zu gehen.</p><div class="foot"><a class="link" href="#">Neubau</a><a class="link" href="#">Umbau</a></div></article>
      <a class="tile photo s s-bur t-7" href="#"><img src="../img/kerzen.jpg" alt="Kerzenlicht an einem gedeckten Tisch bei einem Retreat-Abend" width="1600" height="924" loading="lazy"><span class="tag">Veranstaltungen</span><h3>Workshops, Events und Retreats. <i>Nicht zuhören, sondern umsetzen.</i></h3><span class="link">Zu den Terminen</span></a>
      <a class="tile s s-aub t-5" href="#podcast"><img class="cover" src="../img/podcast-1.jpg" alt="" width="624" height="351" loading="lazy"><span class="tag">Podcast</span><h3>Love Yourself <i>Speak Yourself</i></h3><span class="link">Reinhören</span></a>
    </div>
  </div>
</section>

<section class="section s s-bur">
  <div class="wrap">
    <div class="split split-6-5 reveal"><div class="stack">{kicker('02', 'Das mache ich anders')}<h2 class="h2">{H_VILLA}</h2></div><p class="lead">{P_VILLA}</p></div>
    <ol class="house" aria-label="Die Brand-Villa als Haus, oben das Dach, unten das Fundament" data-stagger="reverse">{k4_house}</ol>
  </div>
</section>

""" + results("s-aub", "03") + f"""
<section class="section s s-cre">
  <div class="wrap about">
    <div class="pic reveal">{KAFFEE}</div>
    <div class="card s s-aub reveal">
      {kicker('04', 'Über mich')}
      <h2 class="h3">{ABOUT_H}</h2>
      <p>{ABOUT_P}</p>
      <p class="accent" style="font:italic 400 clamp(20px,1.9vw,24px)/1.4 var(--serif)">{ABOUT_Q}</p>
      <a class="link" href="#">Meine ganze Story</a>
    </div>
  </div>
</section>

""" + podcast("s-aub", "05") + closing()
page("4-bento", "Konzept 4 · Bento", "A", k4_style, k4)

# ---------------------------------------------------------------- Konzept 5 · Kapitel
k5_style = """  /* Konzept 5 · Kapitel: Lesefortschritt in der Kopfzeile, Kapitelpunkte am rechten Rand,
     Ausgangslagen als zwei Bildschirmhälften, Brand-Villa als waagerechte Leiste zum Durchblättern. */
  .dots { position: fixed; right: 20px; top: 50%; transform: translateY(-50%); z-index: 30; display: none; flex-direction: column; gap: 6px; list-style: none; margin: 0; padding: 10px 8px; background: rgba(45, 19, 48, .55); border-radius: 999px; }
  .dots a { position: relative; display: grid; place-items: center; width: 28px; height: 28px; text-decoration: none; }
  .dots a::before { content: ""; width: 8px; height: 8px; border-radius: 50%; border: 1px solid var(--butter); transition: background-color .4s, transform .4s; }
  .dots a.is-active::before { background: var(--butter); transform: scale(1.3); }
  .dots span { position: absolute; right: 36px; white-space: nowrap; padding: 6px 10px; background: var(--aubergine); color: var(--sand); font: 400 12px var(--sans); opacity: 0; pointer-events: none; transition: opacity .3s; }
  .dots a:hover span, .dots a:focus-visible span { opacity: 1; }
  @media (min-width: 1100px) { .dots { display: flex; } }
  .halves { display: grid; }
  .half { padding: var(--pad-y) var(--pad-x); display: flex; flex-direction: column; gap: 22px; transition: background-color .6s; }
  .half .btn { align-self: flex-start; margin-top: 12px; }
  .half.s-cre:hover { background: var(--sand); }
  .half.s-bur:hover { background: #6A1830; }
  @media (min-width: 900px) { .halves { grid-template-columns: 1fr 1fr; } .half:first-child { padding-left: max(var(--pad-x), calc((100vw - var(--max)) / 2 + var(--pad-x))); } .half:last-child { padding-right: max(var(--pad-x), calc((100vw - var(--max)) / 2 + var(--pad-x))); } }
  .rail-head { display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; flex-wrap: wrap; margin-bottom: 40px; }
  .rail-btns { display: flex; gap: 8px; }
  .rail-btns button { width: 52px; height: 52px; border: 1px solid rgba(244, 227, 161, .4); background: none; color: var(--butter); font: 20px var(--sans); cursor: pointer; transition: background-color .3s, color .3s; }
  .rail-btns button:hover { background: var(--butter); color: var(--aubergine); }
  .rail { display: grid; grid-auto-flow: column; grid-auto-columns: minmax(250px, 1fr); gap: 14px; overflow-x: auto; scroll-snap-type: x mandatory; padding-bottom: 16px; scrollbar-width: thin; scrollbar-color: var(--butter) transparent; list-style: none; margin: 0; padding-left: 0; }
  .rail li { scroll-snap-align: start; padding: 32px 28px; display: flex; flex-direction: column; justify-content: flex-end; gap: 10px; transition: transform .45s var(--ease); }
  .rail li:hover { transform: translateY(-2px); }
  .rail li:nth-child(1) { min-height: 240px; } .rail li:nth-child(2) { min-height: 270px; } .rail li:nth-child(3) { min-height: 300px; }
  .rail li:nth-child(4) { min-height: 330px; } .rail li:nth-child(5) { min-height: 360px; } .rail li:nth-child(6) { min-height: 390px; }
  .rail { align-items: end; }
  .rail .n { font: italic 400 64px/1 var(--serif); color: var(--accent); }
  .rail strong { font: var(--hw) 24px/1.2 var(--serif); color: var(--fg); }
  .rail em { font: italic 400 17px/1.3 var(--serif); }
  @media (min-width: 1200px) { .rail { grid-auto-columns: calc((100% - 70px) / 6); } .rail-btns { display: none; } }
  .about { display: grid; gap: 56px; align-items: center; }
  .about .pic { aspect-ratio: 3 / 4; }
  .about .pull { font: italic 400 clamp(30px, 3.6vw, 52px)/1.12 var(--serif); color: var(--aubergine); }
  .about .pull i { color: var(--burgundy); }
  @media (min-width: 900px) { .about { grid-template-columns: minmax(0, 4fr) minmax(0, 7fr); gap: 88px; } }"""
CHAPTERS = [("start", "Start"), ("wo", "Wo stehst du?"), ("anders", "Das mache ich anders"), ("ende", "Was du am Ende kannst"), ("weg", "Dein Weg"), ("ich", "Über mich"), ("events", "Veranstaltungen"), ("podcast", "Podcast")]
dots = '<ol class="dots" aria-label="Kapitel">' + "".join(f'<li><a href="#{i}" data-dot="{i}"><span>{t}</span></a></li>' for i, t in CHAPTERS) + "</ol>\n"
rail_items = "".join(f'<li class="s {c}"><span class="n" aria-hidden="true">{n}</span><span class="tag">{a}</span><strong>{b}</strong><em>{e}</em></li>'
                     for (a, b, e), c, n in zip(FLOORS, ["s-pfl", "s-bur", "s-pfl", "s-bur", "s-pfl", "s-but"], ["0", "1", "2", "3", "4", "5"]))
k5 = dots + hero() + band() + f"""
<section class="halves" id="wo">
  <article class="half s s-cre reveal">{kicker('01', 'Neubau')}<h2 class="h2" style="font-size:clamp(32px,3.6vw,52px)">{H_NEU}</h2>{rows(NEUBAU)}<a class="btn" href="#">Zum Neubau</a></article>
  <article class="half s s-bur reveal">{kicker('', 'Umbau')}<h2 class="h2" style="font-size:clamp(32px,3.6vw,52px)">{H_UM}</h2>{rows(UMBAU)}<a class="btn" href="#">Zum Umbau</a></article>
</section>

<section class="section s s-aub" id="anders">
  <div class="wrap" data-rail>
    <div class="split split-6-5 reveal" style="margin-bottom:56px"><div class="stack">{kicker('02', 'Das mache ich anders')}<h2 class="h2">{H_VILLA}</h2></div><p class="lead">{P_VILLA}</p></div>
    <div class="rail-head"><p class="tag">Die Brand-Villa · vom Fundament zum Dach</p><div class="rail-btns"><button type="button" data-dir="-1" aria-label="Zurück">←</button><button type="button" data-dir="1" aria-label="Weiter">→</button></div></div>
    <ol class="rail" aria-label="Die Brand-Villa" data-stagger>{rail_items}</ol>
  </div>
</section>

""".replace('<section class="section s s-aub" id="anders">', '<section class="section s s-aub" id="anders">') + results("s-cre", "03").replace('<section class="section s s-cre">', '<section class="section s s-cre" id="ende">', 1) + ways("s-aub", "04", ("s-cre", "s-but", "s-bur")).replace('<section class="section s s-aub">', '<section class="section s s-aub" id="weg">', 1) + f"""
<section class="section s s-cre" id="ich">
  <div class="wrap about">
    <div class="pic reveal">{KAFFEE}</div>
    <div class="stack reveal" style="gap:28px">
      {kicker('05', 'Über mich')}
      <p class="pull">{ABOUT_H}</p>
      <p>{ABOUT_P}</p>
      <p class="muted">{ABOUT_Q}</p>
      <a class="link" href="#">Meine ganze Story</a>
    </div>
  </div>
</section>

""" + events("bur", "06").replace('<section class="events s s-bur">', '<section class="events s s-bur" id="events">', 1) + podcast("s-aub", "07") + closing()
k5_tail = """
<script>
  // Kapitelpunkte rechts zeigen, wo man gerade ist
  {
    const dots = document.querySelectorAll('[data-dot]');
    const watch = new IntersectionObserver((entries) => entries.forEach((e) => {
      if (!e.isIntersecting) return;
      dots.forEach((d) => d.classList.toggle('is-active', d.dataset.dot === e.target.id));
    }), { rootMargin: '-45% 0px -50% 0px' });
    dots.forEach((d) => { const s = document.getElementById(d.dataset.dot); if (s) watch.observe(s); });
  }
</script>"""
page("5-kapitel", "Konzept 5 · Kapitel", "B", k5_style, k5, progress=True, tail=k5_tail)
print("ok")
