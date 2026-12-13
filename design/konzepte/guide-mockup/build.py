"""Baut index.html: fünf Konzepte für das Bild vom Guide im Hero der Free-Guide-Seite.

Aufruf:  python3 build.py
Die Geräte sind Strichzeichnungen wie Brand-Villa und Telefon (pathLength="1"), sie zeichnen sich beim Ansehen
und danach ploppt die Seite aus dem Guide auf. Styles in mockup.css, Verhalten in mockup.js.
"""
import math
from pathlib import Path

HERE = Path(__file__).parent

# ---------------------------------------------------------------- Zeichnungen

def rr(x, y, w, h, r):
    """Pfad für ein Rechteck mit runden Ecken."""
    return (f"M{x + r} {y}H{x + w - r}A{r} {r} 0 0 1 {x + w} {y + r}V{y + h - r}A{r} {r} 0 0 1 {x + w - r} {y + h}"
            f"H{x + r}A{r} {r} 0 0 1 {x} {y + h - r}V{y + r}A{r} {r} 0 0 1 {x + r} {y}Z")


def p(d, d_ms, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<path{c} d="{d}" pathLength="1" style="--d:{d_ms}"/>'


# Notebook von vorn: Deckel, Bildschirm, Kamera, Tastaturteil leicht von oben, Griffmulde vorn
LAPTOP = dict(vb=(640, 364), scr=(86, 18, 468, 282), paths=[
    (rr(70, 2, 500, 318, 16), 0, "mk-body"),
    (rr(86, 18, 468, 282, 4), 260, "mk-fine"),
    ("M318 10h4", 420, ""),
    ("M70 320H570", 380, "mk-fine"),
    ("M48 322H592L624 346Q630 354 618 354H22Q10 354 16 346Z", 480, "mk-body"),
    ("M22 354Q26 362 40 362H600Q614 362 618 354", 640, ""),
    ("M286 354q3 5 10 5h48q7 0 10 -5", 760, "mk-fine"),
    ("M120 336H520M100 344H540", 820, "mk-fine"),
])
# Tablet im Hochformat
TABLET = dict(vb=(300, 410), scr=(20, 20, 260, 370), paths=[
    (rr(6, 6, 288, 398, 24), 0, "mk-body"),
    (rr(20, 20, 260, 370, 6), 260, "mk-fine"),
    ("M149 13h2", 420, ""),
    ("M232 3H264", 480, "mk-btn"),
])
# Handy
PHONE = dict(vb=(150, 304), scr=(10, 10, 130, 284), paths=[
    (rr(4, 4, 142, 296, 24), 0, "mk-body"),
    (rr(10, 10, 130, 284, 18), 240, "mk-fine"),
    (rr(58, 18, 34, 10, 5), 380, ""),
    ("M2 84V104M2 114V136M148 96V134", 440, "mk-btn"),
])


def pencil_paths():
    tip, end = (6, 154), (112, 12)
    vx, vy = end[0] - tip[0], end[1] - tip[1]
    ln = math.hypot(vx, vy)
    ux, uy = vx / ln, vy / ln
    nx, ny = -uy, ux
    hw = 5.2

    def pt(base, along, side):
        return (round(base[0] + ux * along + nx * side, 1), round(base[1] + uy * along + ny * side, 1))

    a, b = pt(tip, 20, hw), pt(tip, 20, -hw)
    c, d = pt(end, 0, -hw), pt(end, 0, hw)
    f1, f2 = pt(end, -16, hw), pt(end, -16, -hw)
    l1, l2 = pt(tip, 7, 2), pt(tip, 7, -2)
    body = f"M{tip[0]} {tip[1]}L{a[0]} {a[1]}L{d[0]} {d[1]}Q{end[0] + ux * 6} {end[1] + uy * 6} {c[0]} {c[1]}L{b[0]} {b[1]}Z"
    return [
        (body, 0, "mk-body"),
        (f"M{a[0]} {a[1]}L{b[0]} {b[1]}", 200, "mk-fine"),
        (f"M{f1[0]} {f1[1]}L{f2[0]} {f2[1]}", 260, "mk-fine"),
        (f"M{l1[0]} {l1[1]}L{l2[0]} {l2[1]}", 300, "mk-tip"),
    ]


PENCIL = dict(vb=(120, 160), paths=pencil_paths())


def svg(dev, cls=""):
    w, h = dev["vb"]
    inner = "".join(p(d, ms, c) for d, ms, c in dev["paths"])
    return f'<svg class="mk-draw {cls}" viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false">{inner}</svg>'


def scr_style(dev):
    w, h = dev["vb"]
    x, y, sw, sh = dev["scr"]
    return f"left:{x / w * 100:.3f}%;top:{y / h * 100:.3f}%;width:{sw / w * 100:.3f}%;height:{sh / h * 100:.3f}%"


def device(kind, x, y, dw, o, pop, screen, extra=""):
    dev = {"laptop": LAPTOP, "tablet": TABLET, "phone": PHONE}[kind]
    return (f'<div class="mk-dev mk-{kind}" style="--x:{x};--y:{y};--dw:{dw};--o:{o};--pop:{pop}">'
            f'{svg(dev)}<div class="mk-scr" style="{scr_style(dev)}">{screen}</div>{extra}</div>')


# ---------------------------------------------------------------- Bildschirme

LENA_HOOK = "Du bist seit 3 Monaten Chefin und machst die fachlichen Themen immer noch selbst?"
LENA_KLAR = "Ich helfe dir, als neue Chefin klar zu führen, ohne alles selbst zu machen."
CPS = 34  # Millisekunden pro Buchstabe


def page7(start):
    """Seite „Probier es aus“ von Station 01 mit Lenas Antworten, die sich ab start (ms) eintippen."""
    t2 = start + len(LENA_HOOK) * CPS + 500
    tc = t2 + len(LENA_KLAR) * CPS + 600
    html = (f'<div class="mk-page"><img src="img/s-07.jpg" alt="" width="909" height="1287">'
            f'<span class="mk-f" style="left:10.58%;top:54.72%;width:81.86%;height:2.67%" data-type="{LENA_HOOK}" data-at="{start}"></span>'
            f'<span class="mk-f mk-multi" style="left:10.58%;top:62.75%;width:81.86%;height:5.7%" data-type="{LENA_KLAR}" data-at="{t2}"></span>'
            f'<svg class="mk-check" style="left:67.75%;top:91.55%;width:2.8%" viewBox="0 0 20 20" data-on-at="{tc}" aria-hidden="true">'
            f'<path d="M3 11L8 16L17 4" pathLength="1"/></svg></div>')
    return html, tc


def img_page(n):
    return f'<div class="mk-page"><img src="img/s-{n:02d}.jpg" alt="" width="909" height="1287"></div>'


def pdf_window(cur, inner, zoom=False, total=38):
    thumbs = "".join(f'<img class="{"is-cur" if i == cur else ""}" src="img/t-{i:02d}.jpg" alt="" width="150" height="212">' for i in range(1, 8))
    return (f'<div class="mk-bar"><i></i><i></i><i></i><em>Warum ich dir folge und buche.pdf</em><b>{cur} / {total}</b></div>'
            f'<div class="mk-view"><div class="mk-thumbs">{thumbs}</div>'
            f'<div class="mk-doc{" mk-zoom" if zoom else ""}"><div class="mk-doc-in">{inner}</div></div></div>')


def phone_scroll():
    return f'<div class="mk-phone-pages">{img_page(5)}{img_page(6)}</div>'


# ---------------------------------------------------------------- Konzepte

def k1():
    pg, tc = page7(4300)
    scr = pdf_window(7, pg, zoom=True)
    stage = device("laptop", 0, 0, 640, 0, 1500, scr)
    # Scrollen: erst zu den Feldern, am Ende nach unten zur Bewertung
    stage = stage.replace('<div class="mk-doc-in">', f'<div class="mk-doc-in" data-on-at="2500" data-on2-at="{tc - 1300}">', 1)
    return dict(w=640, h=364, stage=stage, num="01", name="Notebook allein",
                desc="Das Notebook zeichnet sich, dann geht der Bildschirm an. Die Seite „Probier es aus“ ist auf Breite gezoomt, so wie man am Notebook ausfüllt. Lenas Antworten tippen sich in die gelben Felder, die Seite scrollt mit und am Ende kommt der Haken bei „Steht“.",
                tags="Ohne Handy · eine Seite · Felder füllen sich")


def k2():
    pg, tc = page7(3600)
    screen = f'{img_page(1)}<div class="mk-flip" data-on-at="2500">{pg}</div>'
    pencil = f'<div class="mk-pencil" style="--o:700">{svg(PENCIL)}</div>'
    stage = device("tablet", 30, 6, 300, 0, 1300, screen) + pencil
    return dict(w=400, h=420, stage=stage, num="02", name="Tablet mit Stift",
                desc="Ein Tablet im Hochformat mit Stift, beide zeichnen sich. Erst leuchtet das Cover auf, dann blättert es zu „Probier es aus“ und der Stift schreibt Lenas Antworten in die Felder. Zeigt am stärksten, dass man im Guide arbeitet.",
                tags="Ohne Handy · Cover, dann Workbook · Stift schreibt")


def k3():
    pg, tc = page7(3900)
    lap = device("laptop", 0, 0, 560, 0, 1500, pdf_window(7, pg))
    tab = device("tablet", 468, 122, 202, 800, 2300, img_page(1))
    return dict(w=672, h=400, stage=lap + tab, num="03", name="Notebook und Tablet",
                desc="Hinten das Notebook mit einer ganzen Seite zum Ausfüllen, vorne rechts das Tablet mit dem Cover. Erst zeichnet sich das Notebook, dann das Tablet, dann gehen nacheinander die Bildschirme an.",
                tags="Ohne Handy · zwei Geräte · Cover vorn")


def k4():
    pg, tc = page7(4200)
    line = ('<svg class="mk-draw mk-floor" viewBox="0 0 690 240" preserveAspectRatio="none" aria-hidden="true">'
            '<path class="mk-fine" d="M0 238H690" pathLength="1" style="--d:0"/></svg>')
    tab = device("tablet", 0, 18, 160, 300, 1900, img_page(1))
    lap = device("laptop", 184, 4, 410, 0, 1500, pdf_window(7, pg))
    pho = device("phone", 620, 96, 70, 600, 2300, phone_scroll())
    return dict(w=690, h=240, stage=line + tab + lap + pho, num="04", name="Alle drei nebeneinander",
                desc="Notebook, Tablet und Handy stehen ruhig nebeneinander auf einer Linie, nichts überlappt. Sie zeichnen sich nacheinander und dann geht ein Bildschirm nach dem anderen an. Jedes Gerät zeigt eine andere Seite.",
                tags="Mit Handy · nebeneinander · ruhig")


def k5():
    pg, tc = page7(3700)
    lap = device("laptop", 70, 24, 500, 0, 1500, pdf_window(1, img_page(1)))
    pho = device("phone", 0, 250, 72, 500, 2000, phone_scroll())
    out = f'<div class="mk-out" style="--x:420;--y:96;--dw:210" data-on-at="2700">{pg}</div>'
    return dict(w=660, h=400, stage=lap + pho + out, num="05", name="Die Seite ploppt raus",
                desc="Das Notebook zeigt das Cover. Dann ploppt die Seite „Probier es aus“ aus dem Bildschirm heraus und bleibt groß davor stehen, dort tippen sich Lenas Antworten ein. Klein links das Handy.",
                tags="Mit Handy · Seite kommt nach vorn · am größten")


# ---------------------------------------------------------------- Seite

FORM = """<div class="gd-signup">
      <h2 class="gd-form-title">Hol dir deinen Guide</h2>
      <form class="gd-form" action="#" method="post" onsubmit="return false">
        <div class="gd-field"><label for="{k}-vorname">Vorname*</label><input id="{k}-vorname" type="text" autocomplete="off"></div>
        <div class="gd-field"><label for="{k}-mail">E-Mail-Adresse*</label><input id="{k}-mail" type="email" autocomplete="off"></div>
        <label class="gd-consent"><input type="checkbox"><span class="gd-box" aria-hidden="true"></span>Ich möchte den Guide und deinen Newsletter mit Impulsen, Podcastfolgen und Terminen per Mail bekommen. Abmelden kann ich mich jederzeit. Mehr dazu in der <a href="#">Datenschutzerklärung</a>.*</label>
        <button class="btn" type="submit">Guide per Mail holen</button>
      </form>
    </div>"""


def concept(k, c):
    return f"""
<section class="mk s s-aub" id="k{c['num']}" data-mk>
  <div class="wrap mk-label">
    <p class="kicker"><span>{c['num']}</span><span class="line"></span><span>{c['name']}</span></p>
    <p class="mk-tags">{c['tags']}</p>
    <button class="link mk-replay" type="button">Nochmal abspielen</button>
  </div>
  <div class="gd-hero mk-hero">
  <div class="wrap gd-hero-grid">
    <div class="hero-text">
      <p class="kicker"><span class="line"></span><span>Free Guide · kostenlos</span></p>
      <h1 class="h-hero"><span class="ln"><span>Warum ich dir folge</span></span><span class="ln"><span>und <i>buche.</i></span></span></h1>
      <p class="lead">Du steckst so viel Effort in deinen Content und trotzdem geht es nur schleppend voran, während andere täglich über Instagram neue Kunden und Follower gewinnen. <b>Damit ist jetzt Schluss.</b> Denn ich nehme dein Profil genau unter die Lupe und zeige dir, was du noch heute ändern kannst, damit die Leute bleiben und nicht weiterscrollen.</p>
      <div class="mk-row">
        <div class="mk-stage" style="--w:{c['w']};--h:{c['h']}" role="img" aria-label="Der Free Guide auf {c['name'].replace('Alle drei nebeneinander', 'Notebook, Tablet und Handy').replace('Die Seite ploppt raus', 'Notebook und Handy')}">
          {c['stage']}
        </div>
        <ul class="mk-facts"><li>PDF zum Ausfüllen</li><li>38 Seiten</li><li>9 Stationen</li></ul>
      </div>
    </div>
    <div>{FORM.format(k=k)}</div>
  </div>
  </div>
  <div class="wrap mk-desc"><p>{c['desc']}</p></div>
</section>"""


def build():
    cs = [k1(), k2(), k3(), k4(), k5()]
    items = "".join(f'<li><span aria-hidden="true">{int(c["num"])}</span><strong><a href="#k{c["num"]}">{c["name"]}</a></strong><p>{c["tags"]}</p></li>' for c in cs)
    body = "".join(concept(f"k{c['num']}", c) for c in cs)
    html = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free Guide · Bild im Hero · fünf Konzepte · Katharina Niesche</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="../../website/assets/tokens.css">
<link rel="stylesheet" href="../../website/assets/website.css">
<link rel="stylesheet" href="mockup.css">
<script src="../../website/assets/website.js" defer></script>
<script src="mockup.js" defer></script>
</head>
<body>
<main>
<section class="section s s-bur mk-intro">
  <div class="wrap">
    <div class="stack section-head">
      <p class="kicker"><span class="line"></span><span>Free Guide · Bild im Hero · Vergleich</span></p>
      <h1 class="h2">Fünf Konzepte. <i>Alles zeichnet sich wie Villa und Telefon.</i></h1>
      <p class="lead measure">Jedes Konzept steht im echten Hero mit Text und Formular, so wie es auf der Seite aussehen würde. Die Geräte zeichnen sich, sobald du hinscrollst, dann ploppt die Seite aus dem Guide auf. Mit „Nochmal abspielen“ startet es neu. Unter jedem Hero steht kurz, was passiert.</p>
      <div class="actions actions-links"><a class="link" href="runde2.html">Neu: Runde 2 ansehen</a></div>
    </div>
    <ol class="mirror">{items}</ol>
  </div>
</section>
{body}
</main>
</body>
</html>
"""
    (HERE / "index.html").write_text(html)
    print("index.html gebaut,", len(cs), "Konzepte")


if __name__ == "__main__":
    build()
