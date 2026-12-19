"""Baut die Konzepte für die Seiten rund um die Anmeldung (Runde 1: 1 bis 3, Runde 2: 4 bis 6, 19.12.2026).

Gewählt: Konzept 3, Persönlich, mit kleinem Infocall-Link statt Abschluss. Die fertigen Seiten liegen in design/website/
(postfach, bestaetigt, dabei, abgemeldet) und werden dort von Hand gepflegt, nicht mit diesem Skript.
Die Vergleichsseite zeigt sie ganz oben (Bilder vorschau/final-…).

Vier Seiten pro Konzept: postfach (Guide und Events), bestaetigt (Guide), dabei (Events), abgemeldet (alle).
Kopfzeile und Footer kommen aus design/website/vorlage.html, damit sie genau gleich bleiben.
Die Konzepte nutzen nur Bausteine, die es schon gibt, plus ein paar Zeilen in anmeldung.css.
Aufruf: python3 build.py im Ordner design/konzepte/anmeldung.

Die Bilder in vorschau/ entstehen mit Chromium headless bei reduzierter Bewegung, laufender Server „website“:
Handy 390 × 844 bei doppelter Auflösung, Laptop 1440 × 900, jeweils bis zum Footer. Dazu pro Konzept
eine Übersicht mit allen vier Handy-Ansichten nebeneinander (uebersicht-…-handy.jpg).
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
W = "../../website/"
VORLAGE = (HERE / W / "vorlage.html").read_text(encoding="utf-8")
GUIDE = (HERE / W / "guide.html").read_text(encoding="utf-8")


def prefix(html):
    """Relative Links auf design/website/ umbiegen."""
    return re.sub(r'(href|src)="(?!https?:|#|mailto:|\.\./)([^"]+)"', lambda m: f'{m[1]}="{W}{m[2]}"', html)


def cut_div(html, start_marker):
    """Ein <div> samt Inhalt aus einer Seite schneiden (zählt öffnende und schließende Tags)."""
    i = html.index(start_marker)
    depth, j = 0, i
    for m in re.finditer(r"<(/?)div\b", html[i:]):
        depth += -1 if m[1] else 1
        if depth == 0:
            j = i + m.start()
            break
    return html[i:html.index(">", j) + 1]


HEADER = prefix(re.search(r"<header.*?</header>", VORLAGE, re.S)[0])
FOOTER = prefix(re.search(r"<footer.*?</footer>", VORLAGE, re.S)[0])
SHOW = prefix(cut_div(GUIDE, '<div class="gd-show"'))

PDF = f"{W}downloads/warum-ich-dir-folge-und-buche.pdf"
INSTA = "https://www.instagram.com/katharinaniesche"
GUIDE_FORM = f"{W}guide.html#start"
TERMINE = f"{W}veranstaltungen.html"
START = f"{W}index.html"
INFOCALL = "#"

TITLES = {
    "postfach": "Schau in dein Postfach",
    "bestaetigt": "Bestätigt, dein Guide ist da",
    "dabei": "Du bist dabei",
    "abgemeldet": "Du bist abgemeldet",
}

# Gemeinsame Sätze, damit die Konzepte sich nur im Aufbau unterscheiden.
SPAM = "Keine Mail da? Schau auch im Spam oder im Ordner Werbung nach."
VERTIPPT = f'<a class="link link-quiet" href="{GUIDE_FORM}">Vertippt? Nochmal eintragen</a>'
DOWNLOAD = f'<a class="btn" href="{PDF}" download>Guide herunterladen</a>'
PDF_NOTE = "PDF zum Ausfüllen · 38 Seiten · 1,4 MB"
WIEDER = f'Aus Versehen geklickt? <a class="rt-mail" href="{GUIDE_FORM}">Hier trägst du dich wieder ein.</a>'


def page(concept, slug, main):
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLES[slug]} · Katharina Niesche</title>
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="{W}assets/tokens.css">
<link rel="stylesheet" href="{W}assets/website.css">
<link rel="stylesheet" href="anmeldung.css">
<script src="{W}assets/website.js" defer></script>
</head>
<body>
<!-- Erzeugt von build.py ({concept}, {slug}). Nicht von Hand ändern. -->
{HEADER}

<main{' class="nf"' if concept == 2 else ''}>
{main}
</main>

{FOOTER}

</body>
</html>
"""


# ---------- Konzept 1 · Ruhig: ein Bildschirm Aubergine, alles mittig ----------

def calm(kicker, h1, text, actions="", small=""):
    small = f'\n    <p class="an-small">{small}</p>' if small else ""
    actions = f'\n    <div class="actions">{actions}</div>' if actions else ""
    return f"""<section class="section full s s-aub an-calm" id="start">
  <div class="wrap closing" data-enter>
    <p class="kicker"><span class="line"></span><span>{kicker}</span><span class="line"></span></p>
    <h1>{h1}</h1>
    <p class="promise">{text}</p>{actions}{small}
  </div>
</section>"""


C1 = {
    "postfach": calm(
        "Fast geschafft", "Schau in dein Postfach. <i>Da wartet eine Mail.</i>",
        "Sie kommt von Katharina Niesche und ist meist in ein, zwei Minuten da. Klick darin einmal auf den Button. "
        "Damit bestätigst du, dass die Adresse wirklich dir gehört.",
        VERTIPPT, SPAM),
    "bestaetigt": calm(
        "Bestätigt", "Bestätigt. <i>Dein Guide ist da.</i>",
        "Lad ihn dir direkt herunter. Am besten öffnest du ihn am Laptop, dann kannst du gleich reinschreiben. "
        "Den Link schicke ich dir auch per Mail, damit du ihn jederzeit wiederfindest.",
        DOWNLOAD,
        f'{PDF_NOTE}<br><br>Du willst nicht allein durch dein Profil gehen? Im Strategie-Infocall schauen wir zusammen drauf. '
        f'45 Minuten, kostenlos per Zoom. <a class="rt-mail" href="{INFOCALL}">Strategie-Infocall buchen</a>'),
    "dabei": calm(
        "Bestätigt", "Du bist dabei. <i>Neue Events erfährst du zuerst.</i>",
        "Sobald ein neues Webinar, ein Workshop oder ein Retreat steht, bekommst du eine Mail. "
        "Und zwar bevor ich es irgendwo anders ankündige. Post gibt es nur, wenn es wirklich etwas Neues gibt.",
        f'<a class="btn" href="{TERMINE}">Aktuelle Termine ansehen</a><a class="link link-quiet" href="{INSTA}">Mir auf Instagram folgen</a>'),
    "abgemeldet": calm(
        "Abgemeldet", "Du bist abgemeldet. <i>Alles gut.</i>",
        "Ab jetzt bekommst du keine Mails mehr von mir. Danke, dass du eine Weile mitgelesen hast. "
        "Wenn du magst, bleiben wir auf Instagram in Kontakt.",
        f'<a class="btn" href="{START}">Zur Website</a><a class="link link-quiet" href="{INSTA}">Zu Instagram</a>',
        WIEDER),
}


# ---------- Konzept 2 · Schritte: kurzer Kopf, darunter drei Schritte auf Eierschale (wie die 404) ----------

def head(kicker, h1, lead, extra=""):
    extra = f"\n      {extra}" if extra else ""
    return f"""<section class="s s-aub nf-head" id="start">
  <div class="wrap">
    <div class="stack" data-enter>
      <p class="kicker"><span class="line"></span><span>{kicker}</span></p>
      <h1 class="h2">{h1}</h1>
      <p class="lead">{lead}</p>{extra}
    </div>
  </div>
</section>"""


def steps(items):
    lis = "".join(
        f'<li><p class="tag">{tag}</p><strong>{title}</strong><p>{text}</p>{link}</li>' for tag, title, text, link in items)
    return f"""<section class="s s-egg nf-ways">
  <div class="wrap">
    <ol class="um-kennen" data-stagger>{lis}</ol>
  </div>
</section>"""


CALL2 = f"""<section class="section s s-aub">
  <div class="wrap">
    <div class="call2 reveal">
      <div><h3>Du willst einen zweiten Blick <i>auf dein Profil?</i></h3><p>Im Strategie-Infocall schauen wir zusammen drauf. 45 Minuten, 1:1 mit mir, kostenlos per Zoom. Und du merkst, ob unser Vibe matcht.</p></div>
      <a class="btn" href="{INFOCALL}">Strategie-Infocall buchen</a>
    </div>
  </div>
</section>"""

C2 = {
    "postfach": head(
        "Fast geschafft", "Ein Klick noch. <i>Dann bist du dabei.</i>",
        "Ich habe dir gerade eine Mail geschickt. Klick darin einmal auf den Button, damit ich weiß, dass die Adresse stimmt.",
        f'<div class="actions">{VERTIPPT}</div>')
    + "\n\n" + steps([
        ("Schritt 1 · Erledigt", "Eingetragen", "Name, E-Mail und Haken sind da. Danke dir.", ""),
        ("Schritt 2 · Jetzt", "Mail öffnen", f"Sie kommt von Katharina Niesche, meist in ein, zwei Minuten. {SPAM}", ""),
        ("Schritt 3", "Einmal klicken", "Klick in der Mail auf den Button. Danach landest du direkt auf deiner Seite und bist dabei.", ""),
    ]),
    "bestaetigt": head(
        "Bestätigt", "Bestätigt. <i>Dein Guide ist da.</i>",
        "Lad ihn dir direkt herunter. Den Link schicke ich dir auch per Mail, damit du ihn jederzeit wiederfindest.",
        f'<div class="actions">{DOWNLOAD}</div><p class="gd-note">{PDF_NOTE}</p>')
    + "\n\n" + steps([
        ("Schritt 1", "Am Laptop öffnen", "Der Guide ist ein PDF zum Ausfüllen. Am Laptop schreibst du direkt in die gelben Felder.", ""),
        ("Schritt 2", "Dein Profil daneben", "Öffne dein Instagram am Handy und geh Station für Station durch. Neun Stück, von deinem Profilfoto bis zu deinem Link.", ""),
        ("Schritt 3", "Ehrlich bewerten", "Bei jeder Station sagst du, ob es steht, halb steht oder fehlt. So siehst du sofort, wo du anfängst.", ""),
    ])
    + "\n\n" + CALL2,
    "dabei": head(
        "Bestätigt", "Du bist dabei. <i>Ab jetzt erfährst du es zuerst.</i>",
        "Sobald ein neues Webinar, ein Workshop oder ein Retreat steht, bekommst du eine Mail. Und zwar bevor ich es irgendwo anders ankündige.")
    + "\n\n" + steps([
        ("Erledigt", "Du bist auf der Liste", "Du musst nichts weiter tun. Abmelden geht jederzeit mit einem Klick.", ""),
        ("Wenn es was Neues gibt", "Post von mir", "Nur dann, wenn wirklich ein neuer Termin steht. Kein Spam, versprochen.", ""),
        ("Bis dahin", "Schau dich um", "Was gerade ansteht, siehst du auf der Veranstaltungsseite. Was ich plane, oft vorher schon auf Instagram.",
         f'<div class="actions actions-links"><a class="link" href="{TERMINE}">Aktuelle Termine</a><a class="link link-quiet" href="{INSTA}">Instagram</a></div>'),
    ]),
    "abgemeldet": head(
        "Abgemeldet", "Du bist abgemeldet. <i>Alles gut.</i>",
        "Ab jetzt bekommst du keine Mails mehr von mir. Danke, dass du eine Weile mitgelesen hast.")
    + "\n\n" + steps([
        ("Website", "Schau gern wieder vorbei", "Alles über mich, das 1:1 Mentoring und meine Veranstaltungen findest du jederzeit hier.",
         f'<a class="link" href="{START}">Zur Website</a>'),
        ("Instagram", "@katharinaniesche", "Dort zeige ich, woran ich gerade arbeite. Ganz ohne Postfach.",
         f'<a class="link" href="{INSTA}">Zu Instagram</a>'),
        ("Aus Versehen geklickt?", "Kein Problem", "Dann trag dich einfach wieder ein und hol dir dabei gleich den Free Guide.",
         f'<a class="link" href="{GUIDE_FORM}">Wieder eintragen</a>'),
    ]),
}


# ---------- Konzept 3 · Persönlich: Hero mit Foto, Bestätigt mit dem gezeichneten Guide und Abschluss ----------

def hero(img, alt, w, h, pos, kicker, lines, lead, actions="", note=""):
    h1 = "".join(f'<span class="ln"><span>{ln}</span></span>' for ln in lines)
    actions = f'\n      <div class="actions">{actions}</div>' if actions else ""
    note = f'\n      <p class="gd-note">{note}</p>' if note else ""
    return f"""<section class="hero s s-aub" id="start">
  <div class="hero-photo"><img src="{W}img/{img}" alt="{alt}" width="{w}" height="{h}" style="object-position:{pos}" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-text" data-enter>
      <p class="kicker"><span class="line"></span><span>{kicker}</span></p>
      <h1 class="h-hero">{h1}</h1>
      <p class="lead">{lead}</p>{actions}{note}
    </div>
  </div>
</section>"""


C3 = {
    "postfach": hero(
        "arbeit-laptop.jpg", "Laptop und ein Glas Eiskaffee auf einem hellen Tisch", 735, 1105, "50% 50%",
        "Fast geschafft", ["Schau in dein", "Postfach.", "<i>Da wartet was.</i>"],
        "Ich habe dir gerade eine Mail geschickt, Absender ist Katharina Niesche. Meist ist sie in ein, zwei Minuten da. "
        "Klick darin einmal auf den Button. Damit bestätigst du, dass die Adresse dir gehört.",
        VERTIPPT, SPAM),
    "bestaetigt": f"""<section class="gd-hero s s-aub" id="start">
  <div class="wrap gd-hero-grid an-show-grid">
    <div class="hero-text" data-enter>
      <p class="kicker"><span class="line"></span><span>Bestätigt</span></p>
      <h1 class="h-hero"><span class="ln"><span>Bestätigt.</span></span><span class="ln"><span><i>Dein Guide ist da.</i></span></span></h1>
      <p class="lead">Lad ihn dir direkt herunter. Am besten öffnest du ihn am Laptop, dann kannst du gleich reinschreiben. Den Link schicke ich dir auch per Mail, damit du ihn jederzeit wiederfindest.</p>
      <div class="actions">{DOWNLOAD}</div>
      <p class="gd-note">{PDF_NOTE}</p>
    </div>
    {SHOW}
  </div>
</section>

<section class="section s s-but">
  <div class="wrap closing reveal">
    <h2>Lieber zu zweit? <i>Lass uns reden.</i></h2>
    <p class="promise">Im Strategie-Infocall schauen wir gemeinsam, wo du gerade stehst, wo du hin willst und welcher Weg für dich passt. Und du merkst, ob unser Vibe matcht.</p>
    <div class="closing-cta"><a class="btn" href="{INFOCALL}">Strategie-Infocall buchen</a><p class="tag">Kostenlos · Unverbindlich · 45 Minuten · Zoom</p></div>
  </div>
</section>""",
    "dabei": hero(
        "workshop-lachen.jpg", "Katharina Niesche sitzt lachend mit einer Tasse in einem Workshop-Raum", 1160, 1600, "50% 30%",
        "Bestätigt", ["Du bist", "dabei.", "<i>Als Erste.</i>"],
        "Neue Events erfährst du ab jetzt als Erste. Sobald ein neues Webinar, ein Workshop oder ein Retreat steht, bekommst du eine Mail. "
        "Und zwar bevor ich es irgendwo anders ankündige. Post gibt es nur, wenn es wirklich etwas Neues gibt.",
        f'<a class="btn" href="{TERMINE}">Aktuelle Termine ansehen</a><a class="link link-quiet" href="{INSTA}">Mir auf Instagram folgen</a>'),
    "abgemeldet": hero(
        "lila-jacke.jpg", "Katharina Niesche in lila Jacke, lacht und öffnet beide Hände", 1600, 1066, "50% 30%",
        "Abgemeldet", ["Du bist", "abgemeldet.", "<i>Alles gut.</i>"],
        "Ab jetzt bekommst du keine Mails mehr von mir. Danke, dass du eine Weile mitgelesen hast. "
        "Auf Instagram bin ich weiter da, wenn du magst.",
        f'<a class="btn" href="{START}">Zur Website</a><a class="link link-quiet" href="{INSTA}">Zu Instagram</a>',
        WIEDER),
}


# =====================================================================================================
# Runde 2 (19.12.2026): Persönlich, klare nächste Schritte und alles auf einen Blick, auch am Handy.
# Jede Seite ist genau ein Bildschirm (.an-one), Footer erst darunter. Gleiche Texte in allen drei Konzepten.
# =====================================================================================================

AVATAR = f'<div class="an-avatar"><img src="{W}img/portrait-garten.jpg" alt="Katharina Niesche lacht mit einer Kaffeetasse in der Hand im Garten" width="962" height="1800"></div>'
INFOCALL_LINK = f'<a class="link" href="{INFOCALL}">Strategie-Infocall buchen</a>'

# Inhalte: Label, Überschrift, Einleitung, Schritte (Zustand, Titel, Text, Link), Fortschritt (Zustand, Name), Füllung
T = {
    "postfach": dict(
        kicker="Fast geschafft",
        h1="Schau in dein Postfach. <i>Da wartet eine Mail von mir.</i>",
        lead="Klick darin einmal auf den Button. Damit weiß ich, dass die Adresse wirklich dir gehört.",
        steps_tag="So geht's weiter",
        steps=[("done", "Eingetragen", "Name, E-Mail und Haken sind da.", ""),
               ("now", "Mail öffnen und klicken", "Absender ist Katharina Niesche. Meist ist sie in ein, zwei Minuten da.", ""),
               ("next", "Los geht's", "Danach landest du direkt auf deiner Seite.", "")],
        track=[("done", "Eingetragen"), ("now", "Mail bestätigen"), ("next", "Los geht's")], fill=".5",
        note=SPAM, actions=VERTIPPT),
    "bestaetigt": dict(
        kicker="Bestätigt",
        h1="Bestätigt. <i>Dein Guide ist da.</i>",
        lead="Schön, dass du da bist. Lad dir den Guide direkt herunter, den Link bekommst du auch noch per Mail.",
        steps_tag="So holst du am meisten raus",
        steps=[("", "Am Laptop öffnen", "Dann schreibst du direkt rein.", ""),
               ("", "Dein Profil daneben", "Station für Station, ganz in Ruhe.", ""),
               ("", "Lieber zu zweit?", "Im Infocall schauen wir zusammen drauf. 45 Minuten, kostenlos per Zoom.", INFOCALL_LINK)],
        track=[("done", "Eingetragen"), ("done", "Bestätigt"), ("now", "Guide holen")], fill="1",
        note=PDF_NOTE, actions=DOWNLOAD),
    "dabei": dict(
        kicker="Bestätigt",
        h1="Du bist dabei. <i>Neue Events erfährst du zuerst.</i>",
        lead="Sobald ein neues Webinar, ein Workshop oder ein Retreat steht, bekommst du eine Mail. Und zwar bevor ich es irgendwo anders ankündige.",
        steps_tag="Was jetzt passiert",
        steps=[("done", "Du bist auf der Liste", "Du musst nichts weiter tun.", ""),
               ("now", "Post von mir", "Nur dann, wenn wirklich ein neuer Termin steht.", ""),
               ("", "Bis dahin", "Schau, was gerade ansteht.", f'<a class="link" href="{TERMINE}">Aktuelle Termine</a>')],
        track=[("done", "Eingetragen"), ("done", "Bestätigt"), ("now", "Post von mir")], fill="1",
        note="", actions=f'<a class="btn" href="{TERMINE}">Aktuelle Termine ansehen</a><a class="link link-quiet" href="{INSTA}">Instagram</a>'),
    "abgemeldet": dict(
        kicker="Abgemeldet",
        h1="Du bist abgemeldet. <i>Alles gut.</i>",
        lead="Ab jetzt bekommst du keine Mails mehr von mir. Danke, dass du eine Weile mitgelesen hast.",
        steps_tag="Wenn du magst",
        steps=[("", "Schau gern wieder vorbei", "Alles über mich und meine Angebote.", f'<a class="link" href="{START}">Zur Website</a>'),
               ("", "Bleib auf Instagram", "Dort zeige ich, woran ich gerade arbeite.", f'<a class="link" href="{INSTA}">Zu Instagram</a>'),
               ("", "Aus Versehen geklickt?", "Dann trag dich einfach wieder ein.", f'<a class="link" href="{GUIDE_FORM}">Wieder eintragen</a>')],
        track=None, fill="0",
        note=WIEDER, actions=f'<a class="btn" href="{START}">Zur Website</a><a class="link link-quiet" href="{INSTA}">Zu Instagram</a>'),
}


def step_list(t, numbered=True):
    out = []
    for i, (state, title, text, link) in enumerate(t["steps"], 1):
        mark = {"done": '<span class="tag">Erledigt</span>', "now": '<span class="tag">Jetzt</span>'}.get(state, "")
        cls = f' class="is-{state}"' if state else ""
        n = f'<span class="an-n">{i}</span>' if numbered else ""
        link = f"<div>{link}</div>" if link else ""
        out.append(f"<li{cls}>{n}<div><strong>{title}{mark}</strong><p>{text}</p>{link}</div></li>")
    return f'<ol class="an-steps">{"".join(out)}</ol>'


def track(t):
    if not t["track"]:
        return ""
    lis = "".join(f'<li class="is-{s}"><span>{name}</span></li>' for s, name in t["track"])
    return f'<ol class="an-track" style="--fill:{t["fill"]}" aria-label="Fortschritt deiner Anmeldung">{lis}</ol>'


# ---------- Konzept 4 · Brief: links eine persönliche Nachricht mit Porträt, rechts die nächsten Schritte ----------

def letter(slug):
    t = T[slug]
    note = f'<p class="gd-note">{t["note"]}</p>' if t["note"] and slug != "abgemeldet" else ""
    main_actions = ""
    if slug == "bestaetigt":
        main_actions = f'<div class="actions">{DOWNLOAD}</div><p class="gd-note">{PDF_NOTE}</p>'
    elif slug == "postfach":
        main_actions = f'<p class="gd-note">{SPAM}</p>'
    side_extra = f'<div class="actions">{VERTIPPT}</div>' if slug == "postfach" else ""
    if slug == "dabei":
        t = dict(t, steps=t["steps"][:2] + [("", "Bis dahin", "Schau, was gerade ansteht.",
                 f'<div class="actions actions-links"><a class="link" href="{TERMINE}">Termine</a><a class="link link-quiet" href="{INSTA}">Instagram</a></div>')])
    return f"""<section class="s s-aub an-one" id="start">
  <div class="wrap an-letter" data-enter>
    <div class="an-note">
      <div class="an-who">{AVATAR}<p class="kicker"><span>{t["kicker"]}</span></p></div>
      <h1 class="h2">{t["h1"]}</h1>
      <p class="lead">{t["lead"]}</p>
      {main_actions}
    </div>
    <div class="an-next">
      <p class="tag">{t["steps_tag"]}</p>
      {step_list(t)}
      {side_extra}
    </div>
  </div>
</section>"""


# ---------- Konzept 5 · Foto: Hero mit Foto, die Schritte als Linie mit drei Punkten ----------

PHOTO = {
    "postfach": ("portrait-nachdenklich.jpg", "Katharina Niesche sitzt lächelnd im Garten und schaut zur Seite", 692, 900, "50% 25%"),
    "bestaetigt": ("lila-jacke.jpg", "Katharina Niesche in lila Jacke, lacht und öffnet beide Hände", 1600, 1066, "55% 25%"),
    "dabei": ("workshop-lachen.jpg", "Katharina Niesche sitzt lachend mit einer Tasse in einem Workshop-Raum", 1160, 1600, "50% 28%"),
    "abgemeldet": ("katharina-sessel.jpg", "Katharina Niesche im Hängesessel mit einer Tasse in beiden Händen", 931, 1400, "50% 40%"),
}


def photo(slug):
    t = T[slug]
    img, alt, w, h, pos = PHOTO[slug]
    lead = t["lead"]
    actions = t["actions"]
    if slug == "bestaetigt":
        lead += " Und wenn du lieber zu zweit draufschauen willst, buch dir einen Strategie-Infocall."
        actions = f'{DOWNLOAD}<a class="link link-quiet" href="{INFOCALL}">Strategie-Infocall buchen</a>'
    note = f'<p class="gd-note">{t["note"]}</p>' if t["note"] else ""
    return f"""<section class="hero s s-aub an-one an-photo" id="start">
  <div class="hero-photo"><img src="{W}img/{img}" alt="{alt}" width="{w}" height="{h}" style="object-position:{pos}" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-text" data-enter>
      <p class="kicker"><span class="line"></span><span>{t["kicker"]}</span></p>
      <h1 class="h2">{t["h1"]}</h1>
      <p class="lead">{lead}</p>
      {track(t)}
      <div class="actions">{actions}</div>
      {note}
    </div>
  </div>
</section>"""


# ---------- Konzept 6 · Mitte: rundes Porträt, alles mittig, Fortschritt als Linie, Infocall als kleiner Rahmen ----------

def center(slug):
    t = T[slug]
    note = f'<p class="gd-note">{t["note"]}</p>' if t["note"] else ""
    call = ""
    if slug == "bestaetigt":
        call = f"""<div class="an-call"><p><b>Lieber zu zweit?</b> Im Strategie-Infocall schauen wir zusammen auf dein Profil. 45 Minuten, kostenlos per Zoom.</p>{INFOCALL_LINK}</div>"""
    return f"""<section class="s s-aub an-one" id="start">
  <div class="wrap an-center" data-enter>
    {AVATAR}
    <p class="kicker"><span class="line"></span><span>{t["kicker"]}</span><span class="line"></span></p>
    <h1 class="h2">{t["h1"]}</h1>
    {track(t)}
    <p class="lead">{t["lead"]}</p>
    <div class="actions">{t["actions"]}</div>
    {note}
    {call}
  </div>
</section>"""


C4 = {s: letter(s) for s in T}
C5 = {s: photo(s) for s in T}
C6 = {s: center(s) for s in T}


CONCEPTS = [(1, "ruhig", C1), (2, "schritte", C2), (3, "persoenlich", C3), (4, "brief", C4), (5, "foto", C5), (6, "mitte", C6)]
SLUGS = ["postfach", "bestaetigt", "dabei", "abgemeldet"]


# ---------- Vergleichsseite (hängt nicht an design/website/, damit sie auch in der Dateivorschau der App Layout hat) ----------

INFO = {
    1: ("Ruhig",
        "Ein Bildschirm Aubergine, alles mittig wie beim Abschluss. Eine Sache pro Seite, sehr kurz. "
        "Der Infocall ist leise, nur ein Satz mit Link unter dem Download.",
        "Ohne Foto und ohne Abschluss. Wie 404-Konzept 1."),
    2: ("Schritte",
        "Kurzer Kopf auf Aubergine, darunter drei Punkte auf Eierschale wie bei der 404. Auf der Postfach-Seite sind es die drei Schritte "
        "der Anmeldung, auf der Bestätigt-Seite drei Tipps zum Guide. Der Infocall steht als Zeile mit Rahmen darunter, wie auf der Startseite.",
        "Ohne Foto und ohne Abschluss. Am Laptop passen Kopf und Punkte auf einen Bildschirm."),
    3: ("Persönlich",
        "Hero mit Foto von dir, so als würdest du es selbst sagen. Auf der Bestätigt-Seite steht statt Foto der Guide auf Notebook, Tablet "
        "und Papier aus dem Guide-Hero, darunter der Abschluss auf Butter mit dem Infocall.",
        "Fotos: Laptop und Kaffee (Platzhalter bis zum Shooting), Workshop, lila Jacke."),
    4: ("Brief",
        "Links eine kurze Nachricht von dir mit rundem Porträt, rechts hinter einer feinen Linie die drei nächsten Schritte. "
        "Erledigte Schritte sind leise, der aktuelle trägt „Jetzt“. Auf der Bestätigt-Seite ist der Infocall der dritte Schritt.",
        "Alles auf einem Bildschirm, am Handy steht die Nachricht über den Schritten."),
    5: ("Foto",
        "Der Hero mit großem Foto von dir, darin der Fortschritt als Linie mit drei Punkten wie bei „Dein Weg“ auf der Startseite. "
        "Der Infocall steht als leiser Link neben dem Download.",
        "Am Handy ist das Foto ein Streifen oben, damit alles auf einen Bildschirm passt. Fotos: Garten, lila Jacke, Workshop, Hängesessel."),
    6: ("Mitte",
        "Wie Ruhig alles mittig, oben das runde Porträt wie im Linktree, darunter der Fortschritt als Linie. "
        "Der Infocall steht in einem kleinen Rahmen mit feiner Butter-Linie unter dem Download.",
        "Alles auf einem Bildschirm, ohne großes Foto."),
}
PAGE_LABEL = {"postfach": "Postfach", "bestaetigt": "Bestätigt · Guide", "dabei": "Dabei · Events", "abgemeldet": "Abgemeldet"}

INDEX = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vergleich · Anmeldung · Katharina Niesche</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<style>
  :root { --aub: #2D1330; --pflaume: #3B1940; --butter: #F4E3A1; --sand: #F7EBC4; --creme: #FBF4E6; --muted: #D2BFCA; --line: rgba(244, 227, 161, .22); }
  *, *::before, *::after { box-sizing: border-box; }
  body { margin: 0; background: var(--aub); color: var(--sand); font: 300 16px/1.7 'Poppins', system-ui, sans-serif; -webkit-font-smoothing: antialiased; }
  h1, h2 { margin: 0; font: 400 1em/1.05 'Gloock', Georgia, serif; color: var(--creme); text-wrap: balance; }
  h1 i, h2 i { font-style: normal; color: var(--butter); }
  p { margin: 0; text-wrap: pretty; }
  .wrap { max-width: 1440px; margin-inline: auto; padding: clamp(48px, 6vw, 96px) clamp(20px, 5.6vw, 80px); }
  .kicker { display: flex; align-items: center; gap: 16px; font: 600 12px/1.4 'Poppins', sans-serif; letter-spacing: 2.5px; text-transform: uppercase; color: var(--butter); }
  .kicker::before { content: ""; width: 48px; height: 1px; background: currentColor; }
  .head { display: grid; gap: 24px; max-width: 860px; margin-bottom: clamp(40px, 5vw, 72px); }
  .head h1 { font-size: clamp(36px, 4.8vw, 66px); }
  .lead { font-size: 18px; }
  .c { display: grid; gap: 28px; padding: 48px 0 64px; border-top: 1px solid var(--line); }
  .c-text { display: flex; flex-direction: column; gap: 14px; max-width: 860px; }
  .c-top { display: flex; align-items: baseline; gap: 20px; }
  .num { font: 400 clamp(44px, 4.4vw, 60px)/1 'Gloock', serif; color: var(--butter); }
  .c h2 { font-size: clamp(26px, 2.4vw, 34px); }
  .muted { color: var(--muted); font-size: 15px; }
  .pages { display: grid; gap: 24px; grid-template-columns: repeat(2, minmax(0, 1fr)); }
  @media (min-width: 1000px) { .pages { grid-template-columns: repeat(4, minmax(0, 1fr)); } }
  figure { margin: 0; display: flex; flex-direction: column; gap: 10px; }
  figcaption { font: 600 11px/1.4 'Poppins', sans-serif; letter-spacing: 2.5px; text-transform: uppercase; color: var(--muted); }
  figcaption b { color: var(--butter); font-weight: 600; }
  figure a { display: block; background: var(--pflaume); box-shadow: 0 0 0 1px var(--line); transition: transform .45s cubic-bezier(.2, .7, .2, 1), box-shadow .3s; }
  figure a:hover { transform: translateY(-4px); box-shadow: 0 0 0 1px var(--butter); }
  figure img { display: block; width: 100%; height: auto; }
  .desk { margin-top: 6px; }
  .round { margin-top: clamp(64px, 8vw, 120px); }
  .round h2 { font-size: clamp(30px, 3.4vw, 46px); }
  .hint { margin-top: 24px; color: var(--muted); font-size: 14px; }
</style>
</head>
<body>
<!-- Erzeugt von build.py. Nicht von Hand ändern. -->
<main class="wrap">
  <div class="head">
    <p class="kicker">Anmeldung · Gewählt</p>
    <h1>Konzept 3, Persönlich. <i>Jetzt als echte Seiten.</i></h1>
    <p class="lead">Ganz oben stehen die fertigen Seiten aus design/website/, mit kleinem Infocall-Link statt eigenem Abschnitt und größerem Guide-Bild am Laptop. Darunter zum Vergleich Runde 2 und Runde 1. Postfach und Abgemeldet gelten für Guide und Events, Bestätigt ist die Seite für den Guide, Dabei die für die Event-News. Oben das Handy, darunter der Laptop. Ein Klick auf ein Bild öffnet die Seite.</p>
  </div>
{final}
  <div class="head round"><p class="kicker">Runde 2</p><h2>Alles zusammen. <i>Brief, Foto, Mitte.</i></h2></div>
{cards2}
  <div class="head round"><p class="kicker">Runde 1</p><h2>Zum Vergleich. <i>Ruhig, Schritte, Persönlich.</i></h2></div>
{cards1}
  <p class="hint">Die einzelnen Seiten holen ihr Design aus design/website/assets. Im Browser (Safari, Chrome oder das Browser-Fenster der App) sind sie vollständig, in der Dateivorschau der App fehlt das Design.</p>
</main>
</body>
</html>
"""


def final_card():
    figs = []
    for i, slug in enumerate(SLUGS, 1):
        f = f"final-{slug}"
        figs.append(f"""      <figure><figcaption><b>{i}</b> · {PAGE_LABEL[slug]}</figcaption><a href="{W}{slug}.html"><img src="vorschau/{f}-handy.jpg" alt="{PAGE_LABEL[slug]}, fertige Seite, auf dem Handy" loading="lazy"></a>
        <a class="desk" href="{W}{slug}.html"><img src="vorschau/{f}-desktop.jpg" alt="{PAGE_LABEL[slug]}, fertige Seite, am Laptop" loading="lazy"></a></figure>""")
    figs = "\n".join(figs)
    return f"""  <article class="c">
    <div class="c-text">
      <div class="c-top"><span class="num">3</span><h2>Persönlich, fertig</h2></div>
      <p>Hero mit Foto von dir auf Postfach, Dabei und Abgemeldet. Auf Bestätigt der Guide auf Notebook, Tablet und Papier, daneben der Download und der leise Link „Lieber zu zweit? Infocall buchen“.</p>
      <p class="muted">Liegt in design/website/: postfach.html, bestaetigt.html, dabei.html, abgemeldet.html. Das Postfach-Foto ist ein Platzhalter bis zum Shooting.</p>
    </div>
    <div class="pages">
{figs}
    </div>
  </article>"""


def card(n, key):
    title, desc, note = INFO[n]
    figs = []
    for slug in SLUGS:
        f = f"{n}-{key}-{slug}"
        figs.append(f"""      <figure><figcaption><b>{SLUGS.index(slug) + 1}</b> · {PAGE_LABEL[slug]}</figcaption><a href="{f}.html"><img src="vorschau/{f}-handy.jpg" alt="Konzept {n}, {title}, {PAGE_LABEL[slug]}, auf dem Handy" loading="lazy"></a>
        <a class="desk" href="{f}.html"><img src="vorschau/{f}-desktop.jpg" alt="Konzept {n}, {title}, {PAGE_LABEL[slug]}, am Laptop" loading="lazy"></a></figure>""")
    figs = "\n".join(figs)
    return f"""  <article class="c">
    <div class="c-text">
      <div class="c-top"><span class="num">{n}</span><h2>{title}</h2></div>
      <p>{desc}</p>
      <p class="muted">{note}</p>
    </div>
    <div class="pages">
{figs}
    </div>
  </article>"""


if __name__ == "__main__":
    names = []
    for n, key, pages in CONCEPTS:
        for slug in SLUGS:
            name = f"{n}-{key}-{slug}.html"
            (HERE / name).write_text(page(n, slug, pages[slug]), encoding="utf-8")
            names.append(name)
    cards = {n: card(n, k) for n, k, _ in CONCEPTS}
    html = INDEX.replace("{final}", final_card()).replace("{cards2}", "\n".join(cards[n] for n in (4, 5, 6))).replace("{cards1}", "\n".join(cards[n] for n in (1, 2, 3)))
    (HERE / "index.html").write_text(html, encoding="utf-8")
    print("ok:", len(names), "Seiten + index.html")
