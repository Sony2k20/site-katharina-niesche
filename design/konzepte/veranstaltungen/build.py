"""Erzeugt die Konzepte der Veranstaltungsseite (Runde 1, 14.12.2026).

Aufruf: python3 build.py  (im Ordner design/konzepte/veranstaltungen)
Gemeinsame Teile stehen einmal hier, jede Seite setzt sie anders zusammen.
Inhalte zum Retreat aus „WORTHY PDF 2.pdf“, Fakten 1:1, Texte im Ton der Website.
"""
from pathlib import Path

HERE = Path(__file__).parent
W = "../../website"
BOOK = "https://boards.com/a/bauR4.bhmd1X?lang=de"
PDF = "https://drive.google.com/file/d/1MYcPs14KcWfKIjqhDV4vJE6Mmx-DE5-p/view?usp=sharing"

CONCEPTS = [
    ("1-programmheft.html", "1", "Programmheft", "Mit Veranstaltung",
     "Die Termine stehen wie in einem Programmheft untereinander. Links groß das Datum, in der Mitte was dich erwartet, rechts ein Bild. Im Hero zeichnet sich das Heft selbst auf."),
    ("2-tickets.html", "2", "Tickets", "Mit Veranstaltung",
     "Jede Veranstaltung ist ein gezeichnetes Ticket mit Abriss. Rechts auf dem Abschnitt stehen Datum, Preis und der Button. Hero mit großem Foto wie auf der Startseite."),
    ("3-zeitstrahl.html", "3", "Zeitstrahl", "Mit Veranstaltung",
     "Eine Linie durchs Jahr. Links von „Heute“ liegt der Rückblick, rechts das, was ansteht. Die Linie füllt sich beim Scrollen, die Termine hängen darüber und darunter."),
    ("4-gerade-ruhig.html", "4", "Gerade ruhig", "Ohne Veranstaltung",
     "Ehrlich gesagt, dass gerade nichts geplant ist, und direkt die Anmeldung im Hero. Daneben ein gezeichneter Kalender mit einem eingekreisten Tag. Darunter die drei Formate."),
    ("5-rueckblick.html", "5", "Rückblick", "Ohne Veranstaltung",
     "So sieht die Seite nach März aus. Oben steht, dass gerade nichts geplant ist, dann das WE ARE WORTHY Retreat als Rückblick mit Fotos und Stimmen, danach die Anmeldung."),
]


def head(title):
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Katharina Niesche</title>
<meta name="description" content="Webinare, Workshops und Retreats mit Katharina Niesche. Aktuell das WE ARE WORTHY Retreat vom 7. bis 10. März 2027 in der Oberlausitz.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="{W}/assets/tokens.css">
<link rel="stylesheet" href="{W}/assets/website.css">
<link rel="stylesheet" href="veranstaltungen.css">
<script src="{W}/assets/website.js" defer></script>
</head>
<body>
"""


HEADER = f"""<header class="header">
  <div class="wrap">
    <a class="logo" href="{W}/index.html">Katharina Niesche</a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav"><span aria-hidden="true"></span>Menü</button>
    <nav class="nav" id="nav" aria-label="Hauptnavigation"><div class="nav-drop"><button class="nav-drop-btn" type="button" aria-expanded="false" aria-controls="nav-angebote">1:1 Mentoring</button><div class="nav-drop-panel" id="nav-angebote"><a href="{W}/neubau.html">Business is Calling Neubau<small>Ready, dein Coaching-Business zu starten?</small></a><a href="{W}/umbau.html">Business is Calling Umbau<small>Ready, dein bestehendes Business zu schärfen?</small></a></div></div><a href="{W}/guide.html">Free Guide</a><a href="{W}/ueber-mich.html">Über mich</a><a href="#start" aria-current="page">Veranstaltungen</a><a class="cta" href="#">Strategie-Infocall</a></nav>
  </div>
</header>
"""

FOOTER = f"""<footer class="footer s s-nacht">
  <div class="wrap">
    <div class="footer-top"><span class="footer-name">Katharina <i>Niesche</i></span><span class="tag">Business-Mentorin für Coaches</span></div>
    <div class="footer-cols">
      <div><p class="tag">Seiten</p><a href="{W}/ueber-mich.html">Über mich</a><a href="{W}/neubau.html">1:1 Mentoring</a><a href="{W}/guide.html">Kostenfreier Guide</a><a href="#start">Veranstaltungen</a><a href="#">Mein Podcast</a></div>
      <div><p class="tag">Social Media</p><a href="https://www.instagram.com/katharinaniesche">Instagram</a><a href="https://open.spotify.com/show/3E35kanFLtbwVKBiv0YYSd">Spotify</a><a href="#">YouTube</a></div>
      <div><p class="tag">Rechtliches</p><a href="#">Datenschutzerklärung</a><a href="#">Impressum</a><span class="muted footer-copy">© 2026 Katharina Niesche</span></div>
    </div>
  </div>
</footer>
"""


def badge(num, name):
    return f'<div class="vs-badge"><span>Konzept <b>{num}</b> · {name}</span><a href="index.html">Alle Konzepte</a></div>\n'


def page(file, title, num, name, body):
    html = head(f"Veranstaltungen · Konzept {num} · {name}") + HEADER + "\n<main>\n" + body + "\n</main>\n\n" + FOOTER + badge(num, name) + "</body>\n</html>\n"
    (HERE / file).write_text(html, encoding="utf-8")


def h1(*lines):
    return '<h1 class="h-hero">' + "".join(f'<span class="ln"><span>{l}</span></span>' for l in lines) + "</h1>"


def img(src, alt, w, h, pos="50% 50%", cls="pic", extra=""):
    return f'<div class="{cls}"{extra}><img src="img/{src}" alt="{alt}" width="{w}" height="{h}" loading="lazy" style="object-position:{pos}"></div>'


# ---------- Inhalte ----------

HERO_LEAD = "Mal online und kompakt, mal mehrere Tage raus aus dem Alltag. Immer mit Frauen, die genauso viel Bock auf ihr Business haben wie du. Hier siehst du, was als Nächstes ansteht."
HERO_H1 = ("Webinare, Workshops", "und Retreats.", "<i>Mit Frauen wie dir.</i>")
HERO_ACTIONS = '<div class="actions"><a class="btn" href="#termine">Termine ansehen</a><a class="link link-quiet" href="#liste">Als Erste informiert werden</a></div>'

R_TEXT = "Vier Tage auf einem kleinen Hof in der Oberlausitz. Kein Business-Bootcamp und kein Wellnessurlaub, sondern Zeit, in der dein Kopf endlich leiser wird. Mit Meditation, Journaling, Kakaozeremonie, Vision Board Workshop und deinem eigenen Fotoshooting."
R_LINE = "4 Tage, die dich daran erinnern, dass dein Wert niemals von deiner Leistung abhängt."
W_TEXT = "Warum dir Leute folgen, aber nicht buchen. Und was du noch in derselben Woche an deinem Profil ändern kannst."

PLAKAT = ("worthy-plakat.jpg", "Plakat des WE ARE WORTHY Retreats mit Katharina Niesche und Saskia Hessbeck auf Burgundy", 787, 1400, "50% 0%")
WEB_IMG = ("katharina-perlen.jpg", "Katharina Niesche sitzt draußen an einem Tisch und fädelt lächelnd Perlen auf", 931, 1400, "50% 25%")

ph = '<span class="vs-ph">Beispiel</span>'


def signup(idp, title="Ich will dabei sein", inline=False):
    t = f'<p class="gd-form-title">{title}</p>' if title else ""
    cls = "gd-signup vs-inline" if inline else "gd-signup"
    return f"""<div class="{cls}" data-signup>
      {t}
      <form class="gd-form" action="#" method="post">
        <div class="gd-field"><label for="{idp}-vorname">Vorname*</label><input id="{idp}-vorname" name="vorname" type="text" autocomplete="given-name" required></div>
        <div class="gd-field"><label for="{idp}-mail">E-Mail-Adresse*</label><input id="{idp}-mail" name="email" type="email" autocomplete="email" required></div>
        <label class="gd-consent"><input type="checkbox" name="einwilligung" required><span class="gd-box" aria-hidden="true"></span>Ich möchte per Mail erfahren, wenn es neue Webinare, Workshops oder Retreats gibt. Abmelden kann ich mich jederzeit. Mehr dazu in der <a href="#">Datenschutzerklärung</a>.*</label>
        <button class="btn" type="submit">Als Erste informiert werden</button>
      </form>
      <div class="gd-done" hidden aria-live="polite"><p data-hello>Fast geschafft.</p><p>Schau in dein Postfach und bestätige deine Anmeldung. Dann bist du dabei, sobald der nächste Termin steht.</p><p class="gd-note">Keine Mail da? Schau auch im Spam-Ordner nach.</p></div>
    </div>"""


def liste(num, surface, idp="liste"):
    return f"""<section class="section s {surface}" id="liste">
  <div class="wrap vs-list-grid">
    <div class="stack stack-26 reveal">
      <p class="kicker"><span>{num}</span><span class="line"></span><span>Immer als Erste</span></p>
      <h2 class="h2">Du willst nichts verpassen? <i>Dann trag dich ein.</i></h2>
      <p class="lead">Du schaust ja nicht ständig auf dieser Seite vorbei. Deshalb bekommst du eine Mail, sobald ein neues Webinar, ein Workshop oder ein Retreat steht. Und zwar bevor ich es irgendwo anders ankündige.</p>
      <ul class="gd-points"><li>Neue Termine erfährst du als Erste.</li><li>Post nur, wenn es wirklich etwas Neues gibt.</li><li>Abmelden geht mit einem Klick.</li></ul>
    </div>
    <div class="reveal">{signup(idp)}</div>
  </div>
</section>
"""


MOSAIC = (
    '<div class="vs-mosaic" data-stagger>'
    + img("tafel.jpg", "Lange Tafel mit Kerzen und gelben Rosen, eine Hand gießt Wasser in ein Glas", 1065, 1600, "50% 50%", "pic tall")
    + img("kerzen-holz.jpg", "Brennende Kerzen auf einem Holzboden", 931, 1400, "50% 60%")
    + img("rose.jpg", "Eine gelbe Rose in einer Glasvase auf einem gedeckten Tisch", 931, 1400, "50% 40%", "pic tall")
    + img("katharina-sessel.jpg", "Katharina Niesche im Hängesessel mit einer Tasse in beiden Händen", 931, 1400, "50% 40%", "pic tall")
    + img("anstossen.jpg", "Mehrere Hände stoßen mit Gläsern über einem Tisch mit Kerzen an", 931, 1400, "50% 55%")
    + "</div>"
)


def vibe(num, surface):
    return f"""<section class="section s {surface}" id="vibe">
  <div class="wrap">
    <div class="split split-6-5 reveal">
      <div class="stack stack-26"><p class="kicker"><span>{num}</span><span class="line"></span><span>Der Vibe</span></p>
      <h2 class="h2">Kerzenlicht und lange Tafeln. <i>Und Gespräche, die hängen bleiben.</i></h2></div>
      <p class="lead">So fühlt sich ein Retreat für mich an. Ab März findest du hier Fotos und Stimmen von meinen eigenen Veranstaltungen. Den Anfang macht das WE ARE WORTHY Retreat.</p>
    </div>
    {MOSAIC}
  </div>
</section>
"""


CLOSING = """<section class="section s s-but">
  <div class="wrap closing reveal">
    <h2>Du willst jetzt loslegen? <i>Dann lass uns sprechen.</i></h2>
    <p class="promise">Im Strategie-Infocall schauen wir gemeinsam, wo dein Business gerade steht und was dein nächster Schritt ist.</p>
    <div class="closing-cta"><a class="btn" href="#">Strategie-Infocall buchen</a><span class="tag">Kostenlos · Unverbindlich · 45 Minuten · Zoom</span></div>
  </div>
</section>
"""


def hero_split(text_html, right_html, extra=""):
    return f"""<section class="vs-hero s s-aub" id="start">
  <div class="wrap vs-hero-grid">
    <div class="hero-text" data-enter>
      {text_html}
    </div>
    {right_html}
  </div>{extra}
</section>
"""


HERO_TEXT = (
    '<p class="kicker"><span class="line"></span><span>Veranstaltungen</span></p>\n      '
    + h1(*HERO_H1) + f'\n      <p class="lead">{HERO_LEAD}</p>\n      ' + HERO_ACTIONS
)

# ---------- Zeichnungen ----------

PROGRAMMHEFT = """<div class="vs-art" data-watch aria-hidden="true">
      <svg viewBox="0 0 400 500">
        <rect class="st" pathLength="1" style="--d:0" x="78" y="36" width="280" height="400" transform="rotate(5 218 236)"/>
        <g transform="rotate(-3 190 250)">
          <rect class="bg" x="50" y="50" width="280" height="400"/>
          <rect class="st" pathLength="1" style="--d:1" x="50" y="50" width="280" height="400"/>
          <text class="t-label fade" style="--d:2" x="80" y="92">PROGRAMM</text>
          <text class="t-serif fade" style="--d:2" x="80" y="134">2027</text>
          <circle class="st-acc" pathLength="1" style="--d:2" cx="288" cy="104" r="24"/>
          <text class="t-label fade" style="--d:3" x="288" y="108" text-anchor="middle">✦</text>
          <line class="st" pathLength="1" style="--d:2" x1="80" y1="156" x2="300" y2="156"/>
          <circle class="st-acc" pathLength="1" style="--d:3" cx="86" cy="190" r="4"/>
          <text class="t-label fade" style="--d:3" x="102" y="194">7.–10. MÄRZ</text>
          <text class="t-small fade" style="--d:3" x="102" y="216">WE ARE WORTHY Retreat</text>
          <line class="st" pathLength="1" style="--d:3" x1="80" y1="238" x2="300" y2="238"/>
          <circle class="st-acc" pathLength="1" style="--d:4" cx="86" cy="270" r="4"/>
          <text class="t-label fade" style="--d:4" x="102" y="274">22. APRIL</text>
          <text class="t-small fade" style="--d:4" x="102" y="296">Webinar</text>
          <line class="st" pathLength="1" style="--d:4" x1="80" y1="318" x2="300" y2="318"/>
          <circle class="st" pathLength="1" style="--d:5" cx="86" cy="350" r="4"/>
          <text class="t-label fade" style="--d:5" x="102" y="354">BALD</text>
          <text class="t-small fade" style="--d:5" x="102" y="376">Mehr folgt …</text>
          <line class="st" pathLength="1" style="--d:5" x1="80" y1="398" x2="300" y2="398"/>
          <text class="t-label fade" style="--d:6" x="190" y="430" text-anchor="middle">KATHARINA NIESCHE</text>
        </g>
      </svg>
    </div>"""


def kalender():
    days = []
    for r in range(5):
        for c in range(7):
            x, y = 76 + c * 42, 196 + r * 40
            if (r, c) == (2, 4):
                continue
            days.append(f'<circle class="dot fade" style="--d:3" cx="{x}" cy="{y}" r="2.4"/>')
    heads = "".join(f'<text class="t-label fade" style="--d:2" x="{76 + i * 42}" y="164" text-anchor="middle">{d}</text>' for i, d in enumerate("MDMDFSS"))
    return f"""<div class="vs-art" data-watch aria-hidden="true">
      <svg viewBox="0 0 400 440">
        <rect class="bg" x="40" y="62" width="320" height="340"/>
        <rect class="st" pathLength="1" style="--d:0" x="40" y="62" width="320" height="340"/>
        <rect class="st-acc" pathLength="1" style="--d:1" x="112" y="40" width="12" height="40" rx="6"/>
        <rect class="st-acc" pathLength="1" style="--d:1" x="276" y="40" width="12" height="40" rx="6"/>
        <line class="st" pathLength="1" style="--d:1" x1="40" y1="134" x2="360" y2="134"/>
        <text class="t-serif fade" style="--d:2" x="70" y="114">Bald</text>
        <text class="t-label fade" style="--d:2" x="330" y="110" text-anchor="end">2027</text>
        {heads}
        {''.join(days)}
        <text class="t-big fade" style="--d:5" x="244" y="296" text-anchor="middle">?</text>
        <path class="st-acc" pathLength="1" style="--d:4" d="M262 262 C 236 244, 210 254, 212 278 C 214 302, 252 306, 270 290 C 284 276, 276 252, 252 248"/>
      </svg>
    </div>"""


# ---------- Konzept 1 · Programmheft ----------

def prog_row(date, date_sub, tags, title, line, text, meta, actions, pic):
    return f"""<li><div class="vs-prog-row">
        <div class="vs-date"><b>{date}</b><span>{date_sub}</span></div>
        <div class="vs-body">
          <div class="vs-tagrow">{tags}</div>
          <h3 class="vs-title">{title}</h3>
          {f'<p class="vs-line">{line}</p>' if line else ''}
          <p>{text}</p>
          <ul class="vs-meta">{''.join(f'<li>{m}</li>' for m in meta)}</ul>
          <div class="actions">{actions}</div>
        </div>
        {pic}
      </div></li>"""


def konzept1():
    rows = prog_row(
        "7.–10.", "März 2027 · So. bis Mi.",
        '<span class="tag">Retreat · 4 Tage · vor Ort</span>',
        "WE ARE WORTHY Retreat", R_LINE, R_TEXT,
        ["Hof EselGlück, Reichenbach (Oberlausitz)", "Max. 6 Frauen", "999 € all inclusive", "Mit Saskia Hessbeck"],
        f'<a class="btn" href="#">Alle Infos zum Retreat</a><a class="link link-quiet" href="{BOOK}" rel="noopener">I\'M WORTHY · Direkt buchen</a>',
        img(*PLAKAT),
    ) + prog_row(
        "22.", "April 2027 · Do. · 19 Uhr",
        f'<span class="tag">Webinar · 60 Minuten · online</span>{ph}',
        "Gesehen, aber nicht gebucht?", "", W_TEXT,
        ["Online per Zoom", "Kostenlos"],
        '<a class="btn" href="#">Platz sichern</a><a class="link link-quiet" href="#">Mehr erfahren</a>',
        img(*WEB_IMG),
    )
    body = hero_split(HERO_TEXT, PROGRAMMHEFT)
    body += f"""
<section class="section s s-egg" id="termine">
  <div class="wrap">
    <div class="split split-6-5 section-head-lg reveal">
      <div class="stack stack-26"><p class="kicker"><span>01</span><span class="line"></span><span>Programm 2027</span></p>
      <h2 class="h2">Das steht an. <i>Such dir aus, was zu dir passt.</i></h2></div>
      <p class="lead">Jeder Termin hat eine eigene Seite mit allen Infos. Dort siehst du auch, für wen er gedacht ist und was du am Ende davon hast.</p>
    </div>
    <ol class="vs-prog" data-stagger>
      {rows}
    </ol>
    <p class="vs-prog-note reveal">Vergangene Veranstaltungen findest du ab März 2027 hier im Rückblick.</p>
  </div>
</section>
""" + liste("02", "s-bur") + vibe("03", "s-aub") + CLOSING
    page("1-programmheft.html", "", "1", "Programmheft", body)


# ---------- Konzept 2 · Tickets ----------

def ticket(pic, tags, title, line, text, facts, date, price, price_sub, btn, note, link):
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
    return f"""<article class="vs-ticket reveal">
      {pic}
      <div class="vs-t-body">
        <div class="vs-tagrow">{tags}</div>
        <h3 class="vs-title">{title}</h3>
        {f'<p class="vs-line">{line}</p>' if line else ''}
        <p>{text}</p>
        <dl class="vs-facts">{dl}</dl>
      </div>
      <div class="vs-t-stub">
        <span class="tag">Dein Platz</span>
        <span class="vs-t-date">{date}</span>
        <span class="vs-t-price">{price}<small>{price_sub}</small></span>
        {btn}
        {f'<p class="note">{note}</p>' if note else ''}
        {link}
      </div>
    </article>"""


def konzept2():
    t1 = ticket(
        img(*PLAKAT), '<span class="tag">Retreat · 4 Tage · vor Ort</span>',
        "WE ARE WORTHY Retreat", R_LINE, R_TEXT,
        [("Wann", "So., 7. März, 17 Uhr bis Mi., 10. März 2027, 12 Uhr"), ("Wo", "Hof EselGlück, Reichenbach in der Oberlausitz"), ("Für wen", "Max. 6 Frauen, die ihr Business lieben und mal abschalten wollen"), ("Mit", "Saskia Hessbeck und Katharina Niesche")],
        "7.–10. März", "999 €", "all inclusive, inkl. MwSt.",
        f'<a class="btn" href="{BOOK}" rel="noopener">I\'M WORTHY</a>', "Zur Buchungsseite",
        '<a class="link" href="#">Alle Infos</a>',
    )
    t2 = ticket(
        img(*WEB_IMG), f'<span class="tag">Webinar · 60 Minuten · online</span>{ph}',
        "Gesehen, aber nicht gebucht?", "", W_TEXT,
        [("Wann", "Do., 22. April 2027, 19 Uhr"), ("Wo", "Online per Zoom"), ("Für wen", "Coaches mit Profil, die gesehen, aber kaum gebucht werden"), ("Mit", "Katharina Niesche")],
        "22. April", "Kostenlos", "mit Anmeldung",
        '<a class="btn" href="#">Platz sichern</a>', "",
        '<a class="link" href="#">Mehr erfahren</a>',
    )
    body = f"""<section class="hero s s-aub" id="start">
  <div class="hero-photo"><img src="img/tafel.jpg" alt="Lange Tafel mit Kerzen und gelben Rosen, eine Hand gießt Wasser in ein Glas" width="1065" height="1600" style="object-position:50% 45%" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-text" data-enter>
      {HERO_TEXT}
    </div>
  </div>
</section>

<section class="section s s-bur" id="termine">
  <div class="wrap">
    <div class="split split-6-5 section-head-lg reveal">
      <div class="stack stack-26"><p class="kicker"><span>01</span><span class="line"></span><span>Deine Tickets</span></p>
      <h2 class="h2">Das steht an. <i>Welches Ticket nimmst du?</i></h2></div>
      <p class="lead">Jeder Termin hat eine eigene Seite mit allen Infos. Auf dem Abriss siehst du sofort, wann es ist, was es kostet und wie du dabei bist.</p>
    </div>
    <div class="vs-tickets">
    {t1}
    {t2}
    </div>
  </div>
</section>
""" + liste("02", "s-egg") + vibe("03", "s-aub") + CLOSING
    page("2-tickets.html", "", "2", "Tickets", body)


# ---------- Konzept 3 · Zeitstrahl ----------

MONTHS = ["Nov", "Dez", "Jan 27", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]


def pos(month_idx, day):
    return round((month_idx + (day - 1) / 31) / 14 * 100, 1)


def konzept3():
    now = pos(1, 14)
    months = "".join(f'<li class="yr">{m}</li>' if m.startswith("Jan") else f"<li>{m}</li>" for m in MONTHS)
    body = hero_split(
        HERO_TEXT,
        img("anstossen.jpg", "Mehrere Hände stoßen mit Gläsern über einem Tisch mit Kerzen an", 931, 1400, "50% 55%", "pic vs-hero-pic reveal"),
    )
    body += f"""
<section class="section s s-bur" id="termine">
  <div class="wrap">
    <div class="split split-6-5 reveal">
      <div class="stack stack-26"><p class="kicker"><span>01</span><span class="line"></span><span>Dein Jahr 2027</span></p>
      <h2 class="h2">Was war, was kommt. <i>Alles auf einer Linie.</i></h2></div>
      <p class="lead">Rechts von heute steht, was ansteht. Links wächst mit jeder Veranstaltung der Rückblick. Jeder Termin führt zu einer eigenen Seite mit allen Infos.</p>
    </div>
    <div class="vs-tl" data-watch style="--now:{now}%">
      <div class="vs-tl-axis"></div>
      <ol class="vs-tl-months" aria-hidden="true">{months}</ol>
      <div class="vs-tl-now" aria-hidden="true"><span>Heute</span></div>
      <article class="vs-tl-item vs-tl-past is-down" style="--x:0%;--i:0">
        <span class="vs-tl-when">Vergangen</span>
        <p>Noch leer. Ab März steht hier, was wir schon zusammen erlebt haben.</p>
      </article>
      <article class="vs-tl-item is-up" style="--x:{pos(4, 7)}%;--i:1">
        <span class="vs-tl-when">7.–10. März 2027 · Retreat · Reichenbach</span>
        <h3 class="vs-title">WE ARE WORTHY Retreat</h3>
        <p>4 Tage auf dem Hof, max. 6 Frauen, 999 € all inclusive. Mit Saskia Hessbeck.</p>
        <div class="actions actions-links"><a class="link" href="#">Alle Infos</a><a class="link link-quiet" href="{BOOK}" rel="noopener">I'M WORTHY</a></div>
      </article>
      <article class="vs-tl-item is-down" style="--x:{pos(5, 22)}%;--i:2">
        <span class="vs-tl-when">22. April 2027 · Webinar · online {ph}</span>
        <h3 class="vs-title">Gesehen, aber nicht gebucht?</h3>
        <p>60 Minuten per Zoom, kostenlos.</p>
        <div class="actions actions-links"><a class="link" href="#">Mehr erfahren</a></div>
      </article>
    </div>
    <div class="vs-tl-more reveal"><span>Mehr Termine folgen im Laufe des Jahres.</span><a class="link" href="#liste">Als Erste davon erfahren</a></div>
  </div>
</section>
""" + liste("02", "s-egg") + vibe("03", "s-aub") + CLOSING
    page("3-zeitstrahl.html", "", "3", "Zeitstrahl", body)


# ---------- Konzept 4 · Gerade ruhig ----------

def konzept4():
    text = (
        '<p class="kicker"><span class="line"></span><span>Veranstaltungen</span></p>\n      '
        + h1("Gerade ist", "nichts geplant.", "<i>Aber da kommt was.</i>")
        + '\n      <p class="lead">Webinare, Workshops und Retreats plane ich mit Vorlauf und nur dann, wenn sie richtig gut werden. Trag dich ein und du erfährst als Erste, wann es wieder losgeht.</p>\n      '
        + signup("oben", title="", inline=True)
    )
    body = hero_split(text, kalender()).replace('class="vs-hero s s-aub"', 'class="vs-hero vs-hero-a s s-aub"')
    body += """
<section class="section s s-egg" id="formate">
  <div class="wrap">
    <div class="split split-6-5 section-head-lg reveal">
      <div class="stack stack-26"><p class="kicker"><span>01</span><span class="line"></span><span>Was es bei mir gibt</span></p>
      <h2 class="h2">Drei Formate. <i>Eins passt bestimmt zu dir.</i></h2></div>
      <p class="lead">Nicht jede Phase braucht dasselbe. Manchmal willst du nur kurz reinschnuppern, manchmal brauchst du Abstand vom Alltag, um wieder klar zu sehen.</p>
    </div>
    <ol class="vs-formats" data-stagger>
      <li><span class="tag">Online · kompakt</span><strong>Webinar</strong><p>Du lernst in kurzer Zeit ein Thema, das dich gerade weiterbringt, und stellst deine Fragen live. Ganz entspannt von zu Hause.</p><p class="for"><b>Für dich, wenn</b> du erst mal reinschnuppern willst, wie ich arbeite.</p></li>
      <li><span class="tag">Online oder vor Ort</span><strong>Workshop</strong><p>Nicht zuhören, sondern umsetzen. Du arbeitest direkt an deinem Business und gehst mit einem Ergebnis raus, das du am nächsten Tag nutzt.</p><p class="for"><b>Für dich, wenn</b> du an einer Baustelle endlich dranbleiben willst.</p></li>
      <li><span class="tag">Mehrere Tage · vor Ort</span><strong>Retreat</strong><p>Raus aus dem Alltag, mit wenigen Frauen an einem besonderen Ort. Zeit für Klarheit, Pausen und Gespräche, für die sonst kein Platz ist.</p><p class="for"><b>Für dich, wenn</b> du Abstand brauchst, um wieder klar zu sehen.</p></li>
    </ol>
  </div>
</section>
""" + vibe("02", "s-bur") + CLOSING
    page("4-gerade-ruhig.html", "", "4", "Gerade ruhig", body)


# ---------- Konzept 5 · Rückblick ----------

def konzept5():
    text = (
        '<p class="kicker"><span class="line"></span><span>Veranstaltungen</span></p>\n      '
        + h1("Gerade ist", "nichts geplant.", "<i>Schau, was schon war.</i>")
        + '\n      <p class="lead">Der nächste Termin steht noch nicht. Bis dahin siehst du hier, wie es bei meinen Veranstaltungen zugeht. Und wenn du als Erste erfahren willst, wann es weitergeht, trag dich ein.</p>\n      '
        + '<p class="vs-next"><span class="tag">Als Nächstes</span><b>Noch nichts geplant.</b> Neue Termine erfährst du zuerst per Mail.</p>\n      '
        + '<div class="actions"><a class="btn" href="#liste">Als Erste informiert werden</a><a class="link link-quiet" href="#rueckblick">Zum Rückblick</a></div>'
    )
    body = hero_split(text, img("katharina-sessel.jpg", "Katharina Niesche im Hängesessel mit einer Tasse in beiden Händen", 931, 1400, "50% 35%", "pic vs-hero-pic reveal")).replace('class="vs-hero s s-aub"', 'class="vs-hero vs-hero-a s s-aub"')
    mosaic = (
        '<div class="vs-mosaic" data-stagger>'
        + img("hof.jpg", "Der Hof in Reichenbach mit Wiese, Strohballen und einem weißen Haus mit rotem Dach", 1644, 1050, "50% 50%", "pic tall")
        + img("tafel.jpg", "Lange Tafel mit Kerzen und gelben Rosen", 1065, 1600, "50% 55%")
        + img("anstossen.jpg", "Hände stoßen mit Gläsern an", 931, 1400, "50% 55%", "pic tall")
        + img("oberlausitz.jpg", "Sonnenuntergang über den Hügeln der Oberlausitz", 1272, 474, "50% 50%")
        + img("kerzen-holz.jpg", "Brennende Kerzen auf Holz", 931, 1400, "50% 60%")
        + img("rose.jpg", "Gelbe Rose in einer Glasvase", 931, 1400, "50% 40%")
        + img("kerze-tisch.jpg", "Eine Kerze in einer Glasflasche auf einem gedeckten Tisch", 931, 1400, "50% 40%")
        + "</div>"
    )
    body += f"""
<section class="section s s-egg" id="rueckblick">
  <div class="wrap">
    <div class="vs-back">
      <div class="vs-back-text reveal">
        <p class="kicker"><span>01</span><span class="line"></span><span>Rückblick</span></p>
        <span class="tag">Retreat · März 2027 · Reichenbach</span>
        <h2 class="h2">WE ARE WORTHY Retreat. <i>Vier Tage auf dem Hof.</i></h2>
        <p>Hier stehen nach dem Retreat zwei, drei Sätze, wie die vier Tage waren. Was wir gemacht haben, was hängen geblieben ist und was die Frauen mit nach Hause genommen haben. <span class="vs-ph">Platzhalter</span></p>
        <ul class="vs-meta"><li>7. bis 10. März 2027</li><li>Hof EselGlück, Oberlausitz</li><li>Mit Saskia Hessbeck</li></ul>
        <div class="actions"><a class="link" href="#">Alle Fotos und Stimmen</a></div>
      </div>
      <div>
        {mosaic}
        <p class="vs-prog-note">Bis zum Retreat stehen hier Fotos vom Hof und Stimmungsbilder. <span class="vs-ph">Fotos folgen</span></p>
      </div>
    </div>
    <ol class="vs-voices" data-stagger>
      <li><p class="quote">Hier steht nach dem Retreat die Stimme einer Teilnehmerin. Ein, zwei Sätze, was sich für sie verändert hat.</p><span class="tag">Vorname · Coach für … <span class="vs-ph">Platzhalter</span></span></li>
      <li><p class="quote">Zweite Stimme. Am besten etwas Konkretes, zum Beispiel was sie seitdem anders macht.</p><span class="tag">Vorname · Coach für … <span class="vs-ph">Platzhalter</span></span></li>
      <li><p class="quote">Dritte Stimme. Gern auch, wie sich die Gruppe angefühlt hat.</p><span class="tag">Vorname · Coach für … <span class="vs-ph">Platzhalter</span></span></li>
    </ol>
  </div>
</section>
""" + liste("02", "s-bur") + CLOSING
    page("5-rueckblick.html", "", "5", "Rückblick", body)


# ---------- Runde 2 (16.12.2026) · Ticket in Farben, Rückblick mit entwertetem Ticket ----------

PODCAST = "https://open.spotify.com/episode/2x05VYYne0ABEeOwhpFQMq"
PIC_SWITCH = """<div class="vs-pick" role="group" aria-label="Bild im Ticket"><span>Bild</span><button type="button" data-pic="plakat" aria-pressed="true">Plakat</button><button type="button" data-pic="duo" aria-pressed="false">Ohne Text</button><button type="button" data-pic="fotos" aria-pressed="false">Eure Fotos</button></div>
<script>document.querySelectorAll('.vs-pick button').forEach(b=>b.addEventListener('click',()=>{document.body.dataset.pic=b.dataset.pic;document.querySelectorAll('.vs-pick button').forEach(x=>x.setAttribute('aria-pressed',x===b))}))</script>
"""


def retreat_pics():
    return (
        '<div class="vs-t-pic">'
        + img(*PLAKAT[:4], "50% 0%", "pic vs-pic-plakat")
        + img("worthy-duo.jpg", "Saskia Hessbeck lacht mit Blumen in der Hand, daneben lächelt Katharina Niesche in Weiß", 900, 1346, "50% 100%", "pic vs-pic-duo")
        + '<div class="pic vs-pic-fotos">'
        + '<img src="img/saskia.jpg" alt="Saskia Hessbeck fotografiert auf einer Sommerwiese" width="984" height="1431" loading="lazy" style="object-position:55% 30%">'
        + '<img src="img/katharina-treppe.jpg" alt="Katharina Niesche auf einer Steintreppe unter einem Baum" width="984" height="1431" loading="lazy" style="object-position:45% 25%">'
        + "</div></div>"
    )


def web_pic():
    return '<div class="vs-t-pic">' + img(*WEB_IMG) + "</div>"


def ticket2(pic, tags, title, line, text, facts, links, stub, cls=""):
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
    return f"""<article class="vs-ticket {cls} reveal">
      {pic}
      <div class="vs-t-body">
        <div class="vs-tagrow">{tags}</div>
        <h3 class="vs-title">{title}</h3>
        {f'<p class="vs-line">{line}</p>' if line else ''}
        <p>{text}</p>
        <dl class="vs-facts">{dl}</dl>
        {f'<div class="actions actions-links vs-t-links">{links}</div>' if links else ''}
      </div>
      <div class="vs-t-stub">{stub}</div>
    </article>"""


R_FACTS = [("Wann", "So., 7. März, 17 Uhr bis Mi., 10. März 2027, 12 Uhr"), ("Wo", "Hof EselGlück, Reichenbach in der Oberlausitz"), ("Für wen", "Max. 6 Frauen, die ihr Business lieben und mal abschalten wollen"), ("Mit", "Saskia Hessbeck und Katharina Niesche")]
R_LINKS = f'<a class="link" href="{PDF}" rel="noopener">Alle Infos als PDF</a><a class="link link-quiet" href="{PODCAST}" rel="noopener">Podcast-Folge mit Saskia</a>'


def retreat_ticket(cls=""):
    stub = f"""<span class="tag">Dein Platz</span>
        <span class="vs-t-date">7.–10. März</span>
        <span class="vs-t-price">999 €<small>all inclusive, inkl. MwSt.</small></span>
        <a class="btn" href="{BOOK}" rel="noopener">I'M WORTHY</a>
        <p class="note">Zur Buchungsseite</p>"""
    return ticket2(retreat_pics(), '<span class="tag">Retreat · 4 Tage · vor Ort</span>', "WE ARE WORTHY Retreat", R_LINE, R_TEXT, R_FACTS, R_LINKS, stub, cls)


def web_ticket(cls=""):
    stub = """<span class="tag">Dein Platz</span>
        <span class="vs-t-date">22. April</span>
        <span class="vs-t-price">Kostenlos<small>mit Anmeldung</small></span>
        <a class="btn" href="#">Platz sichern</a>
        <a class="link" href="#">Mehr erfahren</a>"""
    return ticket2(web_pic(), f'<span class="tag">Webinar · 60 Minuten · online</span>{ph}', "Gesehen, aber nicht gebucht?", "", W_TEXT,
                   [("Wann", "Do., 22. April 2027, 19 Uhr"), ("Wo", "Online per Zoom"), ("Für wen", "Coaches mit Profil, die gesehen, aber kaum gebucht werden"), ("Mit", "Katharina Niesche")], "", stub, cls)


PODCAST_STRIP = f"""<a class="vs-pod reveal" href="{PODCAST}" rel="noopener">
      <span class="vs-pod-play" aria-hidden="true"></span>
      <span class="vs-pod-text"><span class="tag">Lieber erst reinhören? · Podcast · 29 Min.</span><strong>Die Macht von Retreats. Unsere Erfahrungen und der Weg zum WE ARE WORTHY Retreat</strong><span>Saskia und ich erzählen, welche Retreats uns geprägt haben und wie unsere vier Tage auf dem Hof aussehen.</span></span>
      <span class="link">Auf Spotify hören</span>
    </a>"""


def tickets_page(file, num, name, hero_surface, sec_surface, mode, pod_strip, list_surface, vibe_surface):
    hero = f"""<section class="hero s {hero_surface}" id="start">
  <div class="hero-photo"><img src="img/tafel.jpg" alt="Lange Tafel mit Kerzen und gelben Rosen, eine Hand gießt Wasser in ein Glas" width="1065" height="1600" style="object-position:50% 45%" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-text" data-enter>
      {HERO_TEXT}
    </div>
  </div>
</section>
"""
    body = hero + f"""
<section class="section s {sec_surface}" id="termine">
  <div class="wrap">
    <div class="stack stack-26 section-head-lg vs-head-narrow reveal"><p class="kicker"><span>01</span><span class="line"></span><span>Deine Tickets</span></p>
      <h2 class="h2">Das steht an. <i>Welches Ticket nimmst du?</i></h2></div>
    <div class="vs-tickets {mode}">
    {retreat_ticket()}
    {web_ticket()}
    </div>
    {PODCAST_STRIP if pod_strip else ''}
  </div>
</section>
""" + liste("02", list_surface) + vibe("03", vibe_surface) + CLOSING
    page(file, "", num, name, body.replace("</main>", "") )
    f = HERE / file
    f.write_text(f.read_text(encoding="utf-8").replace("</body>", PIC_SWITCH + "</body>"), encoding="utf-8")


def stimmen():
    return f"""<div class="vs-voices2">
      <figure class="vs-v-big reveal">
        <div class="vs-v-foto" aria-hidden="true"><span class="vs-ph">Foto</span></div>
        <blockquote><p>„Hier steht nach dem Retreat die Stimme einer Teilnehmerin. Zwei, drei Sätze, was sich für sie verändert hat und was sie mitgenommen hat.“</p></blockquote>
        <figcaption><b>Vorname</b> <span class="vs-ph">Platzhalter</span></figcaption>
      </figure>
      <ol class="vs-v-small" data-stagger>
        <li><div class="vs-v-foto sm" aria-hidden="true"><span class="vs-ph">Foto</span></div><p class="quote">„Zweite Stimme. Kurz und konkret, zum Beispiel was sie seitdem anders macht.“</p><b>Vorname</b></li>
        <li><div class="vs-v-foto sm" aria-hidden="true"><span class="vs-ph">Foto</span></div><p class="quote">„Dritte Stimme. Gern, wie sich die Gruppe angefühlt hat.“</p><b>Vorname</b></li>
      </ol>
    </div>"""


def done_ticket(cls):
    stub = """<span class="vs-stamp" aria-hidden="true"><span>War dabei</span><b>März 2027</b></span>
        <span class="tag">Vorbei</span>
        <span class="vs-t-date">7.–10. März</span>
        <span class="vs-t-price">2027<small>Hof EselGlück, Oberlausitz</small></span>
        <a class="link" href="#stimmen">Fotos und Stimmen</a>"""
    pic = '<div class="vs-t-pic">' + img("hof.jpg", "Der Hof in Reichenbach mit Wiese, Strohballen und einem weißen Haus mit rotem Dach", 1644, 1050, "40% 50%") + "</div>"
    text = "Hier stehen nach dem Retreat zwei, drei Sätze, wie die vier Tage waren. Was wir gemacht haben, was hängen geblieben ist und was die Frauen mit nach Hause genommen haben."
    return ticket2(pic, '<span class="tag">Retreat · 4 Tage · vor Ort</span><span class="vs-ph">Platzhalter</span>', "WE ARE WORTHY Retreat", "", text,
                   [("Wann", "7. bis 10. März 2027"), ("Mit", "Saskia Hessbeck und Katharina Niesche")],
                   f'<a class="link link-quiet" href="{PODCAST}" rel="noopener">Podcast-Folge zum Retreat</a>', stub, cls)


def rueckblick_page(file, num, name, sec_surface, mode, list_surface):
    text = (
        '<p class="kicker"><span class="line"></span><span>Veranstaltungen</span></p>\n      '
        + h1("Gerade ist", "nichts geplant.", "<i>Schau, was schon war.</i>")
        + '\n      <p class="lead">Der nächste Termin steht noch nicht. Bis dahin siehst du hier, wie es bei meinen Veranstaltungen zugeht. Und wenn du als Erste erfahren willst, wann es weitergeht, trag dich ein.</p>\n      '
        + '<div class="actions"><a class="btn" href="#liste">Als Erste informiert werden</a><a class="link link-quiet" href="#rueckblick">Zum Rückblick</a></div>'
    )
    body = hero_split(text, img("katharina-sessel.jpg", "Katharina Niesche im Hängesessel mit einer Tasse in beiden Händen", 931, 1400, "50% 35%", "pic vs-hero-pic reveal")).replace('class="vs-hero s s-aub"', 'class="vs-hero vs-hero-a s s-aub"')
    mosaic = (
        '<div class="vs-mosaic vs-mosaic-wide" data-stagger>'
        + img("tafel.jpg", "Lange Tafel mit Kerzen und gelben Rosen", 1065, 1600, "50% 55%", "pic tall")
        + img("oberlausitz.jpg", "Sonnenuntergang über den Hügeln der Oberlausitz", 1272, 474, "50% 50%")
        + img("anstossen.jpg", "Hände stoßen mit Gläsern an", 931, 1400, "50% 55%", "pic tall")
        + img("rose.jpg", "Gelbe Rose in einer Glasvase", 931, 1400, "50% 40%", "pic tall")
        + img("kerzen-holz.jpg", "Brennende Kerzen auf Holz", 931, 1400, "50% 60%")
        + "</div>"
    )
    body += f"""
<section class="section s {sec_surface}" id="rueckblick">
  <div class="wrap">
    <div class="split split-6-5 section-head-lg reveal">
      <div class="stack stack-26"><p class="kicker"><span>01</span><span class="line"></span><span>Rückblick</span></p>
      <h2 class="h2">Das war schon. <i>Und so hat es sich angefühlt.</i></h2></div>
      <p class="lead">Jede vergangene Veranstaltung bleibt hier als Ticket stehen. Darunter siehst du Fotos und liest, was die Frauen erzählen.</p>
    </div>
    <div class="vs-tickets {mode}">
    {done_ticket("is-done")}
    </div>
    <div id="stimmen" class="vs-after">
    {mosaic}
    <p class="vs-prog-note">Bis zum Retreat stehen hier Fotos vom Hof und Stimmungsbilder. <span class="vs-ph">Fotos folgen</span></p>
    {stimmen()}
    </div>
  </div>
</section>
""" + liste("02", list_surface) + CLOSING
    page(file, "", num, name, body)


R2 = [
    ("2a-eierschale.html", "2A", "Ticket rot auf Eierschale", "Mit Veranstaltung",
     "Heller Abschnitt, das Ticket ist dunkelrot gefüllt und liegt darauf wie ein echtes Ticket auf dem Tisch. Unten links kannst du das Bild im Ticket umschalten."),
    ("2b-aubergine.html", "2B", "Ticket rot auf Aubergine", "Mit Veranstaltung",
     "Dunkler Abschnitt, das Ticket ist dunkelrot gefüllt. Ruhiger als 2A, alles bleibt dunkel. Hier zusätzlich ein Streifen zur Podcast-Folge unter den Tickets."),
    ("2c-rot.html", "2C", "Ticket auf Rot", "Mit Veranstaltung",
     "Wie in Runde 1, das Ticket ist nur gezeichnet. Neu sind die Links zu PDF und Podcast und der Bildwechsel."),
    ("5a-entwertet.html", "5A", "Rückblick, entwertetes Ticket", "Ohne Veranstaltung",
     "Das Retreat bleibt als rotes Ticket auf Eierschale stehen, mit Stempel „War dabei“. Darunter Fotos und die Stimmen, eine groß mit Foto, zwei klein."),
    ("5b-abgerissen.html", "5B", "Rückblick, abgerissener Abschnitt", "Ohne Veranstaltung",
     "Wie 5A rot auf Eierschale, aber der Abriss ist an der Kerbe abgetrennt und liegt schief daneben. Darunter Fotos und Stimmen."),
]


def runde2():
    tickets_page("2a-eierschale.html", "2A", "Ticket rot auf Eierschale", "s-aub", "s-egg", "is-filled", False, "s-bur", "s-aub")
    tickets_page("2b-aubergine.html", "2B", "Ticket rot auf Aubergine", "s-bur", "s-aub", "is-filled", True, "s-egg", "s-bur")
    tickets_page("2c-rot.html", "2C", "Ticket auf Rot", "s-aub", "s-bur", "", False, "s-egg", "s-aub")
    rueckblick_page("5a-entwertet.html", "5A", "Rückblick, entwertetes Ticket", "s-egg", "is-filled", "s-bur")
    rueckblick_page("5b-abgerissen.html", "5B", "Rückblick, abgerissener Abschnitt", "s-egg", "is-filled is-torn", "s-bur")


# ---------- Runde 3 (16.12.2026) · Ticket mit Kontur, drei Paare, Abreißen ----------

R3_FACTS = [("Wann", "7. bis 10. März 2027"), ("Wo", "Hof EselGlück in der Oberlausitz"), ("Für wen", "Max. 6 Frauen"), ("Mit", "Saskia Hessbeck und Katharina Niesche")]


def tk(pic, tags, title, line, text, facts, links, stub, cls=""):
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
    return f"""<article class="tk {cls} reveal">
      <div class="tk-main">
        <div class="tk-pic">{pic}</div>
        <div class="tk-body">
          <div class="vs-tagrow">{tags}</div>
          <h3 class="vs-title">{title}</h3>
          {f'<p class="vs-line">{line}</p>' if line else ''}
          <p>{text}</p>
          <dl class="vs-facts">{dl}</dl>
          {f'<div class="actions actions-links vs-t-links">{links}</div>' if links else ''}
        </div>
      </div>
      <div class="tk-stub">{stub}</div>
    </article>"""


def tk_retreat():
    stub = f"""<span class="tag">Dein Platz</span>
        <span class="vs-t-date">7.–10. März</span>
        <span class="vs-t-price">999 €<small>all inclusive, inkl. MwSt.</small></span>
        <a class="btn" href="{BOOK}" rel="noopener">I'M WORTHY</a>
        <p class="note">Zur Buchungsseite</p>"""
    return tk(img(*PLAKAT), '<span class="tag">Retreat · 4 Tage · vor Ort</span>', "WE ARE WORTHY Retreat", R_LINE, R_TEXT, R3_FACTS, R_LINKS, stub)


def tk_web():
    stub = """<span class="tag">Dein Platz</span>
        <span class="vs-t-date">22. April</span>
        <span class="vs-t-price">Kostenlos<small>mit Anmeldung</small></span>
        <a class="btn" href="#">Platz sichern</a>
        <a class="link" href="#">Mehr erfahren</a>"""
    return tk(img(*WEB_IMG), f'<span class="tag">Webinar · 60 Minuten · online</span>{ph}', "Gesehen, aber nicht gebucht?", "", W_TEXT,
              [("Wann", "22. April 2027, 19 Uhr"), ("Wo", "Online per Zoom"), ("Für wen", "Coaches mit Profil"), ("Mit", "Katharina Niesche")], "", stub)


def tk_done():
    stub = """<span class="vs-stamp" aria-hidden="true"><span>War dabei</span><b>März 2027</b></span>
        <span class="tag">Vorbei</span>
        <span class="vs-t-date">7.–10. März</span>
        <span class="vs-t-price">2027<small>Hof EselGlück, Oberlausitz</small></span>
        <a class="link" href="#stimmen">Fotos und Stimmen</a>"""
    text = "Hier stehen nach dem Retreat zwei, drei Sätze, wie die vier Tage waren. Was wir gemacht haben, was hängen geblieben ist und was die Frauen mit nach Hause genommen haben."
    return tk(img("hof.jpg", "Der Hof in Reichenbach mit Wiese, Strohballen und einem weißen Haus mit rotem Dach", 1644, 1050, "40% 50%"),
              '<span class="tag">Retreat · 4 Tage · vor Ort</span><span class="vs-ph">Platzhalter</span>', "WE ARE WORTHY Retreat", "", text,
              [("Wann", "7. bis 10. März 2027"), ("Mit", "Saskia Hessbeck und Katharina Niesche")],
              f'<a class="link link-quiet" href="{PODCAST}" rel="noopener">Podcast-Folge zum Retreat</a>', stub, "is-done is-torn")


def head_narrow(num, label, h2):
    return f"""<div class="stack stack-26 section-head-lg vs-head-narrow reveal"><p class="kicker"><span>{num}</span><span class="line"></span><span>{label}</span></p>
      <h2 class="h2">{h2}</h2></div>"""


def r3_tickets(file, num, name, look, surface, list_surface):
    body = f"""<section class="hero s s-aub" id="start">
  <div class="hero-photo"><img src="img/tafel.jpg" alt="Lange Tafel mit Kerzen und gelben Rosen, eine Hand gießt Wasser in ein Glas" width="1065" height="1600" style="object-position:50% 45%" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-text" data-enter>
      {HERO_TEXT}
    </div>
  </div>
</section>

<section class="section s {surface}" id="termine">
  <div class="wrap">
    {head_narrow("01", "Deine Tickets", "Das steht an. <i>Welches Ticket nimmst du?</i>")}
    <div class="tks {look}">
    {tk_retreat()}
    {tk_web()}
    </div>
  </div>
</section>
""" + liste("02", list_surface) + vibe("03", "s-aub") + CLOSING
    page(file, "", num, name, body)


def r3_rueckblick(file, num, name, look, surface, list_surface):
    text = (
        '<p class="kicker"><span class="line"></span><span>Veranstaltungen</span></p>\n      '
        + h1("Gerade ist", "nichts geplant.", "<i>Schau, was schon war.</i>")
        + '\n      <p class="lead">Der nächste Termin steht noch nicht. Bis dahin siehst du hier, wie es bei meinen Veranstaltungen zugeht. Und wenn du als Erste erfahren willst, wann es weitergeht, trag dich ein.</p>\n      '
        + '<div class="actions"><a class="btn" href="#liste">Als Erste informiert werden</a><a class="link link-quiet" href="#rueckblick">Zum Rückblick</a></div>'
    )
    body = hero_split(text, img("katharina-sessel.jpg", "Katharina Niesche im Hängesessel mit einer Tasse in beiden Händen", 931, 1400, "50% 35%", "pic vs-hero-pic reveal")).replace('class="vs-hero s s-aub"', 'class="vs-hero vs-hero-a s s-aub"')
    mosaic = (
        '<div class="vs-mosaic vs-mosaic-wide" data-stagger>'
        + img("tafel.jpg", "Lange Tafel mit Kerzen und gelben Rosen", 1065, 1600, "50% 55%")
        + img("oberlausitz.jpg", "Sonnenuntergang über den Hügeln der Oberlausitz", 1272, 474, "50% 50%")
        + img("anstossen.jpg", "Hände stoßen mit Gläsern an", 931, 1400, "50% 55%")
        + img("rose.jpg", "Gelbe Rose in einer Glasvase", 931, 1400, "50% 40%")
        + img("kerzen-holz.jpg", "Brennende Kerzen auf Holz", 931, 1400, "50% 60%")
        + "</div>"
    )
    body += f"""
<section class="section s {surface}" id="rueckblick">
  <div class="wrap">
    {head_narrow("01", "Rückblick", "Das war schon. <i>Und so hat es sich angefühlt.</i>")}
    <div class="tks {look}">
    {tk_done()}
    </div>
    <div id="stimmen" class="vs-after">
    {mosaic}
    <p class="vs-prog-note">Bis zum Retreat stehen hier Fotos vom Hof und Stimmungsbilder. <span class="vs-ph">Fotos folgen</span></p>
    {stimmen()}
    </div>
  </div>
</section>
""" + liste("02", list_surface) + CLOSING
    page(file, "", num, name, body)


R3 = [
    ("2d-kontur.html", "A", "Kontur auf Eierschale · Tickets", "Mit Veranstaltung",
     "Eierschale bleibt. Das rote Ticket bekommt innen eine feine gelbe Rahmenlinie, die um die Kerben herumläuft, und das Bild sitzt eingerückt wie auf einer echten Eintrittskarte."),
    ("5d-kontur.html", "A", "Kontur auf Eierschale · Rückblick", "Ohne Veranstaltung",
     "Dasselbe Ticket. Beim Reinscrollen reißt der Abschnitt langsam an der Perforation ab und kippt zur Seite."),
    ("2e-butter.html", "B", "Rot auf Butter · Tickets", "Mit Veranstaltung",
     "Der Abschnitt ist buttergelb wie der Abschluss. Das rote Ticket mit Rahmenlinie steht darauf am kräftigsten."),
    ("5e-butter.html", "B", "Rot auf Butter · Rückblick", "Ohne Veranstaltung",
     "Der passende Rückblick auf Butter, ebenfalls mit Abreißen beim Scrollen."),
    ("2f-rot.html", "C", "Kontur auf Rot · Tickets", "Mit Veranstaltung",
     "Zurück zum Rot aus Runde 1. Das Ticket ist nur durch seine gelbe Außenlinie und die Kerben zu sehen, ganz leicht und grafisch."),
    ("5f-rot.html", "C", "Kontur auf Rot · Rückblick", "Ohne Veranstaltung",
     "Der passende Rückblick auf Rot, das Ticket als Linie, der Abschnitt reißt ab."),
]


def runde3():
    r3_tickets("2d-kontur.html", "A", "Kontur auf Eierschale · Tickets", "tk-fill", "s-egg", "s-bur")
    r3_rueckblick("5d-kontur.html", "A", "Kontur auf Eierschale · Rückblick", "tk-fill", "s-egg", "s-bur")
    r3_tickets("2e-butter.html", "B", "Rot auf Butter · Tickets", "tk-fill", "s-but", "s-bur")
    r3_rueckblick("5e-butter.html", "B", "Rot auf Butter · Rückblick", "tk-fill", "s-but", "s-bur")
    r3_tickets("2f-rot.html", "C", "Kontur auf Rot · Tickets", "tk-line", "s-bur", "s-egg")
    r3_rueckblick("5f-rot.html", "C", "Kontur auf Rot · Rückblick", "tk-line", "s-bur", "s-egg")


# ---------- Runde 4 (16.12.2026) · Ticket-Labor, nur der Ticketbereich ----------

def tx(pic, tags, title, line, text, facts, links, stub, cls="", edge="straight"):
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in facts)
    return f"""<article class="tx {cls}" data-watch data-edge="{edge}">
      <div class="tx-main">
        <div class="tx-pic">{pic}</div>
        <div class="tx-body">
          <div class="vs-tagrow">{tags}</div>
          <h3 class="vs-title">{title}</h3>
          {f'<p class="vs-line">{line}</p>' if line else ''}
          <p>{text}</p>
          <dl class="vs-facts">{dl}</dl>
          {f'<div class="actions actions-links vs-t-links">{links}</div>' if links else ''}
        </div>
      </div>
      <div class="tx-stub">{stub}</div>
    </article>"""


def tx_pair(edge):
    stub_now = f"""<span class="tag">Dein Platz</span>
        <span class="vs-t-date">7.–10. März</span>
        <span class="vs-t-price">999 €<small>all inclusive, inkl. MwSt.</small></span>
        <a class="btn" href="{BOOK}" rel="noopener">I'M WORTHY</a>
        <p class="note">Zur Buchungsseite</p>"""
    stub_done = """<span class="vs-stamp" aria-hidden="true"><span>War dabei</span><b>März 2027</b></span>
        <span class="tag">Vorbei</span>
        <span class="vs-t-date">7.–10. März</span>
        <span class="vs-t-price">2027<small>Hof EselGlück, Oberlausitz</small></span>
        <a class="link" href="#">Fotos und Stimmen</a>"""
    now = tx(img(*PLAKAT), '<span class="tag">Retreat · 4 Tage · vor Ort</span>', "WE ARE WORTHY Retreat", R_LINE, R_TEXT, R3_FACTS, R_LINKS, stub_now, edge=edge)
    done = tx(img("hof.jpg", "Der Hof in Reichenbach mit Wiese, Strohballen und einem weißen Haus mit rotem Dach", 1644, 1050, "40% 50%"),
              '<span class="tag">Retreat · 4 Tage · vor Ort</span><span class="vs-ph">Platzhalter</span>', "WE ARE WORTHY Retreat", "",
              "Hier stehen nach dem Retreat zwei, drei Sätze, wie die vier Tage waren. Was wir gemacht haben und was die Frauen mitgenommen haben.",
              [("Wann", "7. bis 10. März 2027"), ("Mit", "Saskia Hessbeck und Katharina Niesche")],
              f'<a class="link link-quiet" href="{PODCAST}" rel="noopener">Podcast-Folge zum Retreat</a>', stub_done, "is-done is-torn", edge)
    return f"""<div class="lab-pair">
      <div><p class="lab-label">Wenn etwas ansteht · fahr mit der Maus drüber</p>{now}</div>
      <div><p class="lab-label">Im Rückblick · reißt beim Reinscrollen ab</p>{done}</div>
    </div>"""


LAB = [
    ("a", "s-but", "o-skizze", "straight", "Option A · Skizze",
     "Erst zeichnet sich die Kontur wie bei der Brand-Villa, dann füllt sich das Ticket rot und der Inhalt erscheint. Runde Ecken, gepunktete Perforation, die beim Abreißen verschwindet."),
    ("b", "s-but", "o-stanz", "scallop", "Option B · Stanzung",
     "Wie eine echte Eintrittskarte: runde Ecken und gestanzte Löcher statt Strichen. Reißt man ab, bleiben an beiden Teilen halbe Löcher stehen."),
    ("c", "s-but", "o-versatz", "zig", "Option C · Versatz",
     "Hinter dem roten Ticket liegt eine zweite Kontur in Aubergine, leicht verschoben wie ein Druck. Sie rutscht beim Reinscrollen raus. Abgerissen wird an einer gezackten Kante, die genau ineinander passt."),
    ("d", "s-bur", "o-linie", "scallop", "Option D · Linie auf Rot",
     "Zum Vergleich auf Rot: das Ticket ist nur eine gelbe Linie mit runden Ecken und gestanzten Löchern und zeichnet sich beim Reinscrollen selbst."),
]


def runde4():
    secs = ""
    for key, surface, cls, edge, title, desc in LAB:
        secs += f"""<section class="section s {surface} {cls}" id="option-{key}">
  <div class="wrap">
    <div class="lab-head">
      <div class="stack stack-26"><p class="kicker"><span>{key.upper()}</span><span class="line"></span><span>Ticket-Labor</span></p>
      <h2 class="h2">{title.split(' · ')[1]}</h2>
      <p class="lead">{desc}</p></div>
      <button class="lab-replay" type="button" data-replay>Animation nochmal</button>
    </div>
    {tx_pair(edge)}
  </div>
</section>
"""
    html = head("Veranstaltungen · Ticket-Labor").replace('<link rel="stylesheet" href="veranstaltungen.css">', '<link rel="stylesheet" href="veranstaltungen.css">\n<link rel="stylesheet" href="tickets.css">\n<script src="tickets.js" defer></script>')
    html += f"""<main>
<section class="section s s-aub">
  <div class="wrap stack stack-26">
    <p class="kicker"><span class="line"></span><span>Veranstaltungen · Runde 4</span></p>
    <h1 class="h2">Nur der Ticketbereich. <i>Vier Wege, wie das Ticket wirkt.</i></h1>
    <p class="lead measure">Alle Tickets haben jetzt runde Ecken und keinen grauen Schatten mehr. Jede Hälfte ist eine eigene gezeichnete Form, so bleibt beim Abreißen jede Linie dran. Drei Optionen auf Butter, eine zum Vergleich auf Rot. Der Rest der Seite bleibt wie in 2A und 5B.</p>
    <div class="actions actions-links"><a class="link" href="#option-a">A Skizze</a><a class="link" href="#option-b">B Stanzung</a><a class="link" href="#option-c">C Versatz</a><a class="link" href="#option-d">D Linie auf Rot</a><a class="link link-quiet" href="index.html">Alle Konzepte</a></div>
  </div>
</section>
{secs}</main>
{badge("4", "Ticket-Labor")}</body>
</html>
"""
    (HERE / "tickets.html").write_text(html, encoding="utf-8")


# ---------- Final (16.12.2026) · 2 und 5 mit gestanztem Ticket auf Butter ----------

def head_final(title):
    top = "<script>if ('scrollRestoration' in history) history.scrollRestoration = 'manual'; if (!location.hash) window.scrollTo(0, 0);</script>"
    return head(title).replace('<link rel="stylesheet" href="veranstaltungen.css">', '<link rel="stylesheet" href="veranstaltungen.css">\n<link rel="stylesheet" href="tickets.css">\n<script src="tickets.js" defer></script>\n' + top)


def page_final(file, num, name, body):
    html = head_final(f"Veranstaltungen · {name}") + HEADER + "\n<main>\n" + body + "\n</main>\n\n" + FOOTER + badge(num, name) + "</body>\n</html>\n"
    (HERE / file).write_text(html, encoding="utf-8")


def tx_retreat():
    stub = f"""<span class="tag">Dein Platz</span>
        <span class="vs-t-date">7.–10. März</span>
        <span class="vs-t-price">999 €<small>all inclusive, inkl. MwSt.</small></span>
        <a class="btn" href="{BOOK}" rel="noopener">I'M WORTHY</a>
        <p class="note">Zur Buchungsseite</p>"""
    return tx(img(*PLAKAT), '<span class="tag">Retreat · 4 Tage · vor Ort</span>', "WE ARE WORTHY Retreat", R_LINE, R_TEXT, R3_FACTS, R_LINKS, stub, edge="scallop")


def tx_web():
    stub = """<span class="tag">Dein Platz</span>
        <span class="vs-t-date">22. April</span>
        <span class="vs-t-price">Kostenlos<small>mit Anmeldung</small></span>
        <a class="btn" href="#">Platz sichern</a>
        <a class="link" href="#">Mehr erfahren</a>"""
    return tx(img(*WEB_IMG), f'<span class="tag">Webinar · 60 Minuten · online</span>{ph}', "Gesehen, aber nicht gebucht?", "", W_TEXT,
              [("Wann", "22. April 2027, 19 Uhr"), ("Wo", "Online per Zoom"), ("Für wen", "Coaches mit Profil"), ("Mit", "Katharina Niesche")], "", stub, edge="scallop")


def tx_done():
    stub = """<span class="vs-stamp" aria-hidden="true"><span>War dabei</span><b>März 2027</b></span>
        <span class="tag">Vorbei</span>
        <span class="vs-t-date">7.–10. März</span>
        <span class="vs-t-price">2027<small>Hof EselGlück, Oberlausitz</small></span>
        <a class="link" href="#stimmen">Fotos und Stimmen</a>"""
    return tx(img("hof.jpg", "Der Hof in Reichenbach mit Wiese, Strohballen und einem weißen Haus mit rotem Dach", 1644, 1050, "40% 50%"),
              '<span class="tag">Retreat · 4 Tage · vor Ort</span><span class="vs-ph">Platzhalter</span>', "WE ARE WORTHY Retreat", "",
              "Hier stehen nach dem Retreat zwei, drei Sätze, wie die vier Tage waren. Was wir gemacht haben, was hängen geblieben ist und was die Frauen mit nach Hause genommen haben.",
              [("Wann", "7. bis 10. März 2027"), ("Mit", "Saskia Hessbeck und Katharina Niesche")],
              f'<a class="link link-quiet" href="{PODCAST}" rel="noopener">Podcast-Folge zum Retreat</a>', stub, "is-done is-torn", "scallop")


def final2():
    body = f"""<section class="hero s s-aub" id="start">
  <div class="hero-photo"><img src="img/tafel.jpg" alt="Lange Tafel mit Kerzen und gelben Rosen, eine Hand gießt Wasser in ein Glas" width="1065" height="1600" style="object-position:50% 45%" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-text" data-enter>
      {HERO_TEXT}
    </div>
  </div>
</section>

<section class="section s s-but o-stanz tx-compact" id="termine">
  <div class="wrap">
    <div class="stack stack-26 section-head-lg reveal"><p class="kicker"><span>01</span><span class="line"></span><span>Deine Tickets</span></p>
      <h2 class="h2">Das steht an. <i>Welches Ticket nimmst du?</i></h2></div>
    <div class="txs">
    {tx_retreat()}
    {tx_web()}
    </div>
  </div>
</section>
""" + liste("02", "s-bur") + vibe("03", "s-aub") + CLOSING
    page_final("2-final.html", "2", "Final · Tickets", body)


def final5():
    text = (
        '<p class="kicker"><span class="line"></span><span>Veranstaltungen</span></p>\n      '
        + h1("Gerade ist", "nichts geplant.", "<i>Schau, was schon war.</i>")
        + '\n      <p class="lead">Der nächste Termin steht noch nicht. Bis dahin siehst du hier, wie es bei meinen Veranstaltungen zugeht. Und wenn du als Erste erfahren willst, wann es weitergeht, trag dich ein.</p>\n      '
        + '<div class="actions"><a class="btn" href="#liste">Als Erste informiert werden</a><a class="link link-quiet" href="#rueckblick">Zum Rückblick</a></div>'
    )
    body = hero_split(text, img("katharina-sessel.jpg", "Katharina Niesche im Hängesessel mit einer Tasse in beiden Händen", 931, 1400, "50% 35%", "pic vs-hero-pic reveal")).replace('class="vs-hero s s-aub"', 'class="vs-hero vs-hero-a s s-aub"')
    mosaic = (
        '<div class="vs-mosaic vs-mosaic-wide" data-stagger>'
        + img("tafel.jpg", "Lange Tafel mit Kerzen und gelben Rosen", 1065, 1600, "50% 55%")
        + img("oberlausitz.jpg", "Sonnenuntergang über den Hügeln der Oberlausitz", 1272, 474, "50% 50%")
        + img("anstossen.jpg", "Hände stoßen mit Gläsern an", 931, 1400, "50% 55%")
        + img("rose.jpg", "Gelbe Rose in einer Glasvase", 931, 1400, "50% 40%")
        + img("kerzen-holz.jpg", "Brennende Kerzen auf Holz", 931, 1400, "50% 60%")
        + "</div>"
    )
    body += f"""
<section class="section s s-but o-stanz" id="rueckblick">
  <div class="wrap">
    {head_narrow("01", "Rückblick", "Das war schon. <i>Und so hat es sich angefühlt.</i>")}
    <div class="txs">
    {tx_done()}
    </div>
    <div id="stimmen" class="vs-after">
    {mosaic}
    <p class="vs-prog-note">Bis zum Retreat stehen hier Fotos vom Hof und Stimmungsbilder. <span class="vs-ph">Fotos folgen</span></p>
    {stimmen()}
    </div>
  </div>
</section>
""" + liste("02", "s-bur") + CLOSING
    page_final("5-final.html", "5", "Final · Rückblick", body)


# ---------- Vergleichsseite ----------

def index():
    def lst(rows):
        return "".join(
            f'<li><a href="{f}"><span class="num">{n}</span><span class="tag">{kind}</span><strong>{name}</strong><p>{desc}</p><span class="link">Ansehen</span></a></li>'
            for f, n, name, kind, desc in rows
        )
    html = head("Veranstaltungen · Konzepte Runde 3") + f"""<main>
<section class="section s s-aub">
  <div class="wrap">
    <div class="stack section-head-lg">
      <p class="kicker"><span class="line"></span><span>Veranstaltungen · Vergleich, Runde 3</span></p>
      <h1 class="h2">Drei Ticket-Looks. <i>Jeweils mit passendem Rückblick.</i></h1>
      <p class="lead measure">Nur der Ticketbereich ist neu, alles andere ist wie in 2A und 5B. Jeder Look kommt als Paar: einmal die Tickets, einmal der Rückblick mit dem abgerissenen Ticket. Im Ticket steht nur noch das Plakat, die Fakten sind kürzer.</p>
    </div>
    <ol class="vs-compare">{lst([("2-final.html", "2", "Final · Tickets", "Gewählt", "Seite mit Veranstaltungen: gestanztes rotes Ticket auf Butter, Ruck beim Drüberfahren."), ("5-final.html", "5", "Final · Rückblick", "Gewählt", "Seite ohne Veranstaltung: dasselbe Ticket reißt beim Reinscrollen ab, darunter Fotos und Stimmen.")])}{lst([("tickets.html", "4", "Ticket-Labor", "Nur der Ticketbereich", "Neu: runde Ecken, gezeichnete Formen, vier Optionen und ein sauberes Abreißen. Hier geht es weiter.")])}{lst(R3)}</ol>
  </div>
</section>
<section class="section s s-egg">
  <div class="wrap split split-even">
    <div class="stack stack-26"><p class="kicker"><span class="line"></span><span>Gilt weiter</span></p>
      <ul class="vs-open">
        <li>Das Retreat hat keine eigene Unterseite. „I'M WORTHY“ führt zur Buchungsseite, dazu „Alle Infos als PDF“.</li>
        <li>Link zur Podcast-Folge mit Saskia vom 27. Oktober, in 2B zusätzlich als eigener Streifen.</li>
        <li>Stimmen nur mit Vorname und Foto, eine groß, zwei klein.</li>
        <li>Das Webinar bleibt ein erfundenes Beispiel.</li>
      </ul></div>
    <div class="stack stack-26"><p class="kicker"><span class="line"></span><span>Runde 2 und 1</span></p>
      <ol class="vs-compare vs-compare-sm">{lst(R2)}{lst(CONCEPTS)}</ol></div>
  </div>
</section>
</main>
</body>
</html>
"""
    (HERE / "index.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    konzept1(); konzept2(); konzept3(); konzept4(); konzept5(); runde2(); runde3(); runde4(); final2(); final5(); index()
    print("fertig")
