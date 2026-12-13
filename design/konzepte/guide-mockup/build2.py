"""Baut runde2.html: drei Konzepte nach Katharinas Feedback zu Runde 1 (13.12.2026).

Notebook in der Mitte wie Konzept 01 (eine Seite, Lena tippt), links davor das Tablet mit dem Cover,
rechts der Selbstcheck als ausgedrucktes Blatt mit Haken wie von Hand. Kürzerer Ablauf, genauere Zeichnungen.
Aufruf:  python3 build2.py   (nutzt Hilfen aus build.py, Styles in mockup.css und mockup2.css, Verhalten in mockup.js)
"""
from pathlib import Path

from build import FORM, PENCIL, p, rr, scr_style, svg

HERE = Path(__file__).parent


def rr2(x, y, w, h, rt, rb):
    """Rechteck mit großen Ecken oben (rt) und kleinen unten (rb)."""
    return (f"M{x + rt} {y}H{x + w - rt}A{rt} {rt} 0 0 1 {x + w} {y + rt}V{y + h - rb}A{rb} {rb} 0 0 1 {x + w - rb} {y + h}"
            f"H{x + rb}A{rb} {rb} 0 0 1 {x} {y + h - rb}V{y + rt}A{rt} {rt} 0 0 1 {x + rt} {y}Z")


# ---------------------------------------------------------------- Notebook: Deckel von vorn, Tastaturteil leicht von oben

def deck_l(y):
    return 78 - (y - 306) * (64 / 62)


def kx(y, f, inset=.085):
    l = deck_l(y)
    r = 640 - l
    il, ir = l + (r - l) * inset, r - (r - l) * inset
    return round(il + (ir - il) * f, 1)


def keyboard():
    ys = [312, 317.6, 323.4, 329.4, 335.6, 342]
    rows = [[1] * 14, [1.5] + [1] * 12 + [1.5], [1.8] + [1] * 11 + [2.2], [2.3] + [1] * 10 + [2.7],
            [1.1, 1.1, 1.3, 6.5, 1.3, 1.1, 1.1, 1.5]]
    d = []
    for i, (y0, y1) in enumerate(zip(ys, ys[1:])):
        d.append(f"M{kx(y0, 0)} {y0}H{kx(y0, 1)}")
        tot, acc = sum(rows[i]), 0
        for w in rows[i][:-1]:
            acc += w
            f = acc / tot
            d.append(f"M{kx(y0, f)} {y0}L{kx(y1, f)} {y1}")
    d.append(f"M{kx(ys[-1], 0)} {ys[-1]}H{kx(ys[-1], 1)}")
    d.append(f"M{kx(ys[0], 0)} {ys[0]}L{kx(ys[-1], 0)} {ys[-1]}M{kx(ys[0], 1)} {ys[0]}L{kx(ys[-1], 1)} {ys[-1]}")
    return "".join(d)


def trackpad():
    y0, y1 = 347, 363
    a, b = kx(y0, .36, 0), kx(y0, .64, 0)
    c, e = kx(y1, .64, 0), kx(y1, .36, 0)
    return f"M{a} {y0}H{b}L{c} {y1}H{e}Z"


LAPTOP = dict(vb=(640, 384), scr=(93, 17, 454, 270), paths=[
    (rr2(80, 4, 480, 300, 16, 4), 0, "mk-body"),
    (rr(93, 17, 454, 270, 4), 120, "mk-fine"),
    ("M318.5 10.5h3", 240, ""),
    ("M78 306H562L624 362Q628 368 620 368H20Q12 368 16 362Z", 280, "mk-body"),
    ("M20 368Q22 376 34 376H606Q618 376 620 368", 560, ""),
    (keyboard(), 420, "mk-fine mk-keys"),
    (trackpad(), 640, "mk-fine"),
    ("M290 376q3 4 9 4h42q6 0 9 -4", 700, "mk-fine"),
])

# Tablet: gleich breiter Rand, Kamera oben, Taste oben rechts, Lautstärke rechts
TABLET = dict(vb=(300, 410), scr=(18, 18, 264, 374), paths=[
    (rr(6, 6, 288, 398, 26), 0, "mk-body"),
    (rr(18, 18, 264, 374, 8), 140, "mk-fine"),
    ("M149 12h2", 260, ""),
    ("M226 3.5H262", 300, "mk-btn"),
    ("M296.5 70V98M296.5 106V134", 340, "mk-btn"),
])
# Tablet im Ständer: Auflage vorn, schmaler Hals, flacher Fuß
TABLET_STAND = dict(vb=(300, 470), scr=TABLET["scr"], paths=TABLET["paths"] + [
    ("M136 414L128 456M164 414L172 456", 520, ""),
    (rr(78, 456, 144, 10, 5), 600, "mk-body"),
    (rr(26, 396, 248, 18, 8), 440, "mk-body"),
])


def device(kind, x, y, dw, o, pop, screen, extra=""):
    dev = {"laptop": LAPTOP, "tablet": TABLET, "stand": TABLET_STAND}[kind]
    cls = "tablet" if kind == "stand" else kind
    return (f'<div class="mk-dev mk-{cls}" style="--x:{x};--y:{y};--dw:{dw};--o:{o};--pop:{pop}">'
            f'{svg(dev)}<div class="mk-scr" style="{scr_style(dev)}">{screen}</div>{extra}</div>')


# ---------------------------------------------------------------- Bildschirme und Blatt

LENA_HOOK = "Du bist seit 3 Monaten Chefin und machst die fachlichen Themen immer noch selbst?"
CPS = 26
POINTER = '<svg class="mk-pointer" viewBox="0 0 14 21" aria-hidden="true"><path d="M1 1V17L5 13.2L8 20L10.6 18.9L7.7 12.3H13Z"/></svg>'


def laptop_screen(click):
    """PDF-Fenster mit der Seite „Probier es aus“, so gezoomt, dass Überschrift und Feld zu sehen sind."""
    thumbs = "".join(f'<img class="{"is-cur" if i == 7 else ""}" src="img/t-{i:02d}.jpg" alt="" width="150" height="212">' for i in range(2, 9))
    page = (f'<div class="mk-page"><img src="img/s-07.jpg" alt="" width="909" height="1287">'
            f'<span class="mk-f" style="left:10.58%;top:54.72%;width:81.86%;height:2.67%" data-type="{LENA_HOOK}" '
            f'data-at="{click + 150}" data-cps="{CPS}" data-point="{click}"></span></div>')
    return (f'<div class="mk-app"><div class="mk-bar"><i></i><i></i><i></i><em>Warum ich dir folge und buche.pdf</em><b>7 / 38</b></div>'
            f'<div class="mk-view"><div class="mk-thumbs">{thumbs}</div>'
            f'<div class="mk-doc mk-zoom mk-zoom2"><div class="mk-doc-in">{page}</div></div></div></div>{POINTER}')


# Haken wie von Hand im Selbstcheck (Seite 34), in Pixeln der Seite (909 × 1287)
TICKS = [0, 1, 2, 4, 5, 7]


def marks(start, step=230, pen=False):
    out, t = [], start
    for k in TICKS:
        x, y = 815, 265 + 51 * k
        attr = f' data-pen="{t - 260}"' if pen else ""
        out.append(f'<path class="mk-mk" d="M{x + 2} {y + 10}L{x + 8} {y + 17.5}L{x + 24} {y - 5}" pathLength="1" data-on-at="{t}"{attr}/>')
        t += step
    t += 250
    attr = f' data-pen="{t - 300}"' if pen else ""
    out.append(f'<path class="mk-mk" d="M285 733C274 730 267 740 267 751C267 760 272 765 278 765C284 765 289 760 289 755C289 749 285 746 279 746C273 746 269 749 267 754" pathLength="1" data-on-at="{t}"{attr}/>')
    t += 550
    attr = f' data-pen="{t - 300}"' if pen else ""
    out.append(f'<path class="mk-mk mk-loop" d="M378 829C350 833 336 846 342 860C350 880 400 888 440 883C474 878 482 856 466 842C448 826 398 822 362 834" pathLength="1" data-on-at="{t}"{attr}/>')
    return ('<svg class="mk-marks" viewBox="0 0 909 1287" preserveAspectRatio="none" aria-hidden="true">'
            + "".join(out) + "</svg>"), t


def selbstcheck(start, pen=False):
    m, end = marks(start, pen=pen)
    return f'<div class="mk-page"><img src="img/s-34.jpg" alt="" width="909" height="1287">{m}</div>', end


OUTLINE = '<svg class="mk-draw mk-sheet-line" viewBox="0 0 210 297" preserveAspectRatio="none" aria-hidden="true"><path d="M1 1H209V296H1Z" pathLength="1" style="--d:{d}"/></svg>'

# ---------------------------------------------------------------- Konzepte (Bühne 800 × 345 Einheiten)

LAP = dict(x=150, y=0, dw=500)


def k6():
    click = 2700
    lap = device("laptop", **LAP, o=0, pop=1300, screen=laptop_screen(click))
    tab = device("tablet", 52, 86, 186, 2300, 900, '<div class="mk-page"><img src="img/s-01.jpg" alt="" width="909" height="1287"></div>')
    page, _ = selbstcheck(5300)
    # das Blatt startet klein in der Bildschirmmitte des Notebooks und landet rechts
    paper = f'<div class="mk-paper mk-out2" style="--x:604;--y:62;--dw:186;--rot:4deg;--fx:-297;--fy:-75" data-on-at="4300">{page}</div>'
    return dict(num="06", name="Ploppt aus dem Bildschirm", w=800, h=345, stage=lap + tab + paper,
                tags="Notebook wie 01 · Tablet links · Blatt ploppt raus",
                desc="Das Notebook zeichnet sich, der Bildschirm geht an und die Seite „Probier es aus“ öffnet sich. Ein Klick ins Feld, Lenas erste Zeile tippt sich ein. Währenddessen zeichnet sich links das Tablet und das Cover leuchtet auf. Zum Schluss ploppt rechts der Selbstcheck als ausgedrucktes Blatt aus dem Bildschirm, und darauf setzen sich Haken wie mit Stift.")


def k7():
    click = 2700
    lap = device("laptop", **LAP, o=0, pop=1300, screen=laptop_screen(click))
    tab = device("stand", 58, 62, 172, 2300, 1000, '<div class="mk-page"><img src="img/s-01.jpg" alt="" width="909" height="1287"></div>')
    page, end = selbstcheck(5700, pen=True)
    paper = f'<div class="mk-paper mk-slide" style="--x:606;--y:66;--dw:186;--rot:5deg" data-on-at="4300">{page}</div>'
    pen = f'<div class="mk-pencil mk-pen2" style="--o:4500" data-rest=".985,.96" data-rest-at="{end + 900}">{svg(PENCIL)}</div>'
    return dict(num="07", name="Tablet im Ständer, Stift auf Papier", w=800, h=345, stage=lap + tab + paper + pen,
                tags="Notebook wie 01 · Tablet im Ständer · Blatt rutscht rein · Stift schreibt",
                desc="Am Notebook passiert dasselbe wie in 06. Das Tablet steht links in einem Ständer. Das Blatt rutscht von rechts herein, als hätte es jemand gerade hingelegt. Dann kommt ein Stift, setzt die Haken im Selbstcheck, schreibt die Zahl ins Feld und kreist die Auswertung ein.")


def k8():
    click = 3000
    lap = device("laptop", **LAP, o=0, pop=1700, screen=laptop_screen(click))
    tab = device("tablet", 52, 86, 186, 450, 1550, '<div class="mk-page"><img src="img/s-01.jpg" alt="" width="909" height="1287"></div>')
    page, _ = selbstcheck(3700)
    sheets = (f'<div class="mk-sheet" style="--r:-5deg;--sx:-10;--sy:8">{OUTLINE.format(d=0)}<i class="mk-fill"></i></div>'
              f'<div class="mk-sheet" style="--r:7deg;--sx:8;--sy:4">{OUTLINE.format(d=160)}<i class="mk-fill"></i></div>'
              f'<div class="mk-sheet mk-top">{OUTLINE.format(d=320)}<i class="mk-fill"></i>{page}</div>')
    paper = f'<div class="mk-paper mk-stack" style="--x:604;--y:66;--dw:186;--rot:3deg;--o:900" data-on-at="2500">{sheets}</div>'
    return dict(num="08", name="Erst alles als Linie", w=800, h=345, stage=lap + tab + paper,
                tags="Notebook wie 01 · alles zeichnet sich zuerst · dann füllt es sich · ruhig",
                desc="Zuerst zeichnen sich alle drei Teile als feine Linie, das Notebook, links das Tablet und rechts ein kleiner Stapel ausgedruckter Seiten. Dann gehen nacheinander die Bildschirme an und das oberste Blatt füllt sich. Lena tippt am Notebook, gleichzeitig setzen sich auf dem Papier die Haken. Ruhiger, weil nichts fliegt.")


def concept(c):
    k = f"k{c['num']}"
    return f"""
<section class="mk mk2 s s-aub" id="{k}" data-mk>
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
        <div class="mk-stage" style="--w:{c['w']};--h:{c['h']}" role="img" aria-label="Der Free Guide auf Notebook und Tablet und als ausgedrucktes Blatt">
          {c['stage']}
        </div>
      </div>
    </div>
    <div>{FORM.format(k=k)}</div>
  </div>
  </div>
  <div class="wrap mk-desc"><p>{c['desc']}</p></div>
</section>"""


def build():
    cs = [k6(), k7(), k8()]
    items = "".join(f'<li><span aria-hidden="true">{c["num"]}</span><strong><a href="#k{c["num"]}">{c["name"]}</a></strong><p>{c["tags"]}</p></li>' for c in cs)
    html = f"""<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Free Guide · Bild im Hero · Runde 2 · Katharina Niesche</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Gloock&family=Poppins:wght@300;400;600&display=swap">
<link rel="stylesheet" href="../../website/assets/tokens.css">
<link rel="stylesheet" href="../../website/assets/website.css">
<link rel="stylesheet" href="mockup.css">
<link rel="stylesheet" href="mockup2.css">
<script src="../../website/assets/website.js" defer></script>
<script src="mockup.js" defer></script>
</head>
<body>
<main>
<section class="section s s-bur mk-intro">
  <div class="wrap">
    <div class="stack section-head">
      <p class="kicker"><span class="line"></span><span>Free Guide · Bild im Hero · Runde 2</span></p>
      <h1 class="h2">Notebook, Tablet und Papier. <i>Drei Wege, wie es erscheint.</i></h1>
      <p class="lead measure">Alle drei haben dasselbe Notebook wie 01 aus Runde 1, nur kürzer. Ein Klick ins Feld, Lenas erste Zeile tippt sich ein. Links steht das Tablet mit dem Cover, rechts liegt der Selbstcheck als ausgedrucktes Blatt mit Haken wie von Hand. Anders ist, wie Tablet und Blatt dazukommen. Notebook und Tablet sind neu und genauer gezeichnet, mit Tastatur, Trackpad und Tasten am Rand.</p>
      <div class="actions actions-links"><a class="link link-quiet" href="index.html">Runde 1 ansehen</a></div>
    </div>
    <ol class="mirror">{items}</ol>
  </div>
</section>
{"".join(concept(c) for c in cs)}
</main>
</body>
</html>
"""
    (HERE / "runde2.html").write_text(html)
    print("runde2.html gebaut,", len(cs), "Konzepte")


if __name__ == "__main__":
    build()
