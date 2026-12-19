"""Baut die drei Konzepte für die Seiten unter Rechtliches (Runde 1, 19.12.2026).

Text 1:1 aus archive/pages/impressum/content.md, nur der eine Satz mit „Sie“ steht in Du-Form
(so mit Katharina abgesprochen). Aufruf: python3 build.py im Ordner design/konzepte/rechtliches.
"""
from pathlib import Path

HERE = Path(__file__).parent
W = "../../website/"

KICKER = '<p class="kicker"><span class="line"></span><span>Rechtliches</span></p>'
H1 = '<h1 class="h2">Impressum. <i>Wer hinter dieser Seite steht.</i></h1>'

MAIL = '<a class="rt-mail" href="mailto:coaching@katharinaniesche.de">coaching@katharinaniesche.de</a>'
ADDR = '<address class="rt-addr">Katharina Niesche<br>Grunaer Straße 28a<br>01069 Dresden<br>Deutschland</address>'

# (Titel, Inhalt als HTML)
SECTIONS = [
    ("Angaben gemäß § 5 DDG", ADDR),
    ("Kontakt", f"<p>E-Mail: {MAIL}</p>"),
    ("Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV", "<p>Katharina Niesche</p>"),
    ("Haftung für Inhalte", "<p>Inhalte meiner Seiten wurden mit größter Sorgfalt und bestem Gewissen erstellt. Für die Richtigkeit, Vollständigkeit und Aktualität der bereitgestellten Seiten und Inhalte kann ich jedoch keine Gewähr übernehmen. Als Diensteanbieter bin ich gemäß § 7 Abs. 1 DDG für eigene Inhalte auf diesen Seiten nach den allgemeinen Gesetzen verantwortlich. Nach §§ 8 bis 10 DDG bin ich als Diensteanbieter jedoch nicht verpflichtet, übermittelte oder gespeicherte fremde Informationen zu überwachen oder nach Umständen zu forschen, die auf eine rechtswidrige Tätigkeit hinweisen. Verpflichtungen zur Entfernung oder Sperrung der Nutzung von Informationen nach den allgemeinen Gesetzen bleiben hiervon unberührt. Eine diesbezügliche Haftung ist jedoch erst ab dem Zeitpunkt der Kenntnis einer konkreten Rechtsverletzung möglich. Bei Bekanntwerden von entsprechenden Rechtsverletzungen werde ich entsprechende Inhalte und Links umgehend entfernen.</p>"),
    ("Haftung für Links", "<p>Mein Angebot enthält Links zu externen Webseiten Dritter, auf deren Inhalte ich keinen Einfluss habe. Aus diesem Grund kann ich für diese Inhalte auch keine Gewähr übernehmen. Für die Inhalte der verlinkten Seiten ist stets der jeweilige Anbieter oder Betreiber der Seiten verantwortlich. Die verlinkten Seiten wurden zum Zeitpunkt der Verlinkung auf mögliche Rechtsverstöße überprüft. Rechtswidrige Inhalte waren zum Zeitpunkt der Verlinkung nicht erkennbar. Eine permanente inhaltliche Kontrolle der verlinkten Seiten ist jedoch ohne konkrete Anhaltspunkte einer Rechtsverletzung nicht zumutbar. Bei Bekanntwerden von Rechtsverletzungen werde ich derartige Links umgehend entfernen.</p>"),
    ("Urheberrecht", "<p>Die auf meiner Website veröffentlichten Inhalte, Werke und bereitgestellten Informationen unterliegen dem deutschen Urheberrecht. Die Vervielfältigung, Bearbeitung, Verbreitung und jede Art der Verwertung außerhalb der Grenzen des Urheberrechts bedürfen der schriftlichen Zustimmung des jeweiligen Autors bzw. Erstellers. Downloads und Kopien dieser Seite sind nur für den privaten, nicht kommerziellen Gebrauch gestattet. Soweit die Inhalte auf dieser Seite nicht von mir erstellt wurden, werden die Urheberrechte Dritter beachtet. Insbesondere werden Inhalte Dritter als solche gekennzeichnet. Solltest du trotzdem auf eine Urheberrechtsverletzung aufmerksam werden, bitte ich um einen entsprechenden Hinweis. Bei Bekanntwerden von Rechtsverletzungen werde ich derartige Inhalte umgehend entfernen.</p>"),
]


def page(title, main, extra_head=""):
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Katharina Niesche</title>
<meta name="description" content="Impressum der Website von Katharina Niesche, Business-Mentorin für Coaches.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="{W}assets/tokens.css">
<link rel="stylesheet" href="{W}assets/website.css">
<link rel="stylesheet" href="rechtliches.css">
<script src="{W}assets/website.js" defer></script>{extra_head}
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
{main}
</main>

<footer class="footer s s-nacht">
  <div class="wrap">
    <div class="footer-top"><span class="footer-name">Katharina <i>Niesche</i></span><span class="tag">Business-Mentorin für Coaches</span></div>
    <div class="footer-cols">
      <div><p class="tag">Seiten</p><a href="{W}ueber-mich.html">Über mich</a><a href="{W}neubau.html">1:1 Mentoring</a><a href="{W}guide.html">Kostenfreier Guide</a><a href="{W}veranstaltungen.html">Veranstaltungen</a><a href="#">Mein Podcast</a></div>
      <div><p class="tag">Social Media</p><a href="https://www.instagram.com/katharinaniesche">Instagram</a><a href="https://open.spotify.com/show/3E35kanFLtbwVKBiv0YYSd">Spotify</a><a href="#">YouTube</a></div>
      <div><p class="tag">Rechtliches</p><a href="#">Datenschutzerklärung</a><a href="#start" aria-current="page">Impressum</a><span class="muted footer-copy">© 2026 Katharina Niesche</span></div>
    </div>
  </div>
</footer>

</body>
</html>
"""


def concept_1():
    blocks = "\n".join(
        f'      <div class="rt-calm-block reveal"><h2 class="rt-title">{t}</h2><div class="rt-text">{body}</div></div>'
        for t, body in SECTIONS
    )
    main = f"""<section class="s s-aub rt-head rt-calm-head" id="start">
  <div class="wrap">
    <div class="stack" data-enter>
      {KICKER}
      {H1}
    </div>
  </div>
</section>

<section class="section s s-egg">
  <div class="wrap">
    <div class="rt-calm">
{blocks}
    </div>
  </div>
</section>"""
    return page("Impressum · Konzept 1 Ruhig", main)


def concept_2():
    rows = "\n".join(
        f'      <li class="reveal"><div class="rt-rows-left"><span aria-hidden="true">{i:02d}</span><h2 class="rt-title">{t}</h2></div><div class="rt-text">{body}</div></li>'
        for i, (t, body) in enumerate(SECTIONS, 1)
    )
    main = f"""<section class="section s s-aub" id="start">
  <div class="wrap">
    <div class="stack section-head-lg" data-enter>
      {KICKER}
      {H1}
    </div>
    <ol class="rt-rows">
{rows}
    </ol>
  </div>
</section>"""
    return page("Impressum · Konzept 2 Zwei Spalten", main)


def concept_3():
    card = f"""<div class="rt-card reveal">
        <div><p class="tag">{SECTIONS[0][0]}</p><p class="rt-card-name">Katharina Niesche</p><p>Grunaer Straße 28a<br>01069 Dresden<br>Deutschland</p></div>
        <div><p class="tag">{SECTIONS[1][0]}</p><p>E-Mail: {MAIL}</p></div>
        <div><p class="tag">{SECTIONS[2][0]}</p><p>Katharina Niesche</p></div>
      </div>"""
    rest = SECTIONS[3:]
    ids = ["haftung-inhalte", "haftung-links", "urheberrecht"]
    toc = "".join(f'<li><a href="#{a}"><span>{i:02d}</span>{t}</a></li>' for i, ((t, _), a) in enumerate(zip(rest, ids), 1))
    arts = "\n".join(
        f'      <article id="{a}" class="reveal"><h2 class="rt-title"><span>{i:02d}</span>{t}</h2><div class="rt-text">{body}</div></article>'
        for i, ((t, body), a) in enumerate(zip(rest, ids), 1)
    )
    main = f"""<section class="s s-aub rt-head" id="start">
  <div class="wrap rt-card-grid">
    <div class="stack" data-enter>
      {KICKER}
      {H1}
    </div>
    {card}
  </div>
</section>

<section class="section s s-egg">
  <div class="wrap rt-toc-grid">
    <div class="rt-toc-col">
      <nav class="rt-toc" aria-label="Inhalt dieser Seite">
        <p class="tag">Inhalt</p>
        <ol>{toc}</ol>
      </nav>
    </div>
    <div class="rt-articles">
{arts}
    </div>
  </div>
</section>"""
    return page("Impressum · Konzept 3 Visitenkarte", main, '\n<script src="rechtliches.js" defer></script>')


CONCEPTS = [
    ("1-ruhig.html", "Ruhig", concept_1,
     "Kurzer Kopf auf Aubergine, alles mittig. Darunter Eierschale mit einer schmalen Textspalte, die sechs Abschnitte sind nur durch feine Linien getrennt. Wirkt wie eine gut gesetzte Buchseite.",
     "Datenschutz: dieselbe Spalte, einfach länger."),
    ("2-spalten.html", "Zwei Spalten", concept_2,
     "Alles auf Aubergine, wie ein Teil der Website. Links Nummer und Titel in Gloock, rechts der Text. Das Muster von „Wofür ich stehe“ auf Über mich, hier als Zeilen untereinander.",
     "Datenschutz: 24 nummerierte Zeilen, die Nummern helfen beim Wiederfinden."),
    ("3-visitenkarte.html", "Visitenkarte und Inhalt", concept_3,
     "Im Kopf steht rechts groß, wer hinter der Seite steht, mit Adresse und E-Mail. Darunter auf Eierschale links ein Inhaltsverzeichnis, das beim Scrollen stehen bleibt und den aktuellen Abschnitt zeigt.",
     "Datenschutz: hier am stärksten, das Verzeichnis führt durch alle 24 Abschnitte."),
]


CHOSEN = "<span class=\"tag\">Gewählt am 19.12.2026</span>"


def overview():
    items = "".join(
        f'<li><a href="{f}"><span class="num">{i}</span>{CHOSEN if i == 3 else ""}<strong>{name}</strong><p>{desc}</p><p class="muted">{ds}</p><span class="link">Ansehen</span></a></li>'
        for i, (f, name, _, desc, ds) in enumerate(CONCEPTS, 1)
    )
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vergleich · Rechtliches · Katharina Niesche</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="{W}assets/tokens.css">
<link rel="stylesheet" href="{W}assets/website.css">
<link rel="stylesheet" href="rechtliches.css">
</head>
<body>
<!-- Erzeugt von build.py. Nicht von Hand ändern. -->
<main>
<section class="section s s-aub">
  <div class="wrap">
    <div class="stack section-head-lg">
      <p class="kicker"><span class="line"></span><span>Impressum · Runde 1</span></p>
      <h1 class="h2">Drei Konzepte für Rechtliches. <i>Welches nimmst du?</i></h1>
      <p class="lead measure">Das gewählte Konzept gilt für Impressum und Datenschutz. Der Text ist 1:1 von der jetzigen Seite, nur der Satz zum Urheberrecht duzt jetzt. Kopfzeile und Footer sind wie auf allen Seiten, ohne Abschluss und ohne Button.</p>
    </div>
    <ol class="rt-cmp">{items}</ol>
  </div>
</section>
</main>
</body>
</html>
"""


if __name__ == "__main__":
    for f, _, fn, _, _ in CONCEPTS:
        (HERE / f).write_text(fn(), encoding="utf-8")
    (HERE / "index.html").write_text(overview(), encoding="utf-8")
    print("fertig:", ", ".join(c[0] for c in CONCEPTS), "+ index.html")
