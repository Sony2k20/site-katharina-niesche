"""Baut index.html (Wortmarke, Runde 5). Aufruf: python3 build.py

Runde 5: 8a in vier Fassungen (Linie oben, Unterzeile mittig, ohne Linie, Linie unten)
und fünf neue Monogramme in Richtung C, gebaut aus den Formen von Gloock.
Alle Kanten werden an der sichtbaren Tinte ausgerichtet, nicht an der
Laufweite der Buchstaben. Die Werte in W und INK wurden im Browser gemessen
(bei Schriftgröße 1): W ist die Laufweite eines Wortes, INK je Buchstabe
(linke Tintenkante, rechte Tintenkante, Laufweite).
"""
from pathlib import Path

W = {
    'g': {'KATHARINA': 5.845, 'NIESCHE': 4.311, 'KATHARINA NIESCHE': 10.371, 'KN': 1.482},
    'p4': {'SUB': 9.739},
    'ni': {'Katharina': 4.4370},
}
INK = {
    'g': {'K': (0, .76, .733), 'N': (-.005, .758, .749), 'E': (.008, .593, .606), 'A': (-.024, .711, .684)},
    'ni': {'K': (-.014, .738, .679), 'a': (.033, .52, .536)},
    'p4': {'B': (.077, .564, .613), 'S': (.057, .53, .587), 'N': (.077, .625, .703)},
}
CAP = {'g': .75, 'p4': .70, 'ni': .714}
SUB = 'BUSINESS MENTORIN'
CSS = {'g': 'g', 'p4': 'p', 'ni': 'ni'}


class T:
    """Ein Textstück mit fester Sperrung. Kennt seine sichtbaren Kanten."""

    def __init__(self, font, s, size, ls=0.0):
        self.font, self.s, self.size, self.ls = font, s, size, ls
        key = 'SUB' if s == SUB else s
        self.adv = W[font][key] * size + (len(s) - 1) * ls
        self.l_in = INK[font][s[0]][0] * size                       # Tinte beginnt so weit rechts vom Ursprung
        last = INK[font][s[-1]]
        self.r_in = (last[2] - last[1]) * size                      # Tinte endet so weit vor dem Laufweiten-Ende
        self.ink = self.adv - self.l_in - self.r_in
        self.cap = CAP[font] * size

    def at_ink(self, left, y, cls=''):
        """Setzt den Text so, dass die sichtbare linke Kante bei left liegt."""
        x = left - self.l_in
        tl = f' textLength="{self.adv:.2f}" lengthAdjust="spacing"' if self.ls else ''
        klass = f'{CSS[self.font]} {cls}'.strip()
        return f'<text class="{klass}" x="{x:.2f}" y="{y:.2f}" font-size="{self.size}"{tl}>{self.s}</text>'

    def center(self, cx, y, cls=''):
        return self.at_ink(cx - self.ink / 2, y, cls)

    def right(self, right, y, cls=''):
        return self.at_ink(right - self.ink, y, cls)


def line(x1, y1, x2, y2, w=1.5, cls='ls'):
    return f'<line class="{cls}" x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke-width="{w}"/>'


MARKS = {}


def mark(key, w, h, body, k=.6, hh=40, head=None, label='Katharina Niesche, Business Mentorin'):
    hd = f' data-head="{head}"' if head else ''
    MARKS[key] = (f'<template id="m-{key}"><svg class="wm" viewBox="0 0 {w:.2f} {h:.2f}"{hd} style="--k:{k};--hh:{hh}px" '
                  f'role="img" aria-label="{label}">{body}</svg></template>')


# ---------- 1 · Eine Zeile ----------
name = T('g', 'KATHARINA NIESCHE', 100, 6)
sub = T('p4', SUB, 32, 10)
y_name = name.cap                        # Oberkante der Großbuchstaben genau bei 0
y_sub = y_name + 36 + sub.cap            # 36 Luft zwischen Name und Unterzeile
mid = y_sub - sub.cap / 2
cx = name.ink / 2
sx = cx - sub.ink / 2
mark('1', name.ink, y_sub + 2,
     name.at_ink(0, y_name)
     + '<g class="sub">' + line(0, mid, sx - 24, mid) + sub.center(cx, y_sub) + line(sx + sub.ink + 24, mid, name.ink, mid) + '</g>',
     k=.8, hh=20, head=f'0 0 {name.ink:.2f} {y_name + 2:.2f}')

# ---------- 2d · Gestapelt mit Unterzeile in der Mitte ----------
kat = T('g', 'KATHARINA', 100, 14)
nie = T('g', 'NIESCHE', 100, 14)
sub2 = T('p4', SUB, 28, 8)
gap = 30                                  # Runde 2: 41
cx2 = kat.ink / 2
y1 = kat.cap
y_s = y1 + gap + sub2.cap
y2 = y_s + gap + nie.cap
mid2 = y_s - sub2.cap / 2
s2x = cx2 - sub2.ink / 2
mark('2d', kat.ink, y2 + 2,
     kat.at_ink(0, y1)
     + line(0, mid2, s2x - 20, mid2, 1.2) + sub2.center(cx2, y_s) + line(s2x + sub2.ink + 20, mid2, kat.ink, mid2, 1.2)
     + nie.center(cx2, y2),
     k=.5, hh=50)

# ---------- 8 · Kursiv und gerade, vier Varianten ----------
# Gemeinsame Regeln für alle Varianten:
#   links:  K von Katharina, Linie und B der Unterzeile beginnen auf derselben Kante x = 0
#   rechts: a von Katharina und E von NIESCHE enden auf derselben Kante x = R
#   Linie und Unterzeile enden 22 vor NIESCHE und sind genau gleich lang
#   Oberkante der Linie = Oberkante von NIESCHE, Unterkante der Linie = Grundlinie von NIESCHE
kati = T('ni', 'Katharina', 150)
nie8 = T('g', 'NIESCHE', 52, 15)
sub8_size = 21
LW8 = 2                                    # Linie etwas kräftiger als vorher (1,5), damit die Enden klar sitzen
y_k = 118
y_n = 179.5
n_top = y_n - nie8.cap                     # Oberkante von NIESCHE
R = kati.ink                               # rechte Kante: Ende vom a in Katharina
n_left = R - nie8.ink
line_end = n_left - 22
probe = T('p4', SUB, sub8_size)
ls8 = (line_end + probe.l_in + probe.r_in - probe.adv) / (len(SUB) - 1)
sub8 = T('p4', SUB, sub8_size, ls8)
y_mid8 = y_n - (nie8.cap - sub8.cap) / 2  # Grundlinie, wenn die Unterzeile mittig zu NIESCHE steht


def mark8(key, sub_y, line_y=None):
    body = kati.at_ink(0, y_k) + nie8.at_ink(n_left, y_n)
    if line_y is not None:
        body += line(0, line_y, line_end, line_y, LW8)
    body += sub8.at_ink(0, sub_y, 'sub')
    mark(key, R, y_n + 3, body, k=.58, hh=46, head=f'0 0 {R:.2f} {y_n + 3:.2f}')


mark8('8a', y_n, n_top + LW8 / 2)          # Linie oben, Unterzeile unten
mark8('8b', y_mid8, n_top + LW8 / 2)       # Unterzeile mittig, Linie oben
mark8('8c', y_mid8)                        # Unterzeile mittig, ohne Linie
mark8('8d', y_mid8, y_n - LW8 / 2)     # Unterzeile mittig, Linie unten

# ---------- Monogramme ----------
# Gebaut aus den echten Buchstaben von Gloock in Schriftgröße 1000: Großbuchstaben
# reichen von y=0 bis zur Grundlinie y=750. Teile eines Buchstabens werden mit einer
# Maske ausgeblendet. Gemessene Formen (x ab Ursprung des Buchstabens):
#   K: Stamm 84–223, Serifen 0–307, Arm dünn (oben 473–685), Bein dick (unten 464–760)
#   N: linker Stamm dünn 91–108, Diagonale dick, rechter Stamm dünn 646–663
MONO = {}


def mono(key, w, h, body, label, k=.5):
    MONO[key] = (w, h, body, label, k)


def glyph(ch, x, y=750, mask=None, cls='g'):
    m = f' mask="url(#{mask})"' if mask else ''
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}" font-size="1000"{m}>{ch}</text>'


def hide(mid, rects=(), polys=()):
    """Maske: alles sichtbar außer den Rechtecken (x1, y1, x2, y2) und Vielecken."""
    r = ''.join(f'<rect x="{x1:.1f}" y="{y1:.1f}" width="{x2 - x1:.1f}" height="{y2 - y1:.1f}" fill="#000"/>'
                for x1, y1, x2, y2 in rects)
    r += ''.join('<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '" fill="#000"/>' for pts in polys)
    return (f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="-2000" y="-2000" width="6000" height="6000">'
            f'<rect x="-2000" y="-2000" width="6000" height="6000" fill="#fff"/>{r}</mask>')


def n_ohne_stamm(dx, y0=-30, y1=770):
    """Blendet beim N alles links der Diagonale aus: linken Stamm und beide linken Serifen.
    Die linke Kante der Diagonale verläuft bei x = 64 + 0,786 · y (gemessen)."""
    e = lambda y: dx + 61 + .786 * y
    return [(dx - 40, y0), (e(y0), y0), (e(y1), y1), (dx - 40, y1)]


P = 60   # Rand um jedes Monogramm

# A · Spitze (nach Beispiel 1): Der dünne Arm des K und die dicke Diagonale des N
# treffen sich oben unter einer gemeinsamen Serife. Das N verliert seinen linken Stamm.
# dx so gewählt, dass die Oberkante des N (497–690) genau über der Armserife des K (473–685) liegt.
dx = 436
mono('spitze', dx + 758 + 2 * P, 750 + 2 * P,
     '<defs>' + hide('m-sp', polys=[n_ohne_stamm(dx)]) + '</defs>'
     f'<g transform="translate({P},{P})">' + glyph('K', 0) + glyph('N', dx, mask='m-sp') + '</g>',
     'Monogramm KN, Arm und Diagonale bilden eine Spitze')

# B · Rücken an Rücken (nach Beispiel 3): N und K teilen sich einen Stamm.
# Der rechte Stamm des N wird zum Stamm des K, das K verliert seinen eigenen.
dk = 437
mono('ruecken', 1197 + 2 * P, 750 + 2 * P,
     '<defs>' + hide('m-rk', [(dk - 20, -20, dk + 226, 780), (dk - 20, -20, dk + 312, 62), (dk - 20, 688, dk + 312, 780)]) + '</defs>'
     f'<g transform="translate({P},{P})">' + glyph('N', 0) + glyph('K', dk, mask='m-rk') + '</g>',
     'Monogramm NK, die Buchstaben teilen sich den Stamm')

# C · Haarlinie (nach Beispiel 2): A mit einer feinen geschwungenen Linie, die etwa
# in Richtung des K-Arms diagonal durch beide Buchstaben läuft und sich an den Enden einrollt.
hair = ('<g class="lf" stroke-width="15">'
        '<path d="M 140 990 C 330 860, 480 560, 600 380 S 880 -60, 1060 -190"/>'
        '<path d="M 140 990 c -40 26 -84 30 -104 2"/>'
        '<path d="M 1060 -190 c 40 -26 84 -30 104 -2"/></g>'
        '<circle cx="40" cy="984" r="25"/><circle cx="1160" cy="-196" r="25"/>')
ox, oy = P + 20, P + 230
mono('haar', dx + 758 + 2 * P + 40, 750 + 2 * P + 460,
     '<defs>' + hide('m-hr', polys=[n_ohne_stamm(dx)]) + '</defs>'
     f'<g transform="translate({ox},{oy})">' + glyph('K', 0) + glyph('N', dx, mask='m-hr') + hair + '</g>',
     'Monogramm KN mit feiner geschwungener Linie', k=.5)

# ---------- Monogramme in Richtung C ----------
import math


def _bez(p, t):
    a, b, c, d = p
    u = 1 - t
    return (u ** 3 * a[0] + 3 * u * u * t * b[0] + 3 * u * t * t * c[0] + t ** 3 * d[0],
            u ** 3 * a[1] + 3 * u * u * t * b[1] + 3 * u * t * t * c[1] + t ** 3 * d[1])


def _pts(segs, n=48):
    out = []
    for i, sg in enumerate(segs):
        for j in range(n + (1 if i == len(segs) - 1 else 0)):
            out.append(_bez(sg, j / n))
    return out


def schwung(segs, w=15, swell=None, ball=24):
    """Feine Linie durch kubische Bögen. swell=(dünn, dick): Linie wird zur Mitte hin
    kräftiger wie ein Federstrich. Runde Tropfen an beiden Enden."""
    pts = _pts(segs)
    a, b = pts[0], pts[-1]
    if not swell:
        d = f'M {a[0]:.1f} {a[1]:.1f} ' + ' '.join(f'L {x:.1f} {y:.1f}' for x, y in pts[1:])
        line_svg = f'<path class="lf" stroke-width="{w}" d="{d}"/>'
    else:
        thin, thick = swell
        left, right = [], []
        n = len(pts)
        for i, (x, y) in enumerate(pts):
            x0, y0 = pts[max(i - 1, 0)]
            x1, y1 = pts[min(i + 1, n - 1)]
            dx, dy = x1 - x0, y1 - y0
            ln = math.hypot(dx, dy) or 1
            nx, ny = -dy / ln, dx / ln
            t = i / (n - 1)
            hw = (thin + (thick - thin) * math.sin(math.pi * t) ** 1.5) / 2
            left.append((x + nx * hw, y + ny * hw))
            right.append((x - nx * hw, y - ny * hw))
        ring = left + right[::-1]
        d = 'M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in ring) + ' Z'
        line_svg = f'<path d="{d}"/>'
    return line_svg + f'<circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="{ball}"/><circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="{ball}"/>'


def mono_box(key, body, box, label, defs='', k=.5):
    """box = sichtbarer Bereich in Buchstaben-Koordinaten (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    mono(key, x1 - x0 + 2 * P, y1 - y0 + 2 * P,
         (f'<defs>{defs}</defs>' if defs else '') + f'<g transform="translate({P - x0:.1f},{P - y0:.1f})">{body}</g>',
         label, k=k)


LIG = lambda m: glyph('K', 0) + glyph('N', dx, mask=m)

# D · Gegenschwung: wie C, die Linie läuft aber von links oben nach rechts unten. Sie kreuzt
# Stamm und Arm des K quer und läuft dann durch den Freiraum zwischen Bein und Diagonale.
mono_box('gegen', LIG('m-ge') + schwung([((-150, 100), (100, 90), (320, 150), (480, 270)),
                                          ((480, 270), (700, 400), (880, 680), (980, 820)),
                                          ((980, 820), (1070, 940), (1200, 950), (1290, 890))]),
         (-185, 0, 1325, 975), 'Monogramm KN mit Schwung von links oben', defs=hide('m-ge', polys=[n_ohne_stamm(dx)]))

# E · Unterschwung: K und N nebeneinander, darunter ein Federstrich, der sich rechts hinaufschwingt
dn = 690
mono_box('unter', glyph('K', 0) + glyph('N', dn) + schwung([((-90, 640), (-60, 860), (380, 910), (760, 880)),
                                                            ((760, 880), (1120, 850), (1400, 740), (1530, 560))],
                                                           swell=(6, 30), ball=26),
         (-120, 0, 1560, 920), 'Monogramm KN mit Schwung darunter')

# F · Kursiv: K und N aus der kursiven Schrift von 8a, ineinandergeschoben, mit Federstrich
fs = 1050                                   # gleiche Höhe der Großbuchstaben wie Gloock
ital = lambda ch, x: f'<text class="ni" x="{x:.1f}" y="750" font-size="{fs}">{ch}</text>'
mono_box('kursiv2', ital('K', 0) + ital('N', 560)
         + schwung([((-120, 60), (140, 60), (360, 240), (590, 430)), ((590, 430), (820, 620), (1080, 900), (1400, 880))],
                   swell=(5, 24), ball=24),
         (-150, 0, 1430, 930), 'Monogramm KN kursiv mit Federstrich')

# G · Nebeneinander: K und N ohne Verschmelzung, nur die Linie verbindet sie
mono_box('neben', glyph('K', 0) + glyph('N', dn)
         + schwung([((120, 1000), (400, 860), (560, 560), (700, 380)), ((700, 380), (840, 200), (1060, -80), (1340, -190))]),
         (0, -225, 1450, 1035), 'Monogramm K und N nebeneinander mit feiner Linie')

# H · Federstrich: die Ligatur aus C, die Linie schwillt zur Mitte an wie mit der Feder gezogen
mono_box('feder', LIG('m-fe') + schwung([((150, 1000), (420, 860), (640, -60), (1000, -230))], swell=(5, 30), ball=27),
         (0, -260, 1194, 1030), 'Monogramm KN mit Federstrich', defs=hide('m-fe', polys=[n_ohne_stamm(dx)]))

# ---------- Seite ----------
def fav_svg(key):
    w, h, body, _, _ = MONO[key]
    s = max(w, h) * 1.22
    fx, fy = w / 2 - s / 2, h / 2 - s / 2
    return (f'<template id="f-{key}"><svg class="fv" viewBox="{fx:.1f} {fy:.1f} {s:.1f} {s:.1f}">'
            f'<rect x="{fx:.1f}" y="{fy:.1f}" width="{s:.1f}" height="{s:.1f}" rx="{s * .12:.1f}" fill="#2D1330"/>{body}</svg></template>')


mono_templates = ''.join(
    f'<template id="mo-{k}"><svg class="wm" viewBox="0 0 {w} {h}" style="--k:{kk}" role="img" aria-label="{lab}">{body}</svg></template>'
    for k, (w, h, body, lab, kk) in MONO.items()) + ''.join(fav_svg(k) for k in MONO)


def fav_block(key, letter, title, text):
    return f'''
      <div class="m">
        <div class="st s-aub big" data-mono="{key}"></div>
        <h3><span>{letter}</span>{title}</h3>
        <p class="muted">{text}</p>
        <div class="fav" data-fav="{key}"></div>
        <div class="duo"><div class="st card s-bur" data-mono="{key}"></div><div class="st card s-egg" data-mono="{key}"></div></div>
      </div>'''


def fav_section(key, num, title, changes, use):
    lis = ''.join(f'<li>{c}</li>' for c in changes)
    return f'''
  <article class="fv-sec" id="v-{key}">
    <div class="c">
      <div class="c-text">
        <span class="num">{num}</span>
        <h2>{title}</h2>
        <p class="cap">Was sich geändert hat</p>
        <ul class="changes">{lis}</ul>
        <p class="muted">{use}</p>
      </div>
      <div class="c-vis">
        <div class="st big s-aub" data-m="{key}"></div>
        <div class="duo"><div class="st s-egg" data-m="{key}"></div><div class="st s-bur" data-m="{key}"></div></div>
      </div>
    </div>
    <p class="cap">Im Einsatz</p>
    <div class="use">
      <figure><div class="bar" data-bar="{key}"></div><figcaption>Kopfzeile der Website, echte Größe</figcaption></figure>
      <div class="use-row">
        <figure><div class="st card s-aub" data-m="{key}"></div><figcaption>Visitenkarte, Vorderseite</figcaption></figure>
        <figure><div class="st card s-egg" data-m="{key}"></div><figcaption>Visitenkarte auf Eierschale</figcaption></figure>
        <figure><div class="flyer" data-flyer="{key}"></div><figcaption>Flyer A5</figcaption></figure>
      </div>
      <figure><div class="sizes" data-sizes="{key}"></div><figcaption>Klein: 320, 200 und 120 Pixel breit</figcaption></figure>
    </div>
  </article>'''


FAVS = [
    ('8a', '8a', 'Linie oben, Unterzeile unten', [
        'Die Oberkante der Linie liegt genau auf der Oberkante von NIESCHE, die Unterzeile steht auf der Grundlinie von NIESCHE.',
        'Zwischen Linie und Unterzeile ist jetzt mehr als doppelt so viel Luft wie vorher (22 statt 7).',
        'Linie und Unterzeile beginnen exakt an der linken Kante des K und enden exakt gleich weit vor NIESCHE. Die Linie ist etwas kräftiger, damit ihre Enden klar sitzen.',
    ], 'Die Fassung, die du beschrieben hast. Der Block links ist genau so hoch wie NIESCHE.'),
    ('8b', '8b', 'Unterzeile mittig, Linie oben', [
        'Die Unterzeile steht in der Höhe genau mittig zu NIESCHE.',
        'Die Linie bleibt auf der Oberkante von NIESCHE.',
        'Ehrlich gesagt: Der Abstand zur Linie ist hier nur 10, also wieder eng. Mehr geht nicht, ohne NIESCHE größer oder die Unterzeile kleiner zu machen.',
    ], 'Zum Vergleich. Die Unterzeile wirkt hier mehr zu NIESCHE zugehörig.'),
    ('8c', '8c', 'Unterzeile mittig, ohne Linie', [
        'Die Unterzeile steht mittig zu NIESCHE, die Linie fällt weg.',
        'Damit ist das Problem mit dem engen Abstand ganz gelöst.',
        'Links und rechts schließt alles weiter exakt ab: K und B links, a und E rechts.',
    ], 'Die ruhigste Fassung. Ohne Linie liest man die Unterzeile vielleicht als Teil des Namens, das musst du beim Anschauen entscheiden.'),
    ('8d', '8d', 'Unterzeile mittig, Linie unten', [
        'Die Unterzeile steht mittig zu NIESCHE, die Linie liegt auf der Grundlinie, wie ein Unterstrich.',
        'Der Abstand ist wie bei 8b nur 10.',
        'Die Linie verbindet hier optisch die Grundlinie von NIESCHE mit dem linken Rand.',
    ], 'Zum Vergleich mit 8b: Linie oben oder unten.'),
]

MONO_TILES = [
    ('haar', 'C', 'Mit Haarlinie', 'Dein Favorit aus Runde 4, unverändert als Maßstab.'),
    ('gegen', 'D', 'Gegenschwung', 'Die gleichen Buchstaben, die Linie läuft aber von links oben nach rechts unten. Sie kreuzt das K und gleitet dann durch den Freiraum zwischen Bein und Diagonale, ohne das N zu berühren.'),
    ('unter', 'E', 'Unterschwung', 'K und N stehen einfach nebeneinander. Darunter ein Federstrich, der zur Mitte kräftiger wird und sich rechts hinaufschwingt, wie ein Schwung unter einer Unterschrift.'),
    ('kursiv2', 'F', 'Kursiv', 'K und N aus der kursiven Schrift von 8a, leicht ineinandergeschoben. Der Federstrich läuft quer zur Schräglage der Buchstaben, damit er nicht neben den Stämmen herläuft. Die weichste Variante und das passende Zeichen zur Wortmarke 8a.'),
    ('neben', 'G', 'Nebeneinander', 'K und N ohne Verschmelzung, nur die feine Linie aus C verbindet sie. Weniger hart, weil kein Buchstabe etwas abgeben muss.'),
    ('feder', 'H', 'Federstrich', 'Wie C, die Linie ist aber nicht gleich dick, sondern schwillt zur Mitte hin an, als wäre sie mit der Feder gezogen.'),
    ('spitze', 'A', 'Spitze', 'Aus Runde 4, zum Vergleich.'),
    ('ruecken', 'B', 'Rücken an Rücken', 'Aus Runde 4, zum Vergleich.'),
]

html = Path(__file__).with_name('page-runde-5.tpl.html').read_text()
html = (html.replace('{{TEMPLATES}}', '\n'.join(MARKS.values()) + '\n' + mono_templates)
        .replace('{{FAVS}}', ''.join(fav_section(*f) for f in FAVS))
        .replace('{{MONO}}', ''.join(fav_block(*m) for m in MONO_TILES)))
Path(__file__).with_name('runde-5.html').write_text(html)
print('index.html geschrieben:', len(MARKS), 'Wortmarken,', len(MONO), 'Monogramme')
