"""Baut die drei Konzepte für die 404-Seite (Runde 1, 19.12.2026).

Kopfzeile und Footer kommen aus design/website/vorlage.html, damit sie genau gleich bleiben.
Die Konzepte nutzen nur Bausteine, die es schon gibt (Hero, Kopf wie bei Rechtliches,
Lern mich kennen, Abschluss). Aufruf: python3 build.py im Ordner design/konzepte/404.

Die Bilder in vorschau/ entstehen mit Chromium headless bei reduzierter Bewegung, laufender Server
„website“: Desktop 1440 × 900 (Wegweiser 1440 × 1560, ganze Seite), Handy 390 × 844 bei doppelter Auflösung.
"""
import re
from pathlib import Path

HERE = Path(__file__).parent
W = "../../website/"
VORLAGE = (HERE / W / "vorlage.html").read_text(encoding="utf-8")


def prefix(html):
    """Relative Links der Vorlage auf design/website/ umbiegen."""
    return re.sub(r'(href|src)="(?!https?:|#|mailto:)([^"]+)"', lambda m: f'{m[1]}="{W}{m[2]}"', html)


HEADER = prefix(re.search(r"<header.*?</header>", VORLAGE, re.S)[0])
FOOTER = prefix(re.search(r"<footer.*?</footer>", VORLAGE, re.S)[0])

LEAD = ("Die Seite, die du suchst, gibt es nicht oder nicht mehr. Vielleicht ist der Link alt "
        "oder in der Adresse steckt ein Tippfehler.")


def page(name, main):
    return f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Seite nicht gefunden · Katharina Niesche</title>
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="{W}assets/tokens.css">
<link rel="stylesheet" href="{W}assets/website.css">
<link rel="stylesheet" href="404.css">
<script src="{W}assets/website.js" defer></script>
</head>
<body>
<!-- Erzeugt von build.py ({name}). Nicht von Hand ändern. -->
{HEADER}

<main>
{main}
</main>

{FOOTER}

</body>
</html>
"""


def concept_1():
    """Ruhig: ein Bildschirm Aubergine, alles mittig, wie ein Abschluss auf dunkler Fläche."""
    return f"""<section class="section full s s-aub nf-calm" id="start">
  <div class="wrap closing" data-enter>
    <p class="kicker"><span class="line"></span><span>Fehler 404</span><span class="line"></span></p>
    <h1>Hier ist nichts. <i>Lass uns umdrehen.</i></h1>
    <p class="promise">{LEAD} Auf der Startseite findest du alles, was es hier gibt.</p>
    <div class="actions"><a class="btn" href="{W}index.html">Zur Startseite</a><a class="link link-quiet" href="{W}guide.html">Free Guide holen</a></div>
  </div>
</section>"""


def concept_2():
    """Wüste: der Hero der Startseite mit dem Foto aus der Felslandschaft."""
    return f"""<section class="hero s s-aub" id="start">
  <div class="hero-photo"><img src="{W}img/wueste.jpg" alt="Katharina Niesche im langen Kleid in einer roten Felslandschaft, einen Arm in die Luft gestreckt" width="1600" height="1248" style="object-position:60% 40%" fetchpriority="high"></div>
  <div class="wrap">
    <div class="hero-text" data-enter>
      <p class="kicker"><span class="line"></span><span>Fehler 404</span></p>
      <h1 class="h-hero"><span class="ln"><span>Weit und breit</span></span><span class="ln"><span>keine Seite.</span></span><span class="ln"><span><i>Nur ich.</i></span></span></h1>
      <p class="lead">{LEAD} Lass uns von der Startseite aus weitergehen.</p>
      <div class="actions"><a class="btn" href="{W}index.html">Zur Startseite</a><a class="link link-quiet" href="{W}guide.html">Free Guide holen</a></div>
    </div>
  </div>
</section>"""


def concept_3():
    """Wegweiser: kurzer Kopf, drei Wege weiter auf Eierschale, dann der Abschluss."""
    return f"""<section class="s s-aub rt-head" id="start">
  <div class="wrap">
    <div class="stack" data-enter>
      <p class="kicker"><span class="line"></span><span>Fehler 404</span></p>
      <h1 class="h2">Hier geht es nicht weiter. <i>Dafür hier.</i></h1>
      <p class="lead measure">{LEAD} Such dir einfach aus, wo du weiterlesen willst.</p>
    </div>
  </div>
</section>

<section class="section s s-egg">
  <div class="wrap">
    <ol class="um-kennen" data-stagger><li><p class="tag">1:1 Mentoring</p><strong>Business is Calling</strong><p>Neubau, wenn du ganz neu startest. Umbau, wenn dein Angebot steht und du es für zahlende Kunden schärfen willst.</p><a class="link" href="{W}index.html#wege">Deinen Weg finden</a></li><li><p class="tag">Free Guide · kostenlos</p><strong>Warum ich dir folge und buche</strong><p>Damit du erkennst, was du ändern musst, damit potenzielle Kunden bei dir bleiben und dir folgen.</p><a class="link" href="{W}guide.html">Guide holen</a></li><li><p class="tag">Über mich</p><strong>Hey, ich bin Katharina</strong><p>Von der Bank über den Motorradunfall bis zum eigenen Coaching-Business.</p><a class="link" href="{W}ueber-mich.html">Meine Story lesen</a></li></ol>
  </div>
</section>

<section class="section s s-but">
  <div class="wrap closing reveal">
    <h2>Lieber direkt reden? <i>Dann ruf mich an.</i></h2>
    <a class="btn" href="#">Strategie-Infocall buchen</a>
  </div>
</section>"""


CONCEPTS = [
    ("1-ruhig.html", concept_1),
    ("2-wueste.html", concept_2),
    ("3-wegweiser.html", concept_3),
]

# Vergleichsseite: hängt nicht an ../../website/, damit sie auch in der Dateivorschau der App
# mit Layout erscheint. Farben und Schriften sind die aus tokens.css, die Bilder liegen in vorschau/.
CARDS = [
    ("1", "Ruhig", "1-ruhig",
     "Ein Bildschirm Aubergine, alles mittig wie beim Abschluss. „Hier ist nichts. Lass uns umdrehen.“ Darunter der Button zur Startseite und der Free Guide als leiser Link.",
     "Kurz, klar, ohne Foto. Danach direkt der Footer."),
    ("2", "Wüste", "2-wueste",
     "Der Hero der Startseite mit dem Foto aus der roten Felslandschaft. „Weit und breit keine Seite. Nur ich.“ Mit einem Augenzwinkern, so wie du sprichst.",
     "Das Foto ist auch der Hero der Neubau-Seite."),
    ("3", "Wegweiser", "3-wegweiser",
     "Kurzer Kopf wie bei Rechtliches, darunter auf Eierschale drei Wege weiter (1:1 Mentoring, Free Guide, Über mich) wie „Lern mich kennen“. Zum Schluss der Abschluss mit Strategie-Infocall.",
     "Gewählt am 19.12.2026, übernommen ohne den Abschluss. Kopf und Wege passen am Laptop zusammen auf einen Bildschirm, siehe design/website/404.html. Das Bild zeigt noch den Entwurf."),
]

CARD = """  <article class="c">
    <div class="c-text">
      <span class="num">{n}</span>
      <h2>{title}</h2>
      <p>{desc}</p>
      <p class="muted">{note}</p>
      <a class="link" href="{file}.html">Im Browser öffnen →</a>
    </div>
    <div class="c-shots">
      <figure class="desk"><figcaption>Desktop · 1440 breit</figcaption><a href="{file}.html"><img src="vorschau/{file}-desktop.jpg" alt="Konzept {n}, {title}, am Desktop" loading="lazy"></a></figure>
      <figure class="phone"><figcaption>Handy · 390 breit</figcaption><a href="{file}.html"><img src="vorschau/{file}-handy.jpg" alt="Konzept {n}, {title}, auf dem Handy" loading="lazy"></a></figure>
    </div>
  </article>"""

INDEX = """<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vergleich · 404 · Katharina Niesche</title>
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
  .c { display: grid; gap: 32px; padding: 48px 0 64px; border-top: 1px solid var(--line); }
  @media (min-width: 1000px) { .c { grid-template-columns: minmax(0, 3fr) minmax(0, 9fr); gap: 56px; } }
  .c-text { display: flex; flex-direction: column; gap: 14px; }
  .num { font: 400 clamp(44px, 4.4vw, 60px)/1 'Gloock', serif; color: var(--butter); }
  .c h2 { font-size: clamp(26px, 2.4vw, 34px); }
  .muted { color: var(--muted); font-size: 15px; }
  .link { align-self: flex-start; margin-top: 8px; font: 600 12px/1.2 'Poppins', sans-serif; letter-spacing: 2.2px; text-transform: uppercase; color: var(--butter); text-decoration: none; border-bottom: 1px solid currentColor; padding-bottom: 4px; }
  .c-shots { display: grid; gap: 24px; align-items: start; }
  @media (min-width: 700px) { .c-shots { grid-template-columns: minmax(0, 1fr) 220px; } }
  figure { margin: 0; display: flex; flex-direction: column; gap: 10px; }
  figcaption { font: 600 11px/1.4 'Poppins', sans-serif; letter-spacing: 2.5px; text-transform: uppercase; color: var(--muted); }
  figure a { display: block; background: var(--pflaume); box-shadow: 0 0 0 1px var(--line); transition: transform .45s cubic-bezier(.2, .7, .2, 1), box-shadow .3s; }
  figure a:hover { transform: translateY(-4px); box-shadow: 0 0 0 1px var(--butter); }
  figure img { display: block; width: 100%; height: auto; }
  .hint { margin-top: 24px; color: var(--muted); font-size: 14px; }
</style>
</head>
<body>
<!-- Erzeugt von build.py. Nicht von Hand ändern. -->
<main class="wrap">
  <div class="head">
    <p class="kicker">404 · Runde 1</p>
    <h1>Drei Konzepte für die 404. <i>Welches nimmst du?</i></h1>
    <p class="lead">Die Seite erscheint, wenn jemand eine Adresse aufruft, die es nicht gibt. Alle drei nutzen nur Bausteine, die es schon gibt. Kopfzeile und Footer sind wie auf allen Seiten. Ein Klick auf ein Bild öffnet das Konzept zum Ausprobieren.</p>
  </div>
{cards}
  <p class="hint">Die einzelnen Konzepte holen ihr Design aus design/website/assets. Im Browser (Safari, Chrome oder das Browser-Fenster der App) sind sie vollständig, in der Dateivorschau der App fehlt das Design.</p>
</main>
</body>
</html>
"""

if __name__ == "__main__":
    for name, fn in CONCEPTS:
        (HERE / name).write_text(page(name, fn()), encoding="utf-8")
    cards = "\n".join(CARD.format(n=n, title=t, file=f, desc=d, note=no) for n, t, f, d, no in CARDS)
    (HERE / "index.html").write_text(INDEX.replace("{cards}", cards), encoding="utf-8")
    print("ok:", ", ".join(n for n, _ in CONCEPTS), "+ index.html")
